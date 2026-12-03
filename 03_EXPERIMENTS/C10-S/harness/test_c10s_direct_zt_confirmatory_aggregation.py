"""Arithmetic fixtures only; no experimental draws."""
import unittest
from dataclasses import replace
from c10s_direct_zt_confirmatory_aggregation import ObservedRecord, aggregate_cell, contrast
from c10s_direct_zt_confirmatory_design import conditional_radius, WORLDS_PER_CELL, ASSIGNMENTS_PER_WORLD

class AggregationTests(unittest.TestCase):
    def setUp(self):
        self.rows = tuple(ObservedRecord("P1-F",w,a,0.1,True,True,0.3983233384)
                          for w in range(WORLDS_PER_CELL)
                          for a in range(ASSIGNMENTS_PER_WORLD))

    def test_radius_and_mean(self):
        r = aggregate_cell("P1-F",self.rows)
        self.assertAlmostEqual(r["radius"],conditional_radius())
        self.assertAlmostEqual(r["estimate"],0.1)
        self.assertEqual(r["disposition"],"POSITIVE")
        self.assertEqual(len(r["world_means"]),WORLDS_PER_CELL)

    def test_incomplete_duplicate_and_nonfinite(self):
        for rows in (self.rows[:-1], self.rows[:-1]+self.rows[:1],
                     (replace(self.rows[0],estimate=float("nan")),)+self.rows[1:]):
            with self.assertRaises(ValueError):
                aggregate_cell("P1-F",rows)

    def test_abstention(self):
        for changes, expected in (({"identified":False},"NOT_IDENTIFIED"),
                                  ({"measurement_complete":False},"INDETERMINATE_MEASUREMENT")):
            r=aggregate_cell("P1-F",(replace(self.rows[0],**changes),)+self.rows[1:])
            self.assertEqual(r["disposition"],expected)
            self.assertNotIn("estimate",r)

    def test_contrast(self):
        left=aggregate_cell("P1-F",self.rows)
        right=aggregate_cell("P1-A",tuple(replace(r,cell_id="P1-A",estimate=-0.1) for r in self.rows))
        d=contrast(left,right)
        self.assertAlmostEqual(d["estimate"],0.2)
        self.assertAlmostEqual(d["lower"],0.2-2*conditional_radius())
        self.assertEqual(d["disposition"],"POSITIVE")
        self.assertEqual(contrast(left,{} )["disposition"],"INDETERMINATE_CONTRAST")
