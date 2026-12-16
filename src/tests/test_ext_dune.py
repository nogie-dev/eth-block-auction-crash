import csv
import unittest
from collections import Counter,defaultdict

from src.ext_dune import DIR,LEDGER,SQL,digest
from src.ext_dune_check import (ENTRY,SAFE,REG,AMOUNTS,read_file,unique,safe_rows,entry_rows,
                                historical,values,expenses,history,labels)
from src.g3_windows import DERIVED,load_blocks,select,split_days


def local(name):
    with (DERIVED/("dune-"+name+".csv")).open() as stream:
        return list(csv.DictReader(stream))


class DuneTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.focus = unique(select(next(iter(split_days(load_blocks()).values())),"focus"),"block_number")
        cls.a,cls.b,cls.c = [read_file(k) for k in "ABC"]

    def test_ledger_and_sql(self):
        ledger=LEDGER.read_text().split("## G3 확장 Dune API")[-1]
        self.assertNotRegex(ledger,r"(?i)x-dune-api-key|authorization:|api_key=|bearer ")
        for path in SQL.glob("*.sql"):
            self.assertIn(digest(path.read_bytes()),ledger)
            self.assertIn(path.read_text(),ledger)
        jobs=expenses()
        self.assertEqual({r["query"] for r in jobs if r["state"]=="completed"},
                         {p.stem for p in DIR.glob("*.csv") if p.stem!="regression"})
        for r in jobs:
            if r["state"]=="completed":
                self.assertEqual(len(read_file(r["query"])),r["rows"])

    def test_receipts_and_failed_coverage(self):
        coverage,paths=safe_rows(self.a,self.b,self.focus)
        prior=[r for r in coverage if r["query"]=="A"]
        self.assertEqual(len(prior),19)
        self.assertTrue(all(r["xatu_wei"]=="" and r["delta_wei"] is None for r in prior))
        self.assertTrue(all(t["destination"]==SAFE for t in paths))
        self.assertEqual(len({(r["tx_hash"],r["trace_path"]) for r in paths}),len(paths))
        broken=[dict(self.a[0],tx_gas="-1")]+self.a[1:]
        with self.assertRaises(ValueError):
            safe_rows(broken,self.b,self.focus)

    def test_events_do_not_multiply_payments(self):
        r=entry_rows(self.c,self.focus)
        doubled=[dict(t,event_keys=t["event_keys"]+"|"+t["event_keys"]) for t in self.c]
        more=entry_rows(doubled,self.focus)
        self.assertEqual([(t["deposit_wei"],t["narrow_l1"]) for t in r],
                         [(t["deposit_wei"],t["narrow_l1"]) for t in more])
        with self.assertRaises(ValueError):
            entry_rows(self.c+[self.c[0]],self.focus)

    def test_independent_reference_and_block_values(self):
        coverage,_=safe_rows(self.a,self.b,self.focus)
        old=historical(read_file("E"),coverage)
        self.assertEqual({r["block_number"] for r in old if r["source"]=="G3 receipts"},REG)
        self.assertEqual(len(old),100)
        blocks=read_file("F")
        self.assertEqual(len(values(blocks,self.focus)),len(self.focus))
        with self.assertRaises(ValueError):
            values([dict(blocks[0],p_wei=str(int(blocks[0]["p_wei"])+1))]+blocks[1:],self.focus)

    def test_payment_conservation_and_cdf(self):
        frs=unique(local("fr"),"fee_recipient")
        pairs=defaultdict(Counter)
        for t in local("pairs"):
            self.assertRegex(t["unit_address"],r"^0x[a-f0-9]{40}$")
            self.assertIn(t["unit_type"],("contract","direct","create"))
            pairs[t["fee_recipient"]].update({k:int(t[k]) for k in AMOUNTS})
        for fr,r in frs.items():
            for k in AMOUNTS:
                self.assertEqual(pairs[fr][k],int(r[k]))
        n=sum(int(t["blocks"]) for t in frs.values())
        ranks=sorted(local("percentiles"),key=lambda r:int(r["v_wei"]))
        self.assertEqual(len(ranks),len(self.focus))
        counts=[int(t["baseline_le"]) for t in ranks]
        self.assertEqual(sorted(counts),counts)
        self.assertTrue(0<=min(counts)<=max(counts)<=n)

    def test_dated_labels_and_periods(self):
        coverage,_=safe_rows(self.a,self.b,self.focus)
        parties=labels(read_file("D"),self.b,self.c)
        self.assertTrue(all(p["operator"]=="Unknown" for p in parties))
        self.assertTrue(any(p["address"]==ENTRY and p["creation_tx"] for p in parties))
        frs=[dict(blocks=int(t["blocks"])) for t in local("fr")]
        flows=history(read_file("H2"),read_file("H1"),parties,coverage,entry_rows(self.c,self.focus),frs)
        self.assertEqual({t["period"] for t in flows},{"prior_day","baseline","focus"})
