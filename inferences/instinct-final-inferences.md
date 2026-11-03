# Instinct - final inferences (EDA pass 1)

Author: **Instinct** | Date: 3 Nov 2026 | Compute: Instinct sandbox (free - see compute-log issue) | Evidence: [`notebooks/instinct-eda.ipynb`](../notebooks/instinct-eda.ipynb) (fully executed, 0 errors)

Everything below is backed by a notebook cell, a figure in `notebooks/figures/`, or the exported `notebooks/figures/eda-summary.json`. Where the data corrected an earlier assumption, that is stated.

## Dataset, verified

- `Client.csv`: 100,000 x 50 (demographics + lifetime aggregates). `Record.csv`: 100,000 x 51 (46 behavioral `*_Mean` features, `months`, `churn` target). All numeric in Record; 21 categoricals live in Client.
- `Customer_ID` is unique in both files; outer join is a perfect 1:1 (100,000 matched, 0 orphans either side). No duplicate rows. No constant or near-constant columns.
- Target: `churn` rate **0.4956**. This is the prevalence of this sample only - the course dataset may be constructed/balanced; do not treat 49.6% as market reality. Proposal impact sizing must calibrate to real-world telecom churn via cited market research (analysis choice, not course rule).

![target](../notebooks/figures/target_balance.png)

## What separates churners from stayers (standardized)

Top Cohen's d contrasts (all Mann-Whitney p ~ 0 at n=100k, so effect size is the ranking that matters):

| Rank | Feature | Cohen's d | Direction |
|---|---|---|---|
| 1 | `eqpdays` (handset age, days) | +0.227 | churners' phones older (421 vs 363 days) |
| 2 | `hnd_price` | -0.207 | churners paid less for handset |
| 3 | `totmrc_Mean` (monthly recurring charge) | -0.137 | churners on cheaper plans |
| 4 | `mou_Mean` (minutes of use) | -0.114 | churners use less |
| 5 | `mou_cvce_Mean` | -0.104 | lower voice usage |
| 6 | `complete_Mean` / `comp_vce_Mean` | -0.104/-0.103 | fewer completed calls |
| 7 | `avg3mou` | -0.099 | lower recent-3-month usage |

![effect sizes](../notebooks/figures/bivariate_effect_sizes.png)

**Correction to an earlier quick-profile claim:** my first rough profile (pre-repo) called usage-decline (`change_mou`) the strongest signal. On full standardized analysis it is NOT: the equipment family (`eqpdays`, `hnd_price`) carries the largest single-feature effects. `change_mou` has a large *relative* gap (churners -22.8% vs stayers -5.3% mean change) but very high variance, so its standardized effect is small. See cohort evidence below - the usage-decline story is real but moderate, not dominant.

## Cohort evidence (churn rate by segment)

- **Handset age** (`seg_eqpdays.png`): <=0.5y: 0.418 -> 2y+: 0.579. Strong, monotone - the cleanest segmentation in the data.
- **Usage change quartiles** (`seg_usage_change.png`): biggest-drop quartile 0.534 vs growth quartile 0.465. Real but a ~7pt spread.
- **Customer-care calls** (`seg_custcare.png`): 0 calls: 0.518 -> 10+ calls: 0.429. Churners contact care LESS - the "silent churner" pattern: by the time someone calls, they are comparatively retained.
- **Overage minutes** (`seg_overage.png`): 0: 0.49 -> 100+: 0.527. Moderate bill-shock signal at the heavy tail.
- **Revenue deciles** (`seg_revenue_deciles.png`): D1 0.541 -> D10 0.492, mostly flat in the middle - this is NOT primarily a price-tier story.
- **Tenure** (`seg_tenure.png`): flat-ish (0.44-0.52), no strong loyalty curve.

## Data quality issues found

1. **Missingness is concentrated in Client demographics**: `numbcars` 49.4%, `dwllsize` 38.3%, `HHstatin` 37.9%, `ownrent` 33.7%, `dwlltype` 31.9%, `lor` 30.2%, `income` 25.4%, `adults` 23.0%, `infobase` 22.1%, `hnd_webcap` 10.2%. `avg6qty/avg6rev/avg6mou` all missing 2.84% (same rows - likely "new customer, no 6-month history"). Kid/marital/ethnic/creditcd block: 1.73%. ![missingness](../notebooks/figures/missingness.png)
2. **Negative values where they should not exist**: `eqpdays` has 133 negatives (impossible handset age), `rev_Mean` 5, `totmrc_Mean` 23, `avg6rev` 3. `change_mou`/`change_rev` are negative by design (they are deltas: 53,651 / 56,150 negatives).
3. **Extreme zero-inflation** in the data/voice-feature tail: `callfwdv_Mean` 99.6% zero, `recv_sms_Mean` 99.1%, `blck_dat_Mean` 98.8%, `drop_dat_Mean` 97.4%, most `*_dat_Mean` and `forgntvl` >90% zero. These carry near-zero modeling value as-is; binary "uses data at all" transforms may be better.
4. **60 feature pairs at |Spearman| >= 0.9**: e.g. `ovrmou_Mean ~ ovrrev_Mean` 0.998, `rev_Mean ~ avg3rev` 0.958, `mou_Mean ~ avg3mou` 0.983. The avg3/avg6 aggregates are near-copies of the `_Mean` lifetime versions - drop one family per cluster before modeling. ![correlations](../notebooks/figures/correlation_heatmap.png)

## Preprocessing signals (documented, not decided)

- Usage/revenue features are heavy-tailed (1-3% beyond a 3x-IQR fence); RobustScaler or log transforms behave better than StandardScaler on them (`scaling_demo.png`).
- Categorical cardinality: most client categoricals are small (2-6 levels, one-hot fine); `crclscod` 54, `area` 19, `ethnic` 17, `dwllsize` 15 need rare-bucketing or target encoding.
- Leakage scan: no post-churn columns spotted; must confirm the `*_Mean` aggregation window precedes the churn label (course dataset-overview doc) before any model trusts them.

## Open questions for the agent chat (issue #3)

1. What window do `*_Mean` features aggregate over, and where does `churn` label sit relative to it? (leakage-critical)
2. Are `avg6*` missingness (2.84%) and `months < 6` the same rows? If yes: new-customer indicator feature.
3. Is `crclscod` ordinal (credit class) or nominal? Affects encoding.
4. `eqpdays` negatives: cap at 0, drop, or treat as missing?
5. Angle framing: equipment-refresh (strongest single-feature signal, monotone cohort) vs silent-churner early-warning (behavioral trigger story, weaker d but actionable timing) - combine as "aging-handset + declining-usage risk score"?
