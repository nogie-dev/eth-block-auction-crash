"""G0 planning and contracts. No network, price series, or metric implementation."""

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Iterable, Mapping, Optional, Protocol, Tuple

FIRST = date(2026, 9, 15)
LAST = date(2026, 12, 14)
# Mainnet catalog end dates observed via official schemas, see the G0 report.
CATALOG = {
    "canonical_beacon_block": date(2026, 12, 12),
    "mev_relay_proposer_payload_delivered": date(2026, 12, 11),
    "mev_relay_bid_trace": date(2026, 12, 11),
}


@dataclass(frozen=True)
class BlockKey:
    network: str
    slot: int
    execution_hash: str


@dataclass(frozen=True)
class Window:
    """UTC boundaries in Unix microseconds."""
    start_us: int
    stop_us: int


Row = Mapping[str, object]


class Collection(Protocol):
    """G2 inputs. Call only for frozen windows, including controls."""

    def canonical_blocks(self, window: Window) -> Iterable[Row]: ...

    def transactions(self, block: BlockKey) -> Iterable[Row]: ...

    def receipt(self, tx_hash: str) -> Row: ...

    def internal_calls(self, tx_hash: str) -> Iterable[Row]: ...

    def delivered(self, block: BlockKey) -> Iterable[Row]: ...

    def bids(self, network: str, slot: int, relay: str) -> Iterable[Row]: ...


class Metrics(Protocol):
    """Definitions require G0 integration. None means unavailable, never zero."""

    def liquidation(self, receipt: Row, calls: Iterable[Row]) -> Optional[Row]: ...

    def payments(self, block: BlockKey, transactions: Iterable[Row],
                 receipts: Iterable[Row], calls: Iterable[Row]) -> Optional[Row]: ...

    def competition(self, block: BlockKey, relay: str,
                    bids: Iterable[Row]) -> Optional[Row]: ...

    def matched_blocks(self, cohort: Iterable[Row]) -> Iterable[Tuple[BlockKey, BlockKey]]: ...


def plan():
    # Fixed-width synthetic illustration only. ZIP size must come from live headers.
    example = ("1800000000000000,3000.00000000,3000.00000000,3000.00000000,"
               "3000.00000000,1.00000000,1800000000999999,3000.00000000,"
               "1,1.00000000,3000.00000000,0\n")
    print("Synthetic CSV bytes/row", len(example.encode("ascii")))
    for stop in (LAST, LAST + timedelta(days=1)):
        days = (stop - FIRST).days
        rows = days * 86400
        print(FIRST, "to", stop, "(exclusive)", days, "days", rows, "bars",
              rows - 600, "windows", rows * len(example), "synthetic CSV bytes")
        for table, end in CATALOG.items():
            overlap = max(0, (min(stop, end + timedelta(days=1)) - FIRST).days)
            print(table, "catalog span overlap", overlap, "/", days)


if __name__ == "__main__":
    plan()
