"""Offline arithmetic for published Tables 1, 2 and S2. Python standard library."""
import csv
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COLUMNS = ("local", "share", "specialist", "full")
PAIRS = (("share", "local"), ("specialist", "local"), ("share", "specialist"))
SPLITS = ("validation", "test")


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def analyze(means, contrasts):
    expected_means = {(table, split, r, weight) for split in SPLITS
                      for table, r, weight in (("1", "3", "publication"),
                                               ("1", "10", "publication"),
                                               ("S2", "10", "publication"),
                                               ("S2", "10", "screen"))}
    values = {}
    for row in means:
        key = tuple(row[k] for k in ("table", "split", "round", "weight"))
        require(key not in values, f"duplicate mean row {key}")
        values[key] = {k: D(row[k]) for k in COLUMNS}
        require(all(0 <= v <= 100 for v in values[key].values()), f"invalid mean {key}")
    require(set(values) == expected_means, "unexpected or missing mean rows")
    for split in SPLITS:
        require(values["1", split, "10", "publication"] ==
                values["S2", split, "10", "publication"], f"S2 mismatch {split}")

    expected = {(s, r, a, b) for s in SPLITS for r in ("3", "10")
                for a, b in PAIRS + ((("full", "share"), ("full", "specialist"))
                                     if r == "10" else ())}
    results = {}
    for row in contrasts:
        s, r, a, b = key = tuple(row[k] for k in ("split", "round", "left", "right"))
        require(key in expected and key not in results, f"unexpected contrast {key}")
        point, lo, hi = (D(row[k]) for k in ("estimate", "lower95", "upper95"))
        require(-100 <= lo <= point <= hi <= 100, f"invalid interval {key}")
        pub = values["1", s, r, "publication"]
        diff = pub[a] - pub[b]
        # Three independently rounded numbers, each within 0.005 percentage points.
        require(abs(diff - point) <= D("0.015"), f"rounding mismatch {key}")
        screen_diff = None
        if r == "10":
            screen = values["S2", s, r, "screen"]
            screen_diff = screen[a] - screen[b]
        results[key] = (point, lo, hi, diff, screen_diff)
    require(set(results) == expected, "missing contrasts")
    return results


def report(results):
    yield "Recall differences in percentage points. Intervals copied from Table 2."
    yield "Split       R  Comparison             Published [95% interval]   T1 diff   S2 equal"
    for (s, r, a, b), (point, lo, hi, diff, equal) in results.items():
        other = "n/a" if equal is None else f"{equal:+.2f}"
        label = f"{a} - {b}"
        yield (f"{s:10} {r:>2}  {label:21} {point:+6.2f} [{lo:+5.2f}, {hi:+5.2f}]"
               f"  {diff:+8.2f}  {other:>8}")
    gap = max(abs(row[0] - row[3]) for row in results.values())
    yield f"{len(results)} contrasts checked. Largest rounding discrepancy: {gap:.2f} pp."
    yield "All 8 publication-weighted endpoint means match between Tables 1 and S2."


if __name__ == "__main__":
    for line in report(analyze(read("means.csv"), read("contrasts.csv"))):
        print(line)
