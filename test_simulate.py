# SPDX-License-Identifier: MIT
import unittest
from collections import Counter
import simulate

class Tests(unittest.TestCase):
    def test_equal_arms_at_rest(self):
        for h in simulate.HEIGHTS_M:
            for a in simulate.ECHO_RATIOS:
                self.assertEqual(simulate.estimate(0, h, a, a), (0, 0, 0))
    def test_sign_with_no_echo(self):
        for u, name in ((-.1, "negative"), (.1, "positive")):
            x = simulate.estimate(u, .05, 0, 0)
            self.assertAlmostEqual(x[1], u * 5.1, places=3)
            self.assertEqual(simulate.classify(x), name)
    def test_near_wall_false_positive(self):
        x = simulate.estimate(0, .01, 0, .45)
        self.assertAlmostEqual(x[1], .596, places=3)
        self.assertEqual(simulate.classify(x), "positive")
    def test_far_wall_inconsistency(self):
        x = simulate.estimate(0, .05, 0, .15)
        self.assertEqual(simulate.classify(x), "indeterminate")
    def test_sweep_reference_counts(self):
        expected = {
            -.1: (124, 17, 23, 130), 0.: (84, 80, 0, 130),
            .1: (124, 17, 23, 130),
        }
        xs = list(simulate.records())
        self.assertEqual(len(xs), 882)
        for u, values in expected.items():
            n = Counter(r[-1] for r in xs if r[0] == u)
            if u == 0:
                observed = (n["no_direction"], n["negative"]+n["positive"], 0, n["indeterminate"])
            else:
                right, wrong = ("negative", "positive") if u < 0 else ("positive", "negative")
                observed = (n[right], n[wrong], n["no_direction"], n["indeterminate"])
            self.assertEqual(observed, values)

if __name__ == "__main__":
    unittest.main()
