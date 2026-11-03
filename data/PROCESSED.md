# Processed snapshot: READ THIS BEFORE USING

`processed_churn.csv.gz` (100,000 x 192) is an **exploratory preprocessing pass**, NOT a training-ready dataset.

- Imputation, bucketing, encoding and scaling were fit on the FULL data. For any modeling, refit all of these inside train/validation folds (leakage). Treat this file as a convenience view for EDA only.
- Every transformation is a **candidate**, not canonical cleanup: originals are untouched in `Client.csv`/`Record.csv`. Dropped columns (avg3/avg6, vceovr_Mean), zero-inflation binary conversions and the negative-eqpdays fix must be compared against originals for information loss before any model relies on them.
- `is_new_customer` is derived from the avg6* missing block. It is a **hypothesis** (that those rows are new customers) until the course dataset definitions substantiate it - see open question 2 in the inferences doc.
