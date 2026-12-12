# Quantitative Research Examples

The easiest way to understand a research check is to see it fail. Each example will pair a deliberately flawed input with a corrected version, a command to run and an explanation of the difference. Start with the README, inspect the sample data and reproduce the result locally. Synthetic observations will be labelled. Contributions should include a minimal example and explain what the check establishes.

## 01 · When a blank becomes zero

In this synthetic tracker, A and D report 12 and 6. C reports a real zero.
B has no observation. If a spreadsheet export fills B with zero, the sum stays
at 18 but the mean of observed values falls from 6 to 4.5.

From the repository root, run these commands separately with Python 3.8 or later.
No packages or network access are required.

```sh
python3 01-missing-values/check.py flawed.csv
# FAIL: blank became zero for B
# Exit status 1 is intentional.

python3 01-missing-values/check.py corrected.csv
# PASS: no blanks became zero
# Exit status 0
```

Compare the exports with [source.csv](01-missing-values/source.csv).
The rows move, so the check matches IDs. It flags B even when zero is written
as 0.00. C stays zero in both files. Passing only rules out blank-to-zero
conversions. Other changes to measured values need separate checks.

[Useful Goods Co](https://usefulgoodsco.com/) · quantitativeresearch@usefulgoodsco.com
