"""Q1/Q2 accounting in integer wei. No relay or liquidation inference from transaction order."""
import json
from collections import Counter, defaultdict
from typing import NamedTuple

from src.g2_xatu import LOG
from src.g3_chain import ratio

ALLOWLIST = LOG.parent / "liquidation-allowlist.json"
LINK = b"514910771af9ca656af840dff83e8264ecf986ca"  # prior-2025-1010/deepen.py
TRANSFER = b"0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"


class EventRule(NamedTuple):
    name: str
    layer: str
    groups: tuple
    protocol: str


def rules():
    data = json.loads(ALLOWLIST.read_bytes())
    if data["chain_id"] != 1 or not data["frozen"] or data["pending_scope_decision"]["entries"]:
        raise ValueError("expected the frozen mainnet scope")
    result = {}
    for entry in data["entries"] + data["factory_sets"]:
        for name in entry["events"]:
            event = data["events"][name]
            topic = event["topic0"].lower().encode()
            for address in entry.get("addresses") or [entry["address"]]:
                key = address.lower().encode(), topic
                spec = EventRule(name, event["layer"], tuple(entry["sets"]), entry["protocol"])
                if result.setdefault(key, spec) != spec:
                    raise ValueError(f"ambiguous allowlist key {key}")
    return result


def event_tags(mapping, address, topic0, topic1, topic2):
    spec = mapping.get((address.lower(), topic0.lower()))
    if not spec:
        return set()
    tags = {f"{g}_{spec.layer.lower()}" for g in spec.groups} if spec.layer in ("L1", "L2") else set()
    # Duplicate the historical collateral rule only on narrow addresses.
    asset = {"aave_v3_liquidation_call": topic1, "comet_buy_collateral": topic2}.get(spec.name)
    if "narrow" in spec.groups and asset and asset.lower().endswith(LINK):
        tags.add("narrow_link")
    return tags


class Transfer(NamedTuple):
    tx: bytes
    path: tuple
    src: bytes
    dst: bytes
    amount: int


def effective_price(gas_price, kind, cap, priority, base):
    if isinstance(gas_price, bytes):
        gas_price = int.from_bytes(gas_price, "little")
    if kind not in (0, 1, 2, 3, 4) or gas_price < base:
        raise ValueError(f"bad gas price or type: {gas_price}, {base}, {kind}")
    if kind >= 2 and gas_price != min(cap, base + priority):
        raise ValueError(f"gas_price is not effective: {gas_price}, {cap}, {priority}, {base}")
    return gas_price


def reverted(path, errors):
    return any(path[:i] in errors for i in range(len(path) + 1))


def classify(fr, recipient, delivered, transfers):
    """Track the originating FR leg so routed Pay is subtracted exactly once."""
    out = [t for t in transfers if t.src == fr and t.dst != fr]
    incoming = [t for t in transfers if t.amount and t.dst == recipient and t.src != recipient]
    recipient_in = sum(t.amount for t in incoming) if recipient else None
    candidates = []
    if recipient and recipient != fr:
        for t in incoming:
            if t.src == fr:
                candidates.append((t, t))
                continue
            # Only a nested transfer by an intermediary actually called by FR.
            parents = [p for p in out if p.tx == t.tx and p.dst == t.src
                       and len(p.path) < len(t.path) and t.path[:len(p.path)] == p.path]
            if parents:
                candidates.append((t, max(parents, key=lambda p: len(p.path))))
    exact = [(t, p) for t, p in candidates if t.amount == delivered and delivered]
    if len(exact) > 1:
        raise ValueError("multiple exact proposer transfers")
    leg = pay = observed = None
    route = payment_tx = None
    if delivered is None:
        cls = "C4"
    elif fr == recipient:
        cls = "C2"
    elif exact:
        cls = "C1"
        transfer, leg = exact[0]
        observed = pay = transfer.amount
        payment_tx = transfer.tx.decode()
        route = "direct" if leg == transfer else "via_" + leg.dst.decode()
    else:
        cls = "C3"
        observed = sum(t.amount for t, _ in candidates)
        if observed == delivered:
            raise ValueError("split payment requires a decision")
    ref = Counter()
    for t in out:
        remaining = t.amount
        if t == leg:
            if t.amount < pay:
                raise ValueError("intermediary used funds beyond the originating FR leg")
            remaining -= pay
        ref["internal" if t.path else "top"] += remaining
        if any(t == p for _, p in candidates):
            ref["proposer_leg"] += remaining
    return dict(block_class=cls, proposer_candidates=len(candidates), onchain_wei=observed,
                delta_wei=None if observed is None else observed - delivered,
                recipient_in_wei=recipient_in,
                recipient_exact_count=sum(t.amount == delivered for t in incoming) if recipient else None,
                recipient_delta_wei=recipient_in - delivered if recipient else None,
                pay_wei=pay, pay_tx=payment_tx, pay_route=route,
                ref_proposer_leg_wei=ref["proposer_leg"],
                fr_out_wei=sum(t.amount for t in out),
                ref_top_wei=ref["top"], ref_internal_wei=ref["internal"],
                ref_wei=ref["top"] + ref["internal"])


class Accounting:
    def __init__(self, row):
        self.row = row
        self.fr = row["fee_recipient"].encode()
        self.proposer = (row["proposer_fee_recipient"] or "").encode()
        self.priority = 0
        self.gas = 0
        self.tags = defaultdict(set)
        self.protocols = defaultdict(set)
        self.transfers = []
        self.tokens = Counter()
        self.token_count = 0
        self.by_tx = Counter()

    def log(self, mapping, tx, address, topic0, topic1, topic2, topic3, data):
        if not topic0:
            return
        if topic0.lower() == TRANSFER:
            if (topic2 and topic2.lower() == b"0x" + b"0" * 24 + self.fr[2:] and not topic3
                    and data and len(data) == 66):
                self.tokens[address.lower().decode()] += int(data, 16)
                self.token_count += 1
            return
        tags = event_tags(mapping, address, topic0, topic1, topic2)
        if tags:
            self.tags[tx].update(tags)
            protocol = mapping[address.lower(), topic0.lower()].protocol
            for tag in tags:
                if tag.endswith(("_l1", "_l2")):
                    self.protocols[tx, tag].add(protocol)

    def finish(self):
        row = self.row
        if self.gas != row["gas_used"]:
            raise ValueError(f"gas sum at {row['block_number']}: {self.gas} vs {row['gas_used']}")
        dep, sources = Counter(), Counter()
        for t in self.transfers:
            if t.amount and t.dst == self.fr and t.src != self.fr:
                dep["internal" if t.path else "top"] += t.amount
                self.by_tx[t.tx] += t.amount
                sources[t.src] += t.amount
        total = dep["top"] + dep["internal"]
        value = total + self.priority
        row.update(p_wei=self.priority, dep_top_wei=dep["top"], dep_internal_wei=dep["internal"],
                   dep_wei=total, v_wei=value, dep_tx_count=len(self.by_tx),
                   dep_sources=len(sources), dep_largest_source_share=ratio(max(sources.values(), default=0), total),
                   token_in_count=self.token_count,
                   token_in_raw="|".join(f"{addr}={v}" for addr, v in sorted(self.tokens.items())))
        for group in ("broad", "narrow"):
            l1 = {h for h, tags in self.tags.items() if group + "_l1" in tags}
            l2 = {h for h, tags in self.tags.items() if group + "_l2" in tags}
            for layer, hashes in (("l1", l1), ("l2", l2), ("l2_only", l2 - l1)):
                prefix = group + "_" + layer
                amount = sum(self.by_tx[h] for h in hashes)
                row[prefix + "_tx"] = len(hashes)
                row[prefix + "_dep_wei"] = amount
                row[prefix + "_dep_share"] = ratio(amount, total)
        link = [h for h, tags in self.tags.items() if "narrow_link" in tags]
        amount = sum(self.by_tx[h] for h in link)
        row.update(narrow_link_tx=len(link), narrow_link_dep_wei=amount,
                   narrow_link_dep_share=ratio(amount, total))
        row.update(classify(self.fr, self.proposer, row["delivered_wei"], self.transfers))
        net = value - row["ref_wei"]
        row.update(net_wei=net, payout_ratio=ratio(row["pay_wei"], value),
                   payout_net_ratio=ratio(row["pay_wei"], net))
        return row
