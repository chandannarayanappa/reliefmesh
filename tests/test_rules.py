import json
from pathlib import Path
import unittest
from reliefmesh import analyze

SAMPLE = json.loads(Path("example.json").read_text())


class AnalysisTest(unittest.TestCase):
    def test_behavior(self):
        plan = analyze(SAMPLE)
        self.assertEqual(plan[0]["Shortfall"], 6)
        self.assertEqual(plan[1]["Surplus"], 4)
        data = {"stock": SAMPLE["stock"] * 2, "needs": []}
        self.assertEqual(analyze(data)[0]["Surplus"], 48)
        self.assertEqual(analyze({"stock": [], "needs": SAMPLE["needs"]})[0]["Shortfall"], 30)
        self.assertEqual(analyze({"stock": [], "needs": []}), [])

    def test_invalid_array_and_row(self):
        key = next(iter(SAMPLE))
        for data in [None, [], {}, {**SAMPLE, key: [None]},
                     {**SAMPLE, key: [{}] * 301}]:
            with self.subTest(data_type=type(data).__name__):
                with self.assertRaises(ValueError):
                    analyze(data)
