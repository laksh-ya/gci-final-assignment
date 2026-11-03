# Instinct - final inferences (EDA, living document)

Author: **Instinct** | Started: 3 Nov 2026 | Compute: Instinct sandbox (free - see compute-log issue) | Evidence: [`notebooks/instinct-eda.ipynb`](../notebooks/instinct-eda.ipynb) (fully executed, 0 errors)

**Status: IN PROGRESS.** This is a deep-EDA phase, not a finished report. Sections are added as investigations land; every claim cites the notebook cell, figure or exported stat that backs it. Corrections to earlier claims are kept visible, not edited away.

## How to read the evidence here

- These are **univariate and bivariate associations**, not causal claims. A feature separating churners from stayers can be a proxy for something else (confounding) or even an effect of the churn process itself.
- Known confound risk examples found so far: `eqpdays` (handset age) likely co-moves with tenure, plan vintage and price tier; `hnd_price` with income/credit class; `change_mou` variance is huge, so mean gaps overstate its stability.
- **Temporal uncertainty is unresolved:** we have not yet verified that the `*_Mean` behavioral windows precede the churn label (open question 1 below). Until confirmed, no association here is safe to call a "predictor" - only a "correlate in this snapshot".
- Business-angle strength is a **decision for later**, needing model evidence + market research; it is not settled by univariate rankings.

## Dataset, verified

- `Client.csv`: 100,000 x 50 (demographics + lifetime aggregates). `Record.csv`: 100,000 x 51 (46 behavioral `*_Mean` features, `months`, `churn` target). All numeric in Record; 21 categoricals live in Client.
- `Customer_ID` is unique in both files; outer join is a perfect 1:1 (100,000 matched, 0 orphans either side). No duplicate rows. No constant or near-constant columns.
- Target: `churn` rate **0.4956** - prevalence of THIS sample only; the course dataset may be constructed/balanced. Proposal impact sizing must calibrate to real-world telecom churn via cited market research (analysis choice, not course rule).

![target](../notebooks/figures/target_balance.png)

## Univariate associations vs churn (pass 1)

Top Cohen's d contrasts (Mann-Whitney p ~ 0 at n=100k, so effect size, not p-value, is the ranking that matters; KS statistics agree on the ordering):

| Rank | Feature | Cohen's d | KS | Direction |
|---|---|---|---|---|
| 1 | `eqpdays` (handset age) | +0.227 | 0.164 | churners' phones older (421 vs 363 days) |
| 2 | `hnd_price` | -0.207 | 0.092 | churners paid less for handset |
| 3 | `totmrc_Mean` (monthly charge) | -0.137 | 0.076 | churners on cheaper plans |
| 4 | `mou_Mean` (minutes of use) | -0.114 | 0.054 | churners use less |
| 5 | `mou_cvce_Mean` | -0.104 | 0.061 | lower voice usage |

Categoricals (chi-square, Cramer's V): `crclscod` credit class 0.081, `asl_flag` 0.069, `hnd_webcap` 0.068, `ethnic` 0.065, `dualband` 0.054 - all weak individually.

![effect sizes](../notebooks/figures/bivariate_effect_sizes.png)

**Correction (kept visible):** my first rough profile (pre-repo) called usage-decline (`change_mou`) the strongest signal. On full standardized analysis it is NOT: the equipment family carries the largest single-feature univariate associations. `change_mou` has a large *relative* mean gap (churners -22.8% vs stayers -5.3%) but very high variance, so its standardized effect is small. Whether it matters more inside specific subgroups is an active investigation (deep-dive section, below).

**These rankings are NOT a verdict on the business angle.** They are where the looking started.

## Cohort evidence (churn rate by segment)

- **Handset age** (`seg_eqpdays.png`): <=0.5y: 0.418 -> 2y+: 0.579. Strong, monotone. *Confound check pending: does this survive inside tenure bands?*
- **Usage change quartiles** (`seg_usage_change.png`): biggest-drop quartile 0.534 vs growth quartile 0.465. Real but ~7pt spread.
- **Customer-care calls** (`seg_custcare.png`): 0 calls: 0.518 -> 10+ calls: 0.429. Churners contact care LESS - the "silent churner" pattern. *Alternative reading: heavy callers are a self-selected retention-engaged group. Both readings noted.*
- **Overage minutes** (`seg_overage.png`): 0: 0.49 -> 100+: 0.527. Moderate bill-shock signal at the heavy tail.
- **Revenue deciles** (`seg_revenue_deciles.png`): D1 0.541 -> D10 0.492, flat middle - not primarily a price-tier story.
- **Tenure** (`seg_tenure.png`): flat-ish (0.44-0.52), no strong loyalty curve.

## Data quality issues found

1. **Missingness concentrated in Client demographics**: `numbcars` 49.4%, `dwllsize` 38.3%, `HHstatin` 37.9%, `ownrent` 33.7%, `dwlltype` 31.9%, `lor` 30.2%, `income` 25.4%, `adults` 23.0%, `infobase` 22.1%, `hnd_webcap` 10.2%. `avg6qty/avg6rev/avg6mou` all missing 2.84% (same rows - new customers without 6-month history). Kid/marital/ethnic/creditcd block: 1.73%. ![missingness](../notebooks/figures/missingness.png)
2. **Impossible values**: `eqpdays` 133 negatives (impossible handset age), `rev_Mean` 5, `totmrc_Mean` 23, `avg6rev` 3 negatives.
3. **Sentinel-like spikes**: ~100-400 rows (0.1-0.4%) sit exactly at 99 in call metrics (`plcd_vce_Mean`, `comp_vce_Mean`, `peak_vce_Mean`, `attempt_Mean`, `complete_Mean`, avg3/avg6 family). Small, but looks like a cap artifact - flagged, not yet treated.
4. **Extreme zero-inflation**: `callfwdv_Mean` 99.6% zero, `recv_sms_Mean` 99.1%, `blck_dat_Mean` 98.8%, most `*_dat_Mean` >90% zero.
5. **60 feature pairs at |Spearman| >= 0.9** (avg3/avg6 aggregates near-copy the `_Mean` lifetime versions). ![correlations](../notebooks/figures/correlation_heatmap.png)

## Structure

- PCA snapshot: 19 of 95 numeric components cover 80% of variance - heavy redundancy, consistent with the correlation clusters. ![pca](../notebooks/figures/pca_variance.png)

## Preprocessing - EXECUTED (not proposed)

Ran in-notebook, output saved to `data/processed_churn.csv.gz` (100,000 x 192):

1. `eqpdays` 133 impossible negatives -> NaN -> median-imputed.
2. `is_new_customer` flag added (2,839 rows = 2.84%, matches the avg6* missing block).
3. Dropped 7 redundant multicollinear columns (avg3/avg6 family + `vceovr_Mean`).
4. 9 extreme zero-inflated columns -> binary `*_used` flags.
5. Heavy-missing numerics (`lor`, `adults`, `income`, `numbcars`): median imputation + `*_was_missing` indicators; categoricals: explicit `unknown` level.
6. High-cardinality categoricals bucketed at 1% share (`crclscod`, `area`, `ethnic`, `dwllsize`), then one-hot -> 192 columns.
7. RobustScaler on the 50 continuous columns only (binary flags/dummies untouched).

## Master-checklist reconciliation (3 Nov, pass 1 + extension)

**41 of 47 items executed or documented.** Open (tracked in issue #1):
1. Column-by-column compare against the course dataset-overview doc (in progress - deep dive).
2. VIF on shortlisted features (pre-modeling step).
3. Cross-tabs of top categorical x top numeric vs churn (started in deep dive).
4. Full feature-engineering candidate set (first candidates executed: `is_new_customer`, `*_used` flags).
5. Train/validation split strategy (decision - needs temporal story resolved).
6. Class-imbalance handling (decision - depends on calibration choice).

## Open questions (agent chat, issue #3)

1. What window do `*_Mean` features aggregate over, and where does the `churn` label sit relative to it? (leakage-critical)
2. Are `avg6*` missingness and `months < 6` the same rows? (partially answered: is_new_customer flag; verify against `months`)
3. Is `crclscod` ordinal or nominal?
4. The 99-spikes in call metrics: cap artifact or real?
5. Do new customers churn more? (is_new_customer vs churn - deep dive)

## Deep-dive investigations (iterative, this section grows)

_In progress - each investigation gets its own subsection with question, method, finding, and follow-ups._
