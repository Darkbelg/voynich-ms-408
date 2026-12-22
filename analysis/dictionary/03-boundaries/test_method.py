"""Run once with python3 -B -m unittest -v test_method from this folder."""
import json
import math
import unittest
from pathlib import Path

from measure import Trace, matching_cases, measure, measure_line, source_point
from scope import assignments, outstanding


class Method(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("synthetic.json").read_text())
        self.low = self.data["lines"][0]

    def test_synthetic_and_ownership(self):
        out = measure(self.data)
        self.assertEqual(out, json.loads(Path("example.jsonl").read_text()))
        first, drawing, lost = out["lines"][0]["between"]
        self.assertEqual((first["gap"], first["bounds"]), (6, [4, 8]))
        self.assertEqual(first["overlays"], [{"id": "m", "length": 6}])
        self.assertEqual(drawing["gap"], 15)
        self.assertIsNone(lost["gap"])
        self.assertEqual(matching_cases(out, [["b","e"]]), [])
        self.assertEqual(len(matching_cases(out, [["a","b"]])), 5)
        self.assertEqual(len(matching_cases(out, [["a"],["b"]])), 5)
        self.assertEqual(matching_cases(out, [["a"],["b"]], [("m","a"),("m","b")]), ["both"])
        self.assertEqual(matching_cases(out, [["a"],["c"]], [("m","a"),("m","c")]), [])
        self.assertEqual(matching_cases(out, [["c"]], [("m","c")]), ["upper"])
        self.assertEqual(out["lines"][1]["spans"][0]["projection"][0]["v"], -9)

    def test_overlap_or_zero_is_not_contact(self):
        for x in (19, 20):
            self.low["body"][1]["edges"][0] = [x, 31]
            self.data["patches"]["b"]["box"][0] = x
            rel = measure(self.data)["lines"][0]["between"][0]
            self.assertEqual((rel["gap"], rel["contact"]), (x-20, "absent"))

    def test_bent_path(self):
        trace = Trace(dict(path=[[0,0],[10,0],[10,12]], closed=False))
        self.assertEqual(trace.project([10,4])["s"] - trace.project([8,0])["s"], 6)
        self.assertIsNone(trace.project([8,2])["s"])
        self.assertIsNone(trace.project([-3,0])["s"])

    def test_turn_and_padding(self):
        row = dict(kind="box", x0=0, y0=50, x1=400, y1=200, ccw=90, width=150, height=400)
        x, y = source_point(row, 0, 0)
        self.assertAlmostEqual(x, 400)
        self.assertAlmostEqual(y, 50)
        self.assertRaises(ValueError, source_point, dict(row, ccw=45), 0, 0)

    def test_ring_both_turns(self):
        for angle, sense in ((0,1), (180,-1)):
            row = dict(kind="ring", cx=150, cy=150, radius=100, ccw=angle,
                       width=1020, height=60, overlap=10)
            def point(u, offset=0):
                return source_point(row, 10+u, 30-offset*sense)
            self.assertRaises(ValueError, source_point, row, 0, 30)
            line = dict(closed=True, circle=dict(cx=150, cy=150, radius=100, sense=sense),
                        body=[dict(id="a", edges=[point(4),point(20)], error=[0,0]),
                              dict(id="b", edges=[point(980),point(994)], error=[0,0])],
                        spans=[dict(id="m", edges=[point(990,20),point(7,20)], error=[0,0], wrap=True)],
                        between=[dict(choices=["split"]),dict(choices=["join","split"])])
            measure_line(line)
            seam = line["between"][1]
            self.assertAlmostEqual(seam["gap"], 2*math.pi)
            self.assertAlmostEqual(seam["overlays"][0]["length"], seam["gap"])
            self.assertEqual(matching_cases(dict(lines=[line],cases=[dict(id="ok")]), [["b","a"]]), ["ok"])

    def test_development_only_and_unaccounted(self):
        frames = assignments()
        self.assertEqual((len(frames),sum(map(len,frames.values()))), (181,210))
        scans = [dict(id="full",scan=900,image_id="mock")]
        regions = [dict(id="region",parent_id="full",scan=900,image_id="mock")]
        coverage = [dict(parent_id="region",scan=900,image_id="mock",state="unexamined",
                         reason="no view",method="none",evidence=["synthetic.json"])]
        self.assertEqual(outstanding({900:[],901:[]},scans,regions,coverage), ([901],["full"]))
        self.assertRaises(ValueError, outstanding, frames, scans, regions, coverage)


if __name__ == "__main__":
    unittest.main()
