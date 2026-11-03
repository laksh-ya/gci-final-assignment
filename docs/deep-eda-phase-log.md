# Deep-EDA phase log

User target (3 Nov 2026): "100 hours at least", "1000 inferences" - tracked as ambition, never as a completion claim. Two separate clocks are kept:

- **Elapsed**: wall-clock between phase start and now.
- **Actual work**: summed active analysis time per cycle (notebook runs + inspection + write-up). Wall-clock waiting is never counted.

| Cycle start (IST) | Investigation | Actual work (min) | New inferences | Commit |
|---|---|---|---|---|
| 2026-11-03 12:40 | EDA pass 1 + extension (inventory, tests, executed preprocessing) | ~35 | INF-0001..0022 | a726cb5, 07b510f |
| 2026-11-03 12:51 | DD-01: confounds, subgroups, trend shapes (16 cells, executed, figures personally inspected) | ~20 | INF-0023..0033 | (this commit) |
