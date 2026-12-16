import importlib.util
import re
import struct
import unittest

from src.ext_charts import cases
from src.ext_econ_report import GALLERY
from src.ext_figures import REPORT, build, matrix_data, table


class ExtensionCharts(unittest.TestCase):
    def test_report_images(self):
        actual = set()
        for name in ("auction-microstructure", "builder-economics"):
            doc = (REPORT/(name+".md")).read_text()
            actual.update(re.findall(r"figures/([\w-]+)\.png", doc))
        self.assertEqual(actual, {"auction-"+r["block_number"] for r in cases()} |
                         {"ext-"+name for name, _ in GALLERY})
        for name in actual:
            data = (REPORT/"figures"/(name+".png")).read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">I",data[16:20])[0], 2000)

    def test_sankey_and_matrix(self):
        units, edges = table("searcher-contract-metrics"), table("searcher-builder-matrix")
        for metric, top in (("deposit_wei",5), ("l1_tx",10)):
            left, right, cells, total = matrix_data(edges, units, top, metric)
            self.assertEqual(len(left), top+1)
            for fr in right:
                self.assertEqual(sum(cells[u,fr] for u in left), total[fr])
            self.assertEqual(sum(total.values()),sum(int(t[metric]) for t in units))

    @unittest.skipUnless(importlib.util.find_spec("pyarrow"), "pyarrow required for bid streams")
    def test_figure_coordinates(self):
        for name, chart in build().items():
            for m in chart["marks"]:
                pts = m["points"]
                if m["kind"]=="rect":
                    x,y,w,h = pts
                    self.assertGreaterEqual(min(w,h), 0)
                    pts = [x,y,x+w,y+h]
                self.assertTrue(all(0 <= x <= chart["width"] for x in pts[::2]), name)
                self.assertTrue(all(0 <= y <= chart["height"] for y in pts[1::2]), name)
            if name.startswith("auction-"):
                self.assertTrue(any("수집된 릴레이의 합" in m.get("text","") for m in chart["marks"]))
