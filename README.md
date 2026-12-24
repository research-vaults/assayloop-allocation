# When Should an Agent Use a Specialist Tool?
## Allocating Experimental Decisions in AssayLoop

AAAI 2027 Agentic Laboratories workshop · Aggregate reproduction, version 1

The choice of reference changes the conclusion. On the retrospective test split, early sharing improved round-10 recall over the local default by **3.17 percentage points**. The comparison with the specialist alone was smaller and its interval included zero. The paper therefore supports an improvement over the default without establishing additional benefit over the specialist.

| Test contrast at round 10 | Published difference (percentage points) | Pointwise 95% interval | Difference from Table S2 with equal screen weights |
|---|---:|---:|---:|
| Early sharing minus local default | +3.17 | [+1.60, +4.85] | +3.14 |
| Early sharing minus specialist | +0.87 | [−0.51, +2.33] | +0.23 |
| Full sharing minus early sharing | +0.15 | [−0.21, +0.59] | +0.14 |

The intervals apply only to the published publication-weighted comparisons. An interval containing zero does not demonstrate equivalence. The split names follow the paper. Both splits were inspected during development.

## Quickstart

Run these commands from the repository root with Python 3.9 or newer. Both use the standard library and run offline, without credentials, downloads or additional packages.

```sh
python3 -B report.py
python3 -B -m unittest -v
```

The report prints all 16 Table 2 comparisons, the differences computed from Table 1 and the ten endpoint differences available with equal screen weights. Expect a maximum discrepancy of 0.01 percentage points and eight matching endpoint means. The tests verify the [checksums](SHA256SUMS), check the main findings and reject missing, duplicated or inconsistent entries.

## Sources and conventions

The source edition has nine main-paper pages followed by supplementary pages S1–S4. The combined document has SHA-256 `7f0f1fde02dcd5b532eb71ccfc37f9803d3308058e20d25275cc8ac5270e49d5`. The standalone supplement has SHA-256 `43ce5db24f6a5bef59ab94baf20e58848146141a4b054e4a2d85a4130db08cb8`.

| Source | Transcribed fields | File |
|---|---|---|
| Table 1, page 4 | Recall (%) at rounds 3 and 10 by split and comparison group | [means.csv](means.csv) |
| Table 2, page 5 | Paired differences and pointwise 95% publication-bootstrap limits, all in percentage points | [contrasts.csv](contrasts.csv) |
| Table S2, page S2 (combined page 11) | Four split summary rows, recall (%) only, excluding the counts in parentheses | [means.csv](means.csv) |

The columns `local`, `share`, `specialist` and `full` denote Local 3+7, Early sharing, AssayFormer only and Full sharing. A contrast is left minus right. Publication weighting gives each publication equal influence (10 validation and 15 test publications). Screen weighting gives each of the 20 screens in each split equal influence. Table S2 supplies only round-10 summaries, so the round-3 entries in the last column of the report are unavailable.

## What the checks establish

[The analysis](report.py) uses decimal arithmetic. For example, subtracting the displayed test means gives 23.23 − 20.05 = 3.18 points. The published paired estimate is 3.17. Each of the two displayed means and the paired estimate can differ from its unrounded value by up to 0.005 points. The check allows their sum, 0.015 points, for each contrast. It also cross-checks the publication-weighted means against Table S2 and computes the alternative differences directly from its screen-weighted rows.

Only printed summaries are included. The interval endpoints are transcribed and checked for ordering. Re-estimating them would require the underlying paired observations. This package cannot reproduce individual records, establish independent confirmation, or isolate a causal mechanism.
