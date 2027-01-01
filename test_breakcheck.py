import json
import unittest
from pathlib import Path

from breakcheck import replay


class CompatibilityTests(unittest.TestCase):
    def test_cases(self):
        cases = json.loads(Path(__file__).with_name("cases.json").read_text())
        self.assertTrue(cases)
        for case in cases:
            with self.subTest(case=case["case"]):
                self.assertEqual(replay(case["response"]), case["error"])
