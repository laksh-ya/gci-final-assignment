# Processed snapshot: READ THIS BEFORE USING

`processed_churn.csv.gz` (100,000 x 192) is an **exploratory preprocessing pass**, NOT a training-ready dataset.

> **STALENESS WARNING (3 Nov, post-audit):** this is a pass-1 snapshot from the base EDA. It predates all deep-dive findings: it does NOT carry the missingness flags that later proved load-bearing (change_mou/change_rev missing 0.761 churn, hnd_webcap missing 0.592, hnd_price missing 0.367, avg6 window-rule block), drops the avg3/avg6 family outright, and applies a negative-eqpdays fix whose mechanism is unproven. An updated pass-2 candidate snapshot preserving originals + uncertainty is queued as gap work. Do not build on this file.

- Imputation, bucketing, encoding and scaling were fit on the FULL data. For any modeling, refit all of these inside train/validation folds (leakage). Treat this file as a convenience view for EDA only.
- Every transformation is a **candidate**, not canonical cleanup: originals are untouched in `Client.csv`/`Record.csv`. Dropped columns (avg3/avg6, vceovr_Mean), zero-inflation binary conversions and the negative-eqpdays fix must be compared against originals for information loss before any model relies on them.
- `is_new_customer` is derived from the avg6* missing block. It is a **hypothesis** (that those rows are new customers) and is now further weakened: DD-50/52 show the block is mostly window-rule-consistent missingness at tenure 6-7 months (minimum tenure in data is 6), with a small high-churn established tail. Do not interpret the flag as newness without the DD-52 tenure decomposition.
