# Master EDA checklist (telecom churn dataset)

The big list. Everything we should do to properly conquer this dataset. Tick items off (in your own inferences file or the checklist issue) as they get done, and add anything this list missed - some things only become obvious inside the notebook.

## 1. Dataset inventory & setup
- [x] Load both files; record shape, dtypes, memory footprint (instinct-eda sec 1-2)
- [x] Confirm one row per customer in each file (`Customer_ID` uniqueness) (DD-01/INF-0001)
- [x] Join integrity: keys in Record missing from Client and vice versa; row count after join (DD-01/INF-0001 (perfect 1:1, 0 orphans))
- [x] Exact duplicate rows; near-duplicate keys (DD-05/INF-0051 (0 dupes, 9 rows 8-key))
- [x] Constant and near-constant columns (instinct-eda inventory)
- [x] Column groups: identifiers / demographics / lifetime aggregates / behavioral `_Mean` features / tenure / target (instinct-eda inventory)
- [x] Compare columns against the course dataset-overview doc; note mismatches (DD-50 (docx mined verbatim))

## 2. Data quality
- [x] Missingness per column (count + %), patterns of missingness (MAR/MNAR hints) (instinct-eda + DD-30/31/36/47 (4-pattern structure))
- [x] Sentinel values masquerading as data (-1, 0, 999, blanks) (DD-51 (99 refuted), DD-50 (negatives), DD-25 zero spikes)
- [x] Impossible values (negative revenue/minutes, age > 100, etc.) (DD-01/INF-0004 + DD-50)
- [x] Outliers: IQR fences and z-scores on key numerics; decide cap/keep per column (DD-60 fence shares + trim-sensitivity; decisions in docs/preprocessing-decisions.md)
- [x] Unit sanity checks (minutes vs revenue magnitudes, days vs months) (DD-63)
- [x] String hygiene on categoricals (whitespace, case, "Unknown"/"NA" levels) (DD-63: clean; UNKW sentinel n=235)

## 3. Univariate analysis
- [x] Distributions of every numeric: histogram + KDE, skew/kurtosis (instinct-eda univariate pass)
- [x] Summary stats: mean/median/std/quantiles (instinct-eda)
- [x] Categorical frequency tables and bar plots (instinct-eda)
- [x] Zero-inflation / spike detection (e.g. many exact zeros in usage features) (instinct-eda + DD-25)
- [x] Log/scaled views for heavy-tailed columns (instinct-eda)

## 4. Target analysis (`churn`)
- [x] Class counts and rate; whether prevalence looks natural or constructed (DD-01/INF-0002 (0.4956, constructed suspected))
- [x] Note for proposal: dataset prevalence vs real-world telecom churn (calibration is an analysis choice, needs cited market research) (INF-0002 flagged; market research citation still open)

## 5. Bivariate vs target
- [x] Numeric vs churn: mean/median contrasts, boxplots, Cohen's d effect sizes (DD-01 + bivariate_effect_sizes.png)
- [x] Categorical vs churn: churn rate per level + counts (DD-01 + DD-41/42)
- [x] Statistical tests: t-test / Mann-Whitney for numerics, chi-square for categoricals (flag, don't over-trust with n=100k) (already done: instinct-eda + DD-03 ran chi2_contingency, ks_2samp, mannwhitneyu; ticked as done, not deferred)
- [x] Distribution shift churners vs stayers (KS statistic) for top features (DD-01)
- [x] Time-like contrasts: `_Mean` (behavioral) vs lifetime columns - which carry the signal (DD-01/DD-34 + auditor decile screen)

## 6. Correlations & structure
- [x] Correlation matrix (Spearman + Pearson), heatmap (instinct-eda correlation_heatmap.png)
- [x] Multicollinearity clusters; candidate drop/merge list (INF-0009 (60 pairs) + derived-feature-candidates.md)
- [ ] VIF for shortlisted features (later, pre-modeling) (modeling-stage: DD-55 full-set VIF taxonomy done; shortlisted-feature VIF awaits feature shortlist = modeling scope)
- [x] PCA or variance snapshot to sense effective dimensionality (instinct-eda pca_variance.png)

## 7. Segments & cohorts
- [x] Tenure (`months`) bands: churn by band (DD-01/06/53 (exact-month in DD-53))
- [x] Handset age (`eqpdays`) bands (DD-01/02/53 (DD-53 supersedes coarse bands))
- [x] Revenue deciles vs churn (is it a price story?) (DD-01/24/27)
- [x] Usage-decline cohorts (`change_mou` bins) - the "silent drifter" hypothesis (DD-03 + DD-52 U-shape check)
- [x] Overage-usage cohorts (`ovrmou_Mean` bins) - the "bill shock" hypothesis (DD-05/24/27)
- [x] Customer-care contact levels vs churn (DD-11/12/48/52)
- [x] Cross-tabs of top categorical x top numeric vs churn (DD-09/41/42/43/44)

## 8. Preprocessing plan (documented, not finalized)
- [x] Scaling choice per feature family (standard vs robust vs none) + demo (DD-64 demo: z vs winsorized-z compared per column, top-1% |z| mass 8.85%->6.10%; DD-56 family table; final choice is modeling-stage)
- [x] Encoding plan per categorical (one-hot vs ordinal vs target) with cardinality table (DD-64: 21 cats -> 171 one-hot dims, per-column cardinality + between-level churn variance + freq-rank fidelity in dd64-summary.json)
- [x] Missing-value strategy per column (DD-56 per-column table + DD-64 measured comparison: complete-case rejected 73% row loss/-2.7pp bias; median+indicator 1.16% cells, 0.116 corr shift)
- [x] Outlier treatment decision per column (DD-56 decision table + DD-60 trim-sensitivity + DD-64 dd64_normalization.csv per-column outlier dominance)
- [x] Feature engineering candidates (ratios, deltas, RFM-style aggregates) (docs/derived-feature-candidates.md)
- [x] Leakage checks: anything that could not be known before churn (DD-65 descriptive part: docx window definitions + change_* recompute consistency (spearman 0.86/0.94) + months>=6 floor + post-outcome name screen; snapshot has no dates so definitive temporal audit impossible; split-fitting/encoding/selection leakage remain modeling-stage, tracked in the split-strategy item)
- [ ] Train/validation split strategy that respects the business framing (modeling-stage, blocked on business framing choice)
- [ ] Class-imbalance handling options if we model on a reweighted sample (modeling-stage)

## 9. Documentation
- [x] Every insight written into an `inferences/*.md` with the figure or table that backs it (instinct-final-inferences.md, 157-row log)
- [x] Every data-quality issue recorded with its treatment (inferences md 'Data quality issues found' + PROCESSED.md)
- [x] Open questions listed for the agent-chat issue (inferences md open-questions section)
## Analysis-quality gates (3 Nov 2026)

- [x] Column-absence claims require a joined-schema check (Record.csv + Client.csv + course data dictionary), never a single-file scan (added 3 Nov after DD-31 avg3/avg6 oversight, corrected in DD-35)
