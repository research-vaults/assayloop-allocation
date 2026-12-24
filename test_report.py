import hashlib
import unittest
from decimal import Decimal as D

from report import ROOT, analyze, read


class PublishedResults(unittest.TestCase):
    def setUp(self):
        self.m = read("means.csv")
        self.c = read("contrasts.csv")

    def test_published_values_and_alternative_weights(self):
        r = analyze(self.m, self.c)
        self.assertEqual(len(r), 16)
        for pair, numbers in [
            (("share", "local"), "3.17 1.60 4.85 3.18 3.14"),
            (("share", "specialist"), "0.87 -0.51 2.33 0.87 0.23"),
            (("full", "share"), "0.15 -0.21 0.59 0.14 0.14"),
        ]:
            self.assertEqual(r[("test", "10") + pair], tuple(map(D, numbers.split())))
        self.assertEqual(r["validation", "3", "share", "specialist"][:3],
                         (D("-1.32"), D("-2.41"), D("-0.37")))
        self.assertIsNone(r["test", "3", "share", "local"][-1])
        self.assertEqual(max(abs(t[0] - t[3]) for t in r.values()), D("0.01"))

    def test_missing_and_duplicate(self):
        for bad in (self.c[:-1], self.c + self.c[:1]):
            with self.assertRaises(ValueError):
                analyze(self.m, bad)

    def test_wrong_weight(self):
        self.m[4]["local"] = "25.57"
        with self.assertRaisesRegex(ValueError, "S2 mismatch"):
            analyze(self.m, self.c)

    def test_wrong_contrast(self):
        self.c[0]["estimate"] = "4.12"
        with self.assertRaisesRegex(ValueError, "rounding mismatch"):
            analyze(self.m, self.c)

    def test_interval_order(self):
        self.c[0]["lower95"] = "6.15"
        with self.assertRaisesRegex(ValueError, "invalid interval"):
            analyze(self.m, self.c)

    def test_checksums(self):
        manifest = (ROOT / "SHA256SUMS").read_text().splitlines()
        self.assertEqual({line.split()[1] for line in manifest},
                         {"README.md", "means.csv", "contrasts.csv", "report.py", "test_report.py"})
        for line in manifest:
            digest, name = line.split()
            self.assertEqual(hashlib.sha256((ROOT / name).read_bytes()).hexdigest(), digest)
