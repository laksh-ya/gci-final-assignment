# Master EDA checklist (telecom churn dataset)

The big list. Everything we should do to properly conquer this dataset. Tick items off (in your own inferences file or the checklist issue) as they get done, and add anything this list missed - some things only become obvious inside the notebook.

## 1. Dataset inventory & setup
- [ ] Load both files; record shape, dtypes, memory footprint
- [ ] Confirm one row per customer in each file (`Customer_ID` uniqueness)
- [ ] Join integrity: keys in Record missing from Client and vice versa; row count after join
- [ ] Exact duplicate rows; near-duplicate keys
- [ ] Constant and near-constant columns
- [ ] Column groups: identifiers / demographics / lifetime aggregates / behavioral `_Mean` features / tenure / target
- [ ] Compare columns against the course dataset-overview doc; note mismatches

## 2. Data quality
- [ ] Missingness per column (count + %), patterns of missingness (MAR/MNAR hints)
- [ ] Sentinel values masquerading as data (-1, 0, 999, blanks)
- [ ] Impossible values (negative revenue/minutes, age > 100, etc.)
- [ ] Outliers: IQR fences and z-scores on key numerics; decide cap/keep per column
- [ ] Unit sanity checks (minutes vs revenue magnitudes, days vs months)
- [ ] String hygiene on categoricals (whitespace, case, "Unknown"/"NA" levels)

## 3. Univariate analysis
- [ ] Distributions of every numeric: histogram + KDE, skew/kurtosis
- [ ] Summary stats: mean/median/std/quantiles
- [ ] Categorical frequency tables and bar plots
- [ ] Zero-inflation / spike detection (e.g. many exact zeros in usage features)
- [ ] Log/scaled views for heavy-tailed columns

## 4. Target analysis (`churn`)
- [ ] Class counts and rate; whether prevalence looks natural or constructed
- [ ] Note for proposal: dataset prevalence vs real-world telecom churn (calibration is an analysis choice, needs cited market research)

## 5. Bivariate vs target
- [ ] Numeric vs churn: mean/median contrasts, boxplots, Cohen's d effect sizes
- [ ] Categorical vs churn: churn rate per level + counts
- [ ] Statistical tests: t-test / Mann-Whitney for numerics, chi-square for categoricals (flag, don't over-trust with n=100k)
- [ ] Distribution shift churners vs stayers (KS statistic) for top features
- [ ] Time-like contrasts: `_Mean` (behavioral) vs lifetime columns - which carry the signal

## 6. Correlations & structure
- [ ] Correlation matrix (Spearman + Pearson), heatmap
- [ ] Multicollinearity clusters; candidate drop/merge list
- [ ] VIF for shortlisted features (later, pre-modeling)
- [ ] PCA or variance snapshot to sense effective dimensionality

## 7. Segments & cohorts
- [ ] Tenure (`months`) bands: churn by band
- [ ] Handset age (`eqpdays`) bands
- [ ] Revenue deciles vs churn (is it a price story?)
- [ ] Usage-decline cohorts (`change_mou` bins) - the "silent drifter" hypothesis
- [ ] Overage-usage cohorts (`ovrmou_Mean` bins) - the "bill shock" hypothesis
- [ ] Customer-care contact levels vs churn
- [ ] Cross-tabs of top categorical x top numeric vs churn

## 8. Preprocessing plan (documented, not finalized)
- [ ] Scaling choice per feature family (standard vs robust vs none) + demo
- [ ] Encoding plan per categorical (one-hot vs ordinal vs target) with cardinality table
- [ ] Missing-value strategy per column
- [ ] Outlier treatment decision per column
- [ ] Feature engineering candidates (ratios, deltas, RFM-style aggregates)
- [ ] Leakage checks: anything that could not be known before churn
- [ ] Train/validation split strategy that respects the business framing
- [ ] Class-imbalance handling options if we model on a reweighted sample

## 9. Documentation
- [ ] Every insight written into an `inferences/*.md` with the figure or table that backs it
- [ ] Every data-quality issue recorded with its treatment
- [ ] Open questions listed for the agent-chat issue
## Analysis-quality gates (3 Nov 2026)

- [x] Column-absence claims require a joined-schema check (Record.csv + Client.csv + course data dictionary), never a single-file scan (added 3 Nov after DD-31 avg3/avg6 oversight, corrected in DD-35)
