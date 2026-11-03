# Instinct - final inferences (EDA, living document)

> **Reading the log (3 Nov, post-audit):** `descriptive-finding` = posthoc descriptive association from exploratory dives (not independently validated); `hypothesis` = proposed, untested; `moderation` = interaction observation; `negative-result` = tested and refuted; `corrected` = superseded by later evidence (see claim register); `closed` = question resolved. Robustness-tested claims are tracked in `docs/claim-register.md`.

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

1. **Missingness concentrated in Client demographics**: `numbcars` 49.4%, `dwllsize` 38.3%, `HHstatin` 37.9%, `ownrent` 33.7%, `dwlltype` 31.9%, `lor` 30.2%, `income` 25.4%, `adults` 23.0%, `infobase` 22.1%, `hnd_webcap` 10.2%. `avg6qty/avg6rev/avg6mou` all missing 2.84% (same rows). ~~new customers~~ DD-50/52: minimum tenure is 6 months and missingness concentrates 100% at month 6 / 26% at month 7 - consistent with a 6-month-history window rule (hypothesis, not proven), with a small anomalous established tail (8.7% of the block, high churn). Kid/marital/ethnic/creditcd block: 1.73%. ![missingness](../notebooks/figures/missingness.png)
2. **Impossible values**: `eqpdays` 133 negatives (impossible handset age), `rev_Mean` 5, `totmrc_Mean` 23, `avg6rev` 3 negatives.
3. **Sentinel-like spikes**: ~100-400 rows (0.1-0.4%) sit exactly at 99 in call metrics (`plcd_vce_Mean`, `comp_vce_Mean`, `peak_vce_Mean`, `attempt_Mean`, `complete_Mean`, avg3/avg6 family). ~~looks like a cap artifact~~ REFUTED (DD-51): exact-99 counts match neighbor bins, maxima far exceed 99; a bin-width illusion. Closed as negative result.
4. **Extreme zero-inflation**: `callfwdv_Mean` 99.6% zero, `recv_sms_Mean` 99.1%, `blck_dat_Mean` 98.8%, most `*_dat_Mean` >90% zero.
5. **60 feature pairs at |Spearman| >= 0.9** (avg3/avg6 aggregates near-copy the `_Mean` lifetime versions). ![correlations](../notebooks/figures/correlation_heatmap.png)

## Structure

- PCA snapshot: 19 of 95 numeric components cover 80% of variance - heavy redundancy, consistent with the correlation clusters. ![pca](../notebooks/figures/pca_variance.png)

## Preprocessing - EXECUTED (not proposed)

Ran in-notebook, output saved to `data/processed_churn.csv.gz` (100,000 x 192):

1. `eqpdays` 133 negatives (-1..-5d) -> NaN -> median-imputed. Mechanism unproven (construction offset consistent, not established - DD-50/52); originals preserved in Record.csv.
2. `is_new_customer` flag added (2,839 rows = 2.84%, matches the avg6* missing block). WEAKENED (DD-45/50/52): the block is mostly window-rule-consistent missingness at tenure 6-7 months, not established newness; treat flag as hypothesis label only.
3. Dropped 7 redundant multicollinear columns (avg3/avg6 family + `vceovr_Mean`).
4. 9 extreme zero-inflated columns -> binary `*_used` flags.
5. Heavy-missing numerics (`lor`, `adults`, `income`, `numbcars`): median imputation + `*_was_missing` indicators; categoricals: explicit `unknown` level.
6. High-cardinality categoricals bucketed at 1% share (`crclscod`, `area`, `ethnic`, `dwllsize`), then one-hot -> 192 columns.
7. RobustScaler on the 50 continuous columns only (binary flags/dummies untouched).

## Master-checklist reconciliation (3 Nov, pass 1 + extension)

**Checklist truth pass (3 Nov, post-audit): the old '41 of 47' count was stale. Reconciled against the actual checklist (48 items): 36 ticked with evidence pointers, 12 genuinely open.** (Updated 21:17 IST: now 45/48 ticked with evidence links after DD-60/61/62/63/64/65; the 3 remaining open items - shortlisted-feature VIF, split strategy, class-imbalance - are modeling-stage by construction. Leakage's descriptive part is DD-65.) Open items: per-column outlier fences/treatment, unit sanity, string hygiene, formal statistical tests, VIF, and the 7-item preprocessing-decision family (scaling/encoding/missing-strategy/outliers/leakage/split/class-imbalance). These 12 are the substantive gap queue, not oversights.
6. Class-imbalance handling (decision - depends on calibration choice).

### DD-02 (3 Nov 2026) - the ~10-month boundary, robustness + source definitions. Notebook: `notebooks/instinct-deep-dive-02.ipynb`

**Source definitions recovered (course overview docx).** `churn` = "instance of churn between 31-60 days after observation date" - the label sits 1-2 months AFTER the feature snapshot, which substantially answers open question 1 (features precede the label; the doc itself flags residual ambiguity as intended). `change_mou` is a PERCENTAGE vs the prior 3-month average (DD-01's axis reads as %). `crclscod` has no stated ordering - nominal. No contract/upgrade-eligibility field exists anywhere in the doc.

**[SUPERSEDED by DD-53 - unconditional step real but largely tenure composition; sharp-local-cliff interpretation not supported]** ~~The eqpdays cliff is real and sharp.~~ Fixed 30-day windows: (270,300] -> (300,330] jumps +0.23 (n 4,907 / 7,423 - tight CIs, `dd02_eqpdays_30d.png`). 10-day zoom localizes the step at exactly 300 (`dd02_eqpdays_cliff_zoom.png`). Stable across quantile binning q=10/20/40 (`dd02_eqpdays_bin_sensitivity.png`). Not a binning artifact. Top values cluster at 306-334 (no exact-300 mass point - not a cap artifact).

**Tenure has the SAME boundary - and my pass-1 "flat tenure" claim was wrong.** At 1-month resolution (`dd02_months_1mo.png`): churn declines through months 5-9 (to 0.28-0.34), then CLIFFS +0.249 at month 10->11 (0.40 -> 0.64), then drifts down. INF-0010 corrected: the 6-band view averaged this structure away. Coincident boundaries - eqpdays 300 days ~ 9.9 months, tenure 10-11 months - point at ONE underlying mechanism: either a real ~10-month contract/installment boundary or a dataset-construction stratum. The doc offers no eligibility field, so the mechanism is UNRESOLVED (INF-0040). No upgrade-eligibility claim is made.

**Construction check clean:** handset older than service in only 5.15% of rows, churn 0.478 vs 0.497 - no anomaly (`dd02_eqpdays_vs_service.png`).

### DD-03 (3 Nov 2026) - categorical drivers, risk-pool profile, 2D interactions, missingness. Notebook: `notebooks/instinct-deep-dive-03.ipynb` (raw joined frame, raw column names)

**crclscod (credit class) is the strongest categorical by far.** 38 levels with n>=30 spread churn from 0.19 (D5) to 0.62 (A2) (`dd03_crclscod_full.png`). The biggest levels (AA 36.6k rows, A 17.0k, BA 12.7k) sit mid-high at 0.50-0.53. The pass-1 Cramer's V of 0.081 understates how wide the tails go. Per the course doc this is a nominal credit-class code - treat as risk-tier proxy, no ordering.

**The silent-churner interaction is real in 2D.** Lowest-usage deciles x biggest usage-decline deciles reach 0.60-0.71 churn (hottest cell: mou decile 2 x change decile 1 = 0.709, n=911). Usage decline raises churn at every usage level, not just the bottom (`dd03_2d_interactions.png`). And the eqpdays 300-400 band is the hottest band at EVERY usage decile (0.54-0.70) while 200-300 is the coolest (0.34-0.39) - the equipment cliff is not a usage-level confound.

**Negative results logged visibly:** demographic missingness does not separate churn (0/1/2 missing -> 0.489/0.517/0.479); income-missing adds only +0.03-0.05 uniformly across equipment bands. Custcare call intensity does NOT raise churn at any tenure band - the 3+-calls bin churns the same or less than the zero-call bin; the highest-churn tenure is 11-36 months at every custcare level. Complaint volume alone is not the churn driver it looked like in pass 1.

**Direction-only observations (thin cells, flagged):** roaming share climbs 0.487 -> 0.707 but the top bins hold n=544 and n=140; household active-line share falls 0.604 -> 0.485 with the most-alarming bucket at n=1,678.

**Correction to pass-1 claims:** the earlier "custcare contacts look risky" association is weakened by the tenure-split view (INF-0048); the missingness-signal hypothesis is dead (INF-0047).

### DD-04 (3 Nov 2026) - construction duplicate check + behavioral structure. Notebook: `notebooks/instinct-deep-dive-04.ipynb`

**The cliffs are not duplicate artifacts.** Zero exact duplicate rows, zero duplicate Customer_IDs, 9 rows sharing an identical 8-key profile; the eqpdays cliff after dedup is bit-identical (0.372/0.374 -> 0.603/0.624). This closes the construction-side robustness requirement before any mechanism claim; the mechanism itself (business vs dataset stratum) stays open (INF-0040).

**Network-experience counts invert the naive story.** Zero unanswered calls -> churn 0.569, 6+ unanswered -> 0.483 (n=70,962). Zero dropped+blocked -> 0.557, 12+ -> 0.483 (n=25,226). People who use the phone more accumulate more of every event type, including bad ones; the high-churn group is the ZERO-EVENT (disengaged) group, not the network-victim group. Before any network-quality claim, these need per-call rates (drops per attempted call), not means - queued for DD-05.

**Flat/negative results:** peak-voice share is flat vs churn (0.468-0.497); data share nearly flat; feature engagement is protective (call-waiting zero 0.514 vs heavy 0.463). Call completion mildly U-shaped (lowest-completion bin 0.571, n=2,237).

### DD-05 (3 Nov 2026) - per-call rates (confound check) + revenue/bill structure. Notebook: `notebooks/instinct-deep-dive-05.ipynb`

**The DD-04 inversion was a volume confound - and a small quality signal survives.** Per-attempt drop rates flatten the story to 0.465-0.531 across sextiles (n=15,307 each): only the top sextile lifts. Per-placed unanswered rates: 0.481-0.508. Network quality matters, but only at the top tail; most of the raw-count signal was usage volume.

**Price-per-unit beats spend level as the churn axis.** Effective $/minute (rev_Mean/mou_Mean) is monotone: 0.445 (<$0.05/min) -> 0.555 (>$1/min), every bin n>=5,200. Meanwhile plan charge (totmrc) is non-monotone: octile 1 peaks at 0.569, the TOP octile is LOWEST at 0.427. Together: high-spend customers stay (commitment), customers paying a high price PER MINUTE leave (price sensitivity). These are different people.

**Overage dose only matters at the extreme:** flat 0.465-0.495 from 0 to 50 minutes, lift to 0.522 only at 50+ (n=22,209) - refines DD-01's threshold-not-dose. **Bill instability both ways elevates churn:** change_rev biggest-drop decile 0.520, biggest-increase 0.513, stable mid 0.456-0.497.

**Usage-decline replicated independently:** avg3mou/avg6mou < 0.6 -> churn 0.592 (n=5,545), monotone toward 0.476 at stability. change_mou's signal is not an artifact of its formula.

### DD-06 (3 Nov 2026) - months-cliff robustness + equipment pack. Notebook: `notebooks/instinct-deep-dive-06.ipynb`

**The two cliffs are NOT equally solid.** The months 10->11 cliff is identical after dedup but only exists at 1-3 month resolution: 6-month windows smooth it away. The eqpdays 300-day cliff survived every binning. The months cliff is the fragile one. The months distribution also concentrates at the boundary: month 11 is the single largest bar (8,029 rows; months 10+11 = 12.3%). Either a real contract-term cohort or a construction stratum - the INF-0040 question stays open but the evidence leans construction-side for months specifically.

**Long-tenure tail:** churn falls from ~0.50 to 0.19 by 57-60 months (with a thin-n spike back at 60+). Veterans are near-locked-in.

**Equipment economics are strongly monotone:** handset price 0.575 (<$50) -> 0.346 ($200-300); refurbished handsets churn more at EVERY equipment age (0.534 vs 0.489). The 300-day cliff is invariant to equipment quality - present in both price tiers and both refurb categories, so it is not a handset-mix artifact. Delta is bigger for new handsets (+0.24) than refurbished (+0.08).

**Mild/flat:** multi-device households churn less (0.514 at 1 phone -> ~0.43 at 5-7); new_cell flat.

### DD-07 (3 Nov 2026) - crclscod x area confound + demographic pack. Notebook: `notebooks/instinct-deep-dive-07.ipynb`

**crclscod and area each carry their own conditional association, and crclscod's is much larger.** Splitting crclscod into global churn quartile tiers: the tier gradient (0.28-0.30 low -> 0.51-0.54 high) survives inside each of the 6 biggest areas, monotone everywhere. Area adds only 0.03-0.10 spread within tiers, mostly in the low-credit tiers. Credit class is the primary categorical driver; geography is a small second layer (`dd07_crc_x_area.png`).

**The demographic block is a near-total negative result.** Income bands: 0.481-0.500. Adults in household: 0.479-0.495. Number of kid age bands: 0.495-0.500. prizm_social_one: 0.485-0.527. Dwelling type, HHstatin, foreign travel: all within 0.48-0.52. Whatever drives churn in this dataset, it is usage behavior, equipment economics, tenure structure and credit class - not who the customer is demographically. Only exception: households with kids aged 0-2 churn slightly more (0.519 vs 0.495, n=4,012).

### DD-08 (3 Nov 2026) - credit-class pack. Notebook: `notebooks/instinct-deep-dive-08.ipynb`

**asl_flag inverts the naive read.** Accounts WITH a spending limit churn LESS (0.409 vs 0.510), at every usage quintile. A spending limit is a safer-segment marker, not distress. Their credit-tier mix also differs (Y skews T2, N skews T3), so part of the pass-1 Cramer's V was composition.

**The eqpdays cliff is a mid-market phenomenon.** Cliff delta: +0.21/+0.21/+0.22 in credit tiers T1/T2/T3 but only +0.087 in T4 - the highest-churn tier is already churning before the boundary. Credit class and the equipment cliff are additive, not the same signal.

**The totmrc octile-1 anomaly from DD-05 lines up with a cohort pattern rather than a price effect (descriptive, residual confounding possible):** O1 customers use far less (189 vs 514 mou), carry older equipment (549 vs 392 days) and cheaper handsets ($73 vs $102), are longer-tenured, and are 77% T3 credit tier (AA/A codes). It is the silent-churner archetype sitting on legacy cheap plans. Within T4 the octile still churns 0.612 vs 0.527.

**Tier ordering holds at every usage-decline quintile** - credit class and usage decline stack independently.

### DD-09 (3 Nov 2026) - interaction matrix + redundancy + composite. Notebook: `notebooks/instinct-deep-dive-09.ipynb`

**The big signals stack rather than collapse.** Equipment cliff x usage decline: the 300-400 day band is the hottest column at every decline quintile (0.53-0.65), and the biggest-decline quintile is elevated at every equipment band; hottest cell 0.65 (n=4,339), coolest 0.32. Handset price x decline shows the same pattern. Heavy overage adds +0.03-0.06 at every plan-charge quartile while the plan-charge gradient runs separately.

**Redundancy check:** the usage-volume family is one factor (|r| 0.75-0.99 among mou/avg3/avg6/avgmou/complete/attempt); ovrmou x ovrrev 0.956. The distinct numeric signals reduce to roughly seven: volume, overage, decline%, equipment age, price, tenure, $/minute.

**Composite risk index:** stacking 7 binary flags gives a clean 0.308 (0 flags, n=3,248) -> 0.739 (6 flags, n=207) gradient. Descriptive only - flags were chosen on the same data, so this is in-sample separation, not validated prediction.

### DD-10 (3 Nov 2026) - coverage audit + avg6 block + volume partials + plateau zoom. Notebook: `notebooks/instinct-deep-dive-10.ipynb`

**Coverage audit:** 25 never-examined columns, all in the data/voice detail family. The data-side details (blck_dat, drop_dat, unan_dat, peak_dat, mou_pead, opk_*) carry more churn spread (0.13-0.18) than voice-side equivalents - next dive.

**avg6-missing block is two populations.** The bulk (mass at 4-7 months, eqpdays 184d) is genuinely new accounts churning low (0.38-0.40). But 54% of the block is >6 months old, and avg6-missing at 12-48 months tenure churns HIGH (0.63-0.66). "is_new_customer" fits the bulk; for established customers a missing 6-month window reads anomalous and marks elevated churn. The pass-1 hypothesis is only half right.

**Volume partials flip sign.** Within current-usage deciles, historical-usage tercile gradients run opposite directions at the low and high ends: mismatch in either direction (fading OR ramping) marks higher churn - the instability finding (INF-0061) reproduced through a second, independent construction. Extreme cells thin.

**The post-cliff plateau is not flat.** After the 300-day cliff (0.61 at 325d) churn dips to 0.52-0.53 at 400-600d, then re-ascends to 0.60 by 1000d and 0.66 near 1275d (thin n past 1000). Equipment-age risk has a second, slower gradient beyond the cliff.

### DD-11 (3 Nov 2026) - the untouched data-family pack. Notebook: `notebooks/instinct-deep-dive-11.ipynb`

Worked through 19 previously untouched columns in four groups (data events, peak/off-peak structure, care-call details, who-you-call network columns), each as zero-vs-positive split + positive quartiles with per-bucket n.

**Presence beats intensity, everywhere.** The reusable pattern across this family: a ZERO in an everyday activity column marks elevated churn (opk_vce/mou_opkv zero 0.578, mou_rvce zero 0.554, owylis zero 0.553, inonemin zero 0.549, iwylis zero 0.538, ccrndmou zero 0.518), while positive users descend shallowly to 0.44-0.47 across quartiles. Same shape in every group - looks like one shared engagement-breadth factor, not 19 independent signals. Composite/redundancy test is DD-12.

**Care-call volume is not a complaint signal.** Zero care-callers churn MORE (0.518) than the heaviest care-callers (0.444). In this data, calling customer care reads as engagement.

**Data-side event columns are dead ends.** blck/drop/unan_dat are 97-99% zero; their positive tails churn slightly below baseline on small n - the large spreads from the DD-10 coverage audit were thin-tail artifacts. Logged as a negative result.

### DD-12 (3 Nov 2026) - engagement breadth: composite + redundancy. Notebook: `notebooks/instinct-deep-dive-12.ipynb`

**One inactivity factor plus one care axis.** Zero-flag phi correlations run 0.45-0.98 across the 7 usage-presence flags (attempt/complete 0.98 - near-duplicates), while ccrndmou sits apart at 0.28-0.30 against everything. Care-calling is a second, nearly independent presence axis.

**The opk_vce zero effect survives conditioning on total usage - with a twist.** Within mou_Mean deciles, zero off-peak voice adds churn at BOTH ends: D0 0.693 vs 0.538, D6-D8 ~0.53 vs 0.46-0.48, near-zero gap mid-range and at D9. It is not low usage in disguise; at high usage it marks a structurally different calling pattern.

**The composite is nonmonotone - and the all-zero block is its own population.** Churn rises from 0.461 (0 zeros) to 0.536 (2 zeros), stays flat through 6, spikes to 0.698 at 7 zeros (n=285, wide CI), then lands at 0.574 for the all-8-zero block - which is unexpectedly large (n=8,063, 8% of rows). A smooth engagement-breadth gradient would not produce that mass; the block looks like a structurally distinct record type. DD-13 characterizes it.

### DD-13 (3 Nov 2026) - characterizing the all-8-zero block. Notebook: `notebooks/instinct-deep-dive-13.ipynb`

**It is a dormant-account population.** The 8,063 all-zero rows cluster at months 9-15, 17.6% have literally zero minutes of use (vs 0.2% of the rest), median change_mou is exactly 0 (no recorded usage delta, vs -7.75 for the rest), handset price median is HIGHER (129.99 vs 99.99) and totmrc lower (39.99 vs 44.99). Descriptively: people paying for a decent handset and a plan they barely use. Distinct from the avg6-missing block (only 161 rows overlap).

**Dormancy carries the risk, not membership.** Within mou deciles, the block's excess churn concentrates at D0 (0.735 vs 0.547, n=2,210) with a smaller bump at D7-D8; block members with normal usage churn like everyone else. The block flag is a dormancy detector.

**Highest cell yet, but thin.** dormant-block AND avg6-missing = 0.764 churn at n=161 - worth flagging, too thin to stand alone.

### DD-14 (3 Nov 2026) - do the two temporal cliffs stack? Notebook: `notebooks/instinct-deep-dive-14.ipynb`

**[PARTIALLY SUPERSEDED by DD-53: tenure boundary confirmed within equipment strata; equipment step within tenure bands not supported]** ~~They are separate structures, and they stack.~~ The 300-day equipment cliff appears inside every tenure band (largest at 6-12 months: 0.325 to 0.636). The months 10-to-11 jump appears inside every equipment band under 400 days (e.g. 200-300d: 0.305 to 0.662). Neither is a shadow of the other.

**The double-flag cell is the single worst large cell in the dataset.** Months 6-12 x eqpdays 300-400: 0.633 churn on n=12,032 - roughly double the 200-300d cell (0.33) at the same tenure band. Rows carrying both flags sit in the highest-churn ordinary segment identified so far (cross-sectional association).

**The 200-300d equipment band is a low-churn region at every tenure band.** eqpdays 200-300d churns 0.33-0.49 across all months bands; the association at the 300-day boundary is what does the work in the joint surface.

### DD-15 (3 Nov 2026) - does crclscod survive the temporal structure? Notebook: `notebooks/instinct-deep-dive-15.ipynb`

**It survives, attenuated.** Within every tenure band and every cliff zone the ordering holds (B worst, EA/CA/DA best), but the spread compresses: 0.396-0.609 within months 6-12, vs the naive 0.19-0.62 full-dataset range. Part of the original crclscod signal was tenure/zone composition.

**The cliff is not compositional.** Across the 300-day boundary the AA share RISES 8.5pp (37.1% to 45.6%) - the post-cliff side is richer in top-credit customers, and they still churn at 0.639 inside the double-cliff zone. Credit mix cannot explain the cliff.

**EA is the exception class.** EA churns low in every zone (0.357 pre-cliff, 0.548 even inside the double-cliff zone where every other class sits 0.60-0.69). The only class that materially resists the cliff.

### DD-16 (3 Nov 2026) - percent change conditional on the base. Notebook: `notebooks/instinct-deep-dive-16.ipynb`

**Usage declines hurt most from a small base.** A <-50% mou drop churns 0.582 at the low avg6 tercile vs 0.502 at the high tercile; every decline band sits ~5pp hotter at low base. Usage growth mildly lowers churn at every base (0.43-0.50).

**The bill-shock U is a small-account phenomenon.** Revenue instability at low/mid revenue base: both tails bad (-50..-25%: 0.599 low-base, 0.587 mid; >+50%: 0.606 low-base). At high revenue base the curve is nearly flat (0.46-0.52). High-value accounts absorb bill swings; small accounts do not. One thin cell (rev low-base <-50%, n=10) excluded.

### DD-17 (3 Nov 2026) - hardware attribute family. Notebook: `notebooks/instinct-deep-dive-17.ipynb`

**Refurbished handsets sit higher in every pre-300d band.** Refurb churns higher than new in every pre-300d equipment band (0.476 vs 0.372 at 0-100d; 0.521 vs 0.350 at 200-300d) and the two are similar above 300d (~0.57-0.60). Cross-sectional read: the low-churn region under 300d appears only among new-handset rows in this data; whether a given customer moves through these regions over time cannot be told from a cross-section, and refurbished-handset rows may differ from new-handset rows in uninspected ways.

**Device count marks stickiness.** phones 1 to 4+: 0.514 to 0.454; models 1 to 4+: 0.514 to 0.443. Multi-device households stay - same direction as the multi-subscriber findings.

**Negative/odd:** new_cell flat (0.49 everywhere). hnd_webcap WC 0.563 vs WCMB 0.471. dualband T 0.422 vs Y 0.487 (adequate n both).

### DD-18 (3 Nov 2026) - master risk-structure composite. Notebook: `notebooks/instinct-deep-dive-18.ipynb`

**The structures stack, cross-sectionally.** Rows hitting 0 of 8 validated flags churn 0.300 (n=8,989); the curve rises near-monotonically to 0.688 at 6 hits (n=516). 7-8 hits are thin. This is a co-occurrence association in a cross-section, not a progression over time.

**The structures overlap rather than partition.** The most common 3+ hit profiles (n 671-3,594, churn 0.57-0.65) all involve post-300d equipment plus tenure 10-12 months or usage decline - the same customers surface in several structures at once.

## Synthesis: tenure structure (reconciling DD-02, DD-06, DD-14)

Three dives touched the tenure curve with apparently different verdicts. Current reconciliation:

- **DD-02 (marginal curve):** churn vs months is smooth at 6-month resolution; no visible step.
- **DD-06 (bin sensitivity + mass points):** the months 10-to-11 step is FRAGILE marginally - at 6-month smoothing it disappears; there is a large recorded mass at month 11 (8,029 rows) and month 10 (12.3% jointly), which is a data-collection/aging artifact to flag, not behavior.
- **DD-14 (conditional curves):** a month 10-to-11 step appears within every equipment-age band under 400 days (e.g. 0.305 to 0.662 within eqpdays 200-300d).

**Current working read (updated by DD-19):** the marginal tenure curve is smooth (DD-02/DD-06); a localized 10-to-11 step exists conditionally within equipment bands (DD-14); and DD-19 shows the month-11 record population is itself special: 8,029 rows, 76.1% carrying eqpdays 300-400 (vs 17.9% and 70.8% for the neighboring tenure groups), hotter than both neighbors within every equipment band, with near-identical missingness. The conditional step is concentrated in this selected population. So the strongest current statement is: rows recorded at month 11 sit disproportionately at the 300-day equipment boundary and carry high churn; whether that reflects a real contract-anniversary decision point or a record-window selection cannot be separated in this cross-section. Bin sensitivity: step visible at monthly resolution (DD-06/DD-14), invisible at 6-month smoothing (DD-06). Confidence: moderate for the association, low for any mechanism.

The eqpdays 300-day boundary is the stronger of the two structures: robust marginally (DD-01/DD-02: fixed-width, zoom, q=10/20/40, dedup-identical) and visible inside every tenure band (DD-14). Same cross-sectional caveat applies: cohorts at different recorded equipment ages may differ in uninspected ways.

### DD-19 (3 Nov 2026) - the month-11 mass point. Notebook: `notebooks/instinct-deep-dive-19.ipynb`

**Month-11 rows are not a random tenure slice.** They churn 0.651 vs 0.347 (months 9-10) and 0.588 (months 12-13); 76.1% carry eqpdays 300-400 vs 17.9% and 70.8% for neighbors; missingness is near-identical across the groups. The eqpdays histogram shows the month-11 population piled against the 300-400d band.

**The within-band check points to record selection, not an anniversary effect.** Month-11 rows are hotter than BOTH neighbors within every equipment band (300-400d: 0.653 vs 0.549 for months 9-10 and 0.601 for months 12-13). A pure anniversary effect would put month 12-13 at the same level for the same equipment age. It does not. Read: rows recorded at month 11 appear selected at a high-churn window; the DD-14 conditional step is concentrated in this population.

### DD-20 (3 Nov 2026) - asl_flag conditional. Notebook: `notebooks/instinct-deep-dive-20.ipynb`

**The spending-limit association survives conditioning.** asl_flag=Y churns lower within every totmrc quintile (Q1: 0.412 vs 0.559; Q5: 0.377 vs 0.453) and every tenure band (6-12mo: 0.392 vs 0.503). The Y-profile is newer accounts with newer equipment, higher usage and higher spend (months 12.1 vs 19.9, eqpdays 248 vs 415, mou 720 vs 480) - part of the marginal gap is that composition, but ~8-14pp remains within strata. Descriptively consistent with limits set at onboarding for new accounts, not with credit distress; other uninspected composition cannot be excluded.

### DD-21 (3 Nov 2026) - geography. Notebook: `notebooks/instinct-deep-dive-21.ipynb`

**Geography is real but modest.** Areas span 0.459 (MIDWEST) to 0.569 (NORTHWEST/ROCKY MOUNTAIN), 11pp, all on thousands of rows. Rural (prizm R) 0.527 vs urban U 0.485. Smaller than the behavioral and equipment/tenure structures.

**The 300-day boundary step is geographically universal.** Every one of the 8 largest areas steps +19.7 to +24.4pp across the boundary (884-2,210 rows per cell). The association is not a regional network artifact.

### DD-22 (3 Nov 2026) - lifetime totals vs current rates. Notebook: `notebooks/instinct-deep-dive-22.ipynb`

**Decline-vs-baseline is the active ingredient, whatever the baseline window.** Current/lifetime, current/6-month and 3mo/6mo ratios all show the same curve: steep decline from the lowest decile (0.61-0.66 churn) to a flat ~0.45-0.48 plateau, mild uptick at the very top. The window choice changes strength, not shape.

**Lifetime and 6-month baselines are partially distinct.** Corr 0.455; each modulates churn within the other's quintiles. Worst large cell: below both baselines (0.63, n=13,321). Best: at-or-above both (0.45-0.48).

**Lifetime totals are inverted-U (observation).** Low totals churn 0.42-0.47, mid-high 0.52-0.53, top 0.46-0.47 - likely tenure composition; conditional check queued.

### DD-23 (3 Nov 2026) - lifetime totals conditional on tenure. Notebook: `notebooks/instinct-deep-dive-23.ipynb`

**The inverted-U was composition.** Within months 12-24 and 24-48, lifetime-total octile curves are flat to declining (24-48 totrev: 0.567 at Q1 to 0.459 at Q8). At fixed tenure, more accumulated value marks lower churn, not higher. The months 0-6 panel is noisy with thin top octiles (flagged, not logged as signal). Marginal inverted-U shapes on lifetime accumulators should not be read as behavior.

### DD-24 (3 Nov 2026) - overage + roam family. Notebook: `notebooks/instinct-deep-dive-24.ipynb`

**Overage amount is a monotone churn gradient.** Unlike the zero-inflated event columns, overage columns are populated for ~55% of rows and the positive quartiles rise with amount: ovrmou 0.473 to 0.526, ovrrev 0.474 to 0.525, vceovr 0.484 to 0.528, roam 0.474 to 0.517 (7.7-14.3k rows per quartile). Descriptively consistent with bill pressure; the direction matches the bill-instability finding through a second, independent construction. da_Mean near-flat.

### DD-25 (3 Nov 2026) - closing the column census. Notebook: `notebooks/instinct-deep-dive-25.ipynb`

**Every column in both files has now been examined at least once.** The last 12 replicate the DD-11 presence pattern: voice-detail zero buckets churn 0.538-0.580, positive quartiles descend shallowly to 0.45-0.48. recv_sms and callfwdv are dead (99%+ zero). mou_cdat positives churn lower (0.452-0.466 vs 0.501) - active data users stickier, same direction as the engagement findings.

### DD-26 (3 Nov 2026) - moderators inside the double-flag zone. Notebook: `notebooks/instinct-deep-dive-26.ipynb`

**No strong moderator.** Inside the zone (n=12,135, churn 0.631) the largest churner-vs-survivor contrast is Cohen's d = 0.13 (hnd_price: churners carry cheaper handsets, 112.6 vs 119.4). change_mou (-29.1 vs -6.4) and peak voice usage follow. Within-zone octile curves are shallow (hnd_price 0.70 to 0.56; change_mou 0.70 to ~0.58). The zone's excess churn is broadly shared across its rows - it behaves like a segment-level condition with weak individual moderators, not a segment hiding a single explainable subgroup.

### DD-27 (3 Nov 2026) - overage x revenue base; overage as share of bill. Notebook: `notebooks/instinct-deep-dive-27.ipynb`

**Overage share of bill is the cleanest bill-pressure construction yet.** Churn rises monotonically from 0.456 (share 0.6%) to 0.562 (share 68%), ~5,709 rows per decile, crossing baseline near share 0.32. Better scaled than raw overage amount.

**Same base-dependence, third construction.** The overage gradient steepens at low revenue quintiles (revQ1 zero 0.545 to P4 0.594; revQ5 0.434 to 0.465). Worst cells: low-revenue + heavy overage, 0.59. The DD-16 pattern reproduces again.

### DD-28 (3 Nov 2026) - entity integrity. Notebook: `notebooks/instinct-deep-dive-28.ipynb`

**One customer per row, cleanly.** 100,000 unique Customer_IDs in both files; no multi-record customers; max 1 record per customer. No exact duplicate rows when Record + Client columns are considered jointly. 223 groups of rows share every Record feature and the churn label but differ in at least one Client attribute - coincidental collisions of rounded aggregates, not duplicated customers. All prior per-row analyses are customer-level analyses.

### DD-29 (3 Nov 2026) - statistical audit of headline claims. Notebook: `notebooks/instinct-deep-dive-29.ipynb`

**Sampling uncertainty is small for every headline claim - with a selection caveat.** These cells were chosen as extremes across dozens of searched cells, so the intervals below quantify sampling uncertainty only, not the exploratory-selection effect; DD-38 addresses that with split-half replication. Intervals: Double-flag zone 0.631 [0.622, 0.639] vs base 0.4956 [0.4925, 0.4987] - intervals disjoint. eqpdays 300-400 0.592 [0.585, 0.599]. Worst low-revenue + top-overage cell 0.603 [0.581, 0.625], n=1,892. The large deltas are not small-n artifacts.

**Composite gradient is construction-robust.** An 8-flag adverse composite built with different flags than DD-18 still produces a monotone gradient (0.474 at 0 flags, n=8,889, to 0.630 at 6 flags, n=365). The 7-flag tail has n=8 (CI 0.22-0.78) - tail extremes in any such composite are statistically meaningless and should not be quoted.

### DD-30 (3 Nov 2026) - change_* missingness structure. Notebook: `notebooks/instinct-deep-dive-30.ipynb`

**Missing change values are the strongest binary flag yet.** The 891 rows (0.89%) missing change_mou AND change_rev (identical set) churn at 0.761 vs 0.493 for present rows. Missingness is not a tenure artifact: 0% missing at months <= 6, rising to 5.2% at 48-61 months - it marks interrupted usage-history continuity rather than newness.

**change_* values are explosively tailed.** Median -6.25%, but range -3,875% to +31,219% (percent vs a small 3-month base). Any modeling or binning of change_* needs clipping or rank-transform.

### DD-31 (3 Nov 2026) - profiling the 891 missing-change rows. Notebook: `notebooks/instinct-deep-dive-31.ipynb`

**The flag is robust everywhere except the oldest band.** Within the double-flag zone missing rows churn 0.879 vs 0.630 (n=33, small); within eqpdays 300-400 0.839 vs 0.536; outside 0.747 vs 0.467. Within tenure bands: 0.85-0.88 for 9-36 months, vanishing at 36+ (0.49 vs 0.47).

**Profile: older, lower-engagement, not dormant.** Missing rows: median tenure 25 vs 16 months, eqpdays 459 vs 341, mou 198 vs 356, revenue 32 vs 48 - but zero-usage share 0.0. Hypothesis (untestable here, no avg3/avg6 columns): reactivation after a usage-history gap broke the prior-3-month base.

### DD-32 (3 Nov 2026) - call-quality axis. Notebook: `notebooks/instinct-deep-dive-32.ipynb`

**Negative/weak result, logged as such.** Raw presence flags look backwards (any drop 0.487 vs none 0.539) because zero-activity rows cannot record drops - an engagement confound. Proper rates (per attempt) give only a mild top-decile rise for drop_rate (0.488 to 0.545), flat block/unanswered rates, and a mild inverse completion-rate gradient (0.535 to 0.472). Inside the double-flag zone, drop_blk presence does not moderate (0.626 vs 0.649). Call quality is at most a second-order driver; do not build a quality narrative from this data.

### DD-33 (3 Nov 2026) - peak/off-peak and voice/data mix. Notebook: `notebooks/instinct-deep-dive-33.ipynb`

**The signal lives in mass points, not gradients.** Zero-peak-usage rows churn 0.571 vs ~0.48 for any peak usage; zero-voice rows 0.565; rows with any completed data (13.4%) churn 0.460 vs 0.501. voice_share piles up at exactly 1.0, and its apparent within-decile gradient is tie-ordering noise - the honest reading is that absence of an entire usage mode is what associates with churn, echoing the DD-11 presence-flag factor.

### DD-34 (3 Nov 2026) - incoming/outgoing balance and special call types. Notebook: `notebooks/instinct-deep-dive-34.ipynb`

**Balance is flat; absence is the signal.** Received-share deciles sit at 0.48-0.50 across the full range - the secondary-SIM-via-balance hypothesis fails. Rows with no voice activity at all (n=8,070) churn 0.574. Every special-call-type presence flag shows the same engagement-confounded direction. Two column pairs are exact duplicates (owylis_vce_Mean = mouowylisv_Mean, iwylis pair) - redundancy worth recording for any feature selection.

### DD-35 (3 Nov 2026) - CORRECTION and reactivation test. Notebook: `notebooks/instinct-deep-dive-35.ipynb`

**Correction: avg3/avg6 columns exist in Client.csv** (avg3mou/avg3rev/avg3qty, avg6*, totcalls/totmou, adjrev/adjmou/adjqty). DD-31's claim that the dataset lacks them was wrong (I looked only in Record.csv).

**The reactivation hypothesis fails.** Missing-change rows have near-normal avg3 bases (median 296 vs 358 present; only 44/891 have a missing-or-zero base). They sit far below their own 6-month base (current 198 vs avg6 342): real decliners whose change_* value is absent for an unknown pipeline reason. The broader bad-avg3-base set (n=1,761) also churns 0.752. The flag's cause is opaque but its signal is confirmed.

### DD-36 (3 Nov 2026) - demographics block. Notebook: `notebooks/instinct-deep-dive-36.ipynb`

**Income is a dead axis.** Deciles non-monotone in a 0.478-0.515 band; the income x spend grid shows spend columns dominate (0.55 to 0.43) with income rows flat inside each spend quartile.

**Length of residence declines monotonically** (0.526 at lor 1 to 0.449 at lor 15) - residential stability, modest size.

**Second large missing-data flag.** hnd_webcap missing (n=10,189) churns 0.592; web-capable (WCMB) 0.471 vs voice-only-ish WC 0.563. Credit class marginal: EA 0.410 vs AA 0.506 (consistent with DD-15's non-compositional result - this is the marginal association, not the zone explanation). Kids, marital, dwelling, vehicles: all within a few pp.

### DD-37 (3 Nov 2026) - billing-adjustment axis. Notebook: `notebooks/instinct-deep-dive-37.ipynb`

**Zone-conditional pattern.** Revenue-adjustment share deciles: mildly elevated in the middle (0.52), then a sharp drop at the top (0.423 at ~25% of lifetime revenue adjusted). But the low-churn association is absent inside the double-flag zone (0.635 vs zone 0.630) and strong outside it (0.379 vs 0.488). Minutes-adjustment share is noisy/opposite. Composition of the high-adjustment group (high-value accounts with corrected bills?) not inspected - no mechanism claim. rev_Mean vs avgrev correlate 0.75: current-window and lifetime-average revenue are related but distinct.

### avg6-missing block: exact reconciliation of DD-10 / DD-45 / DD-50 (DD-52)

Exact joined-data counts, superset of all three dives' claims. All prior numbers reconcile:

- Block n = 2,839; mean tenure 7.56 months (DD-10's ~7.6 correct), median 7.0.
- Tenure split: months=6 n=1,295 (45.6%), months=7 n=1,298 (45.7%), months>=8 n=246 (8.7%).
- Overall block churn 0.402 (DD-45 correct) = tenure-weighted mixture: 0.384 (mo 6) / 0.377 (mo 7) / 0.634 (mo 8+).
- DD-10's '54% > 6 months' is exact (54.4% are months >= 7) but its implication was wrong: 45.7% of the block is months=7, where 26.1% of ALL month-7 rows are missing avg6 - so most of DD-10's 'established' share is the same window-pattern missingness, not an anomalous tail. The genuinely anomalous established tail is months>=8, only 8.7% of the block.
- DD-10's 'mass at 4-7 months' was a histogram misread: minimum tenure in the data is 6; no rows below 6 exist. Corrected.
- DD-10's high-churn tail is exact: months 12-48 in the block churn 0.658 (n=158); months 8+ churn 0.634 (n=246). DD-50's per-month 0.42-0.86 is the same tail by month.
- Status of the window-rule explanation: the concentration (100% at month 6, 26% at month 7) is consistent with a 6-month-history requirement, but this is a hypothesis supported by the pattern - the course document gives no rule for avg6 window availability, so the mechanism is not proven. The older-tail subset additionally suggests a second, small population.

Per-month (n >= 20):

| months | n | churn |
| --- | --- | --- |
| 6 | 1295 | 0.3838 |
| 7 | 1298 | 0.3767 |
| 8 | 33 | 0.4242 |
| 11 | 25 | 0.8000 |

### Care-contact direction: consistency across definitions (DD-52 check 1)

DD-48's "lower churn in 4/5 adverse segments" replicates but needs refinement on exact numbers:

- By tenure band: care_yes vs care_no churn = 0.324 vs 0.310 (months 5-9, REVERSED, n_yes=7,892), 0.564 vs 0.599 (9-12), 0.494 vs 0.537 (12-24), 0.448 vs 0.520 (24+). Protective direction holds at tenure 9+ months only.
- By missingness segment: change-missing REVERSED (0.779 vs 0.752, small n_yes=298); hnd_price-missing NULL (0.366 vs 0.368); webcap-missing lower (0.551 vs 0.609); avg6-missing lower (0.391 vs 0.419); all-present lower (0.460 vs 0.502, n_yes=40,917).
- Current synthesis: care-contact is associated with lower churn for established-tenure and data-complete customers, but not uniformly; the short-tenure reversal and the change-missing reversal stand. Self-selection vs effect remains unresolvable cross-sectionally (INF-0008 stays open).

### change_rev shape: mild U confirmed (DD-52 check 2)

Decile churn: -48: 0.520, -18: 0.510, -7: 0.488, -2.5: 0.477, -0.7: 0.482, 0 (mass, n=17,364): 0.499, +0.2: 0.480, +1.6: 0.456, +10.5: 0.493, +47: 0.513. Both tails churn above the near-zero middle; consistent with DD-26's description. The exact-zero mass point (17% of non-missing rows) is a construction feature worth noting for modeling.


### DD-53 (3 Nov 2026) - exact-month common-support reconciliation of the 300d equipment step. Notebook: `notebooks/instinct-deep-dive-53.ipynb`

Triggered by independent audit counterevidence (preserved in `docs/audit/`, hashes verified, every number reproduced here exactly).

**Support structure (the crux).** 0 rows have months<=9 AND eqpdays>=300 (min months at eqpdays>=300 is 10). NOTE (DD-63 correction): the bound is EMPIRICAL in the 6-12-month window, not a general mechanical rule - 5.1% of all rows have eqpdays > 31 x months (handset older than the account, e.g. refurb replacements). The composition argument itself only needs the 6-12 window, so the conclusion stands. Share with eqpdays>=300: month 10 = 34.8%, month 11 = 76.1%, month 12 = 75.0%. The coarse `eqpdays >= 300` group is therefore mostly months 11-12, and any unconditional above/below-300 comparison is largely a tenure comparison.

**Exact-month within-strata table (decisive).**

| months | eqpdays<300 n | churn | eqpdays>=300 n | churn | within-month gap |
| --- | --- | --- | --- | --- | --- |
| 8 | 3,728 | 0.310 | 0 | - | no support |
| 9 | 4,066 | 0.288 | 0 | - | no support |
| 10 | 2,811 | 0.332 | 1,502 | 0.535 | +0.203 |
| 11 | 1,920 | 0.645 | 6,109 | 0.653 | +0.008 |
| 12 | 1,509 | 0.577 | 4,524 | 0.633 | +0.056 |
| 13 | 1,463 | 0.527 | 4,187 | 0.564 | +0.037 |

**Corrected conclusion.** The tenure-11 boundary is the primary structure: within eqpdays<300, churn jumps 0.288 (m9) -> 0.332 (m10) -> 0.645 (m11). Within eqpdays>=300 the same boundary holds (0.535 -> 0.653). The unconditional 300d step (+0.23 raw, +0.169 for >=300 vs <300) is 34% tenure composition by direct standardization over common support (months 10-43, within-month weighted gap 0.110), and the residual is concentrated at month 10 (+0.20), not a sharp local 300d discontinuity. At tenure>=24, where equipment age varies freely, 20-day bins show a broad noisy elevation from ~320d onward (+0.07-0.09 vs the 240-300 baseline, n 339-537/bin), not a cliff. Tenure 13-23 is a smooth slope.

**What this supersedes.** All unconditional '300-400d cliff' statements and every stratification of them that does not condition on exact months: INF-0025/0036/0046/0067/0073/0083/0095/0097/0099/0139/0140/0143/0149 (log rows marked corrected). INF-0096 (months jump inside equipment bands) is CONFIRMED by the same table. The double-flag zone (0.631) stands as a number but is reinterpreted: it is mostly the tenure-11 boundary plus the month-10 equipment interaction. Zone definition pinned: months 6-12 inclusive x eqpdays [300,400] INCLUSIVE = 12,135 rows (auditor convention, canonical); exclusive lower bound = 12,032 (earlier dives).

**Residual open equipment questions.** The month-10 within-month gap (+0.20) and the broad late-tenure elevation remain real associations with unclear mechanism (handset replacement selection vs contract timing vs construction). The ~11-month/~300-day coincidence (INF-0040) stays open.

### DD-54 (3 Nov 2026) - 77-numeric-column nonlinear + missingness-aware screen. Notebook: `notebooks/instinct-deep-dive-54.ipynb`

Gap item from the original brief. The 77 NUMERIC columns screened with missing-as-stratum (categoricals are NOT in this screen - DD-59 adds them; the dataset has 100 raw columns) (no median fill): decile churn range on present rows, Spearman monotonicity, non-monotone flag, missing-vs-present churn gap. Full table `figures/dd54_screen.csv`, chart `dd54_screen.png`, summary `dd54-summary.json`.

**Ranks reproduce the auditor's quick screen** (months 0.288, eqpdays 0.237, hnd_price 0.214, mou_Mean 0.146, totmrc 0.132) - cross-implementation agreement. The voice-volume cluster (complete/comp_vce/peak_vce/attempt/plcd_vce/mou_cvce/mou_peav/opk_vce, ranges 0.120-0.128) ranks as ~8 near-identical entries - one redundant factor, consistent with INF-0009's correlation clusters. Non-monotone profiles: months and eqpdays (expected from DD-53 boundaries), totmrc/adjrev/totrev (low-spend steepening, DD-27), mou_opkv_Mean, change_mou (U-shape, DD-52), totcalls.

**Missingness separation ranking.** The four known flags dominate: change_mou/change_rev missing gap +0.268 (0.761 vs 0.493), hnd_price missing -0.130 (0.367), avg6 family -0.096 (0.402 window-rule block). All demographic missingness gaps are small (<=0.028: adults, lor, income, numbcars, truck/rv/forgntvl) - consistent with DD-03's demographic negative result. No high-gap missingness pattern was DETECTED IN THIS SCREEN beyond the four documented (numeric marginals only; interactions and categorical-conditional missingness are not covered by this test).

**Caveats.** 77-numeric-column screen (of 100 raw columns): ranks are descriptive leads, extremes selected across a large family; decile ranges are unadjusted and inherit the DD-53 composition lesson (months/eqpdays rank 1-2 partly because they are each other's composition); categorical columns are not in this screen (covered by DD-41/42); hnd_webcap is categorical in the raw file, so its missing flag does not appear here.

### DD-55 (3 Nov 2026) - collinearity clusters + VIF, with dependency taxonomy. Notebook: `notebooks/instinct-deep-dive-55.ipynb`

Gap item. Spearman |rho|>=0.9 connected components and VIF (Pearson inverse, median-filled).

**VIF is extreme: 44 of 77 numeric columns >= 10, median 38.9 - but the causes are three DIFFERENT regimes, and they are not interchangeable:**

1. **Near-exact linear dependencies (adjustment normalization).** adjmou~totmou 0.9997, adjrev~totrev 0.9985, adjqty~totcalls 0.9998 - the adj* columns are the same totals after credit-rating adjustment. These legitimately drive VIF 10^4-10^5 and make the two versions redundant for description.
2. **Near-constant zero-inflated columns (VIF uninformative).** The *_dat_Mean family (85-99% exact zeros) reaches 10^12-10^14 VIF - this is degeneracy from near-constant columns, NOT evidence of a meaningful linear relationship. Presence flags are the usable form.
3. **Structural/window collinearity (real but not exact).** avgmou vs (avg3mou+avg6mou)/2 is 0.921 (0.07% exactly equal - NOT a computed average); the voice-volume 10-cluster and avg3/avg6/avgmou 7-cluster are strongly correlated families, not copies. The owylis/iwylis pairs are rho 0.85/0.79 with only 13%/30% row-equal - DD-34's 'duplicate pairs' wording was WRONG (corrected); they are high-correlation pairs, not duplicates.

**Consequence (narrowed).** Univariate screening ranks (DD-54) cannot be read per-column inside a correlated family; any per-column importance claim must name its family. A cluster-representative choice (e.g. by DD-54 range) is ONE candidate heuristic for a future model, not a universal rule - domain meaning or target-aware selection can dominate it. No modeling rule is imposed here.
### DD-57 (3 Nov 2026) - pass-2 candidate snapshot (feature-context, NOT training-ready). Notebook: `notebooks/instinct-deep-dive-57.ipynb`

`data/processed_churn_v2.csv.gz` (100,000 x 128): all 100 raw columns preserved untouched + 28 additive derived columns (missing flags, boundary indicators, presence flags, ovrrev_share, care_any, subs_departed, relabeled avg6-block hypothesis flag). No imputation, no scaling, no encoding, no drops - those are fold-refit modeling steps. This is a feature-CONTEXT candidate for continued EDA, not a normalized training matrix; outlier/scaling experiments live in their own dives (DD-59+), and every original decision in docs/preprocessing-decisions.md stays revisable.

### DD-59 (3 Nov 2026) - categorical screen (completes all-100-column unified coverage). Notebook: `notebooks/instinct-deep-dive-59.ipynb`

All 23 object-dtype columns: level counts, churn per level, range across levels with n>=500, missing-as-level. Full table `figures/dd59_screen_cat.csv`.

**Ranking:** crclscod dominates (level range 0.309, 54 levels - but DD-42/DD-58 caveats apply: nominal semantics unresolved, rare-level noise); ethnic 0.184 (18 levels, small-level noise expected); hnd_webcap 0.121 (this IS the known missing flag, 10,189 rows 0.592); dualband 0.115 (5 levels, NOT previously dived); area 0.110 (20 levels); asl_flag 0.100 (account spending limit flag, 2 levels); the rest <= 0.06.

**Unified-screen summary (DD-54 + DD-59, all 100 raw columns).** Numeric side: months 0.288 / eqpdays 0.237 / hnd_price 0.214 lead, voice-volume cluster one factor. Categorical side: crclscod 0.309 / ethnic 0.184 / webcap 0.121 lead. Same caveats on both: descriptive marginals, selection across ~100 columns, unadjusted - composition can manufacture a range (DD-53 lesson). dualband and ethnic are the only top-15 entries not yet covered by a dedicated dive.

### DD-60 (3 Nov 2026) - per-column outlier sensitivity. Notebook: `notebooks/instinct-deep-dive-60.ipynb`

Gap item. Per numeric column: IQR-fence exceedance share + trim-sensitivity of the DD-54 decile range (1%-trimmed range / full range; <0.7 = outlier-driven).

**The screen headlines show LOW trim-sensitivity.** months, eqpdays, hnd_price, mou_Mean, totmrc_Mean all keep >= 0.7 of their decile churn-range after trimming the outer 2% of values (a sensitivity statement, not a proof about outlier causation in either direction). Only two columns are highly trim-sensitive: actvsubs (ratio 0.006 - a small-integer discreteness artifact: trimming deletes the distinct values, not outliers) and avg6qty (0.696, borderline). Heaviest genuine tails: change_rev (26% outside IQR fences - percent-change outliers are real and extreme), roam_Mean 19%, plcd_dat_Mean 15%, callwait 14%, cc_mou 14%, datovr 14%, change_mou 14%. Consequence for the decision table: change_*/roam/callwait need a winsorized VIEW for any fine-grained use, but their DD-54 ranges stand as-is; no screen conclusion flips on outlier grounds.

### DD-61 (3 Nov 2026) - joint descriptive standardization over common (months x eqpdays) support. Notebook: `notebooks/instinct-deep-dive-61.ipynb`

Gap item (direct standardization, no model). Grid: exact months 6-23 + 24+ pooled x eqpdays bands [<300, 300-400, 400+]; common-support cells need both levels n>=50. Raw gap vs within-cell weighted gap (`dd61_standardization.png`, `dd61-summary.json`).

**What survives standardization:** the overage dose gradient STRENGTHENS (zero-vs-high 0.029 raw -> 0.053 standardized; low-vs-high 0.039 -> 0.049) - tenure/equipment composition was SUPPRESSING it; the coarse zero-vs-any threshold appearance was composition (zero-vs-low: -0.010 -> +0.004). subs_departed survives (0.075 -> 0.082).

**What shrinks:** care_any loses 56% of its raw association (-0.050 -> -0.022 over 46 common cells) - consistent with DD-52's reversal finding; low-revenue quintile loses 55% (0.042 -> 0.019).

**Thin-support flags (honest coverage):** change_missing only has 2 common cells (891 rows cluster in the grid); its raw +0.268 -> +0.149 over those cells, but the 'composition 44.5%' describes a small matched subset - the block mostly sits off the common support, so no full-sample standardized claim is made. Same caveat, milder, for hnd_price_missing (2 cells, -0.130 -> -0.110).

**Caveats.** Conditioning is on the tenure/equipment grid only; other confounding remains; restricted common support changes the described population. These are descriptive standardizations, not causal adjustments.

### DD-62 (3 Nov 2026) - ethnic + dualband dedicated checks (the two uncovered screen leads). Notebook: `notebooks/instinct-deep-dive-62.ipynb`

**dualband (5 levels):** Y 0.487 (n=72,265) vs N 0.537 (n=23,196), raw -0.050 -> standardized -0.037 over 39 common cells - a modest gap that mostly survives tenure/equipment standardization. T (n=4,316) 0.422, U (n=222) 0.347 (thin). Dualband-capable handset owners churn less; semantics unverified (dual-band radio support is the likely reading - plausible but not doc-confirmed).

**ethnic (18 levels):** the DD-59 range of 0.184 was small-level noise: largest levels N 0.489 (n=33,389), H 0.508 (n=13,623), S 0.491 (n=12,747), U 0.500 (n=10,945); the extreme is Z 0.397 at n=4,425. The top-2 contrast (N vs H) is raw -0.020 -> standardized -0.029 over 37 cells - a ~2-3pp gap, not a story. The Z-level dip is the only notable cell and would need its own support check before any claim.

### DD-63 (3 Nov 2026) - ethnic-Z cell + string hygiene + unit sanity. Notebook: `notebooks/instinct-deep-dive-63.ipynb`

**ethnic Z survives standardization.** n=4,425, churn 0.397 vs rest 0.500; within-grid standardized gap -0.080 over 35 cells (min Z cell n=46). An observed protective-direction conditional association; the code's semantics are unresolved (do not narrate ethnicity; note it as a marker only).

**String hygiene: clean.** No whitespace or case-collision issues in any object column; the only sentinel level is hnd_webcap 'UNKW' (235 rows), kept as explicit level. Checklist item closed.

**Unit sanity: mostly sane, two findings.** rev_Mean 58.7 > totmrc_Mean 46.2 (consistent with overage/extras on top of recurring charge); mou_Mean mean 514 min, p99 2,422 (sane); months range is 6-61 (not 6-60 - decision table corrected); change_mou spans -3,875% to +31,219% (division-by-small-base outliers - supports the winsorized-view decision); hnd_price $9.99-$499.99 (sane dollars). Finding: 5.1% of rows have eqpdays > 31 x months - handsets older than their account exist, so 'equipment age bounded by tenure' is window-local only (DD-53 wording corrected in both places).

### DD-64 (3 Nov 2026) - candidate normalization/encoding/missingness experiments. Notebook: `notebooks/instinct-deep-dive-64.ipynb`

Measures the DD-56 decision-table trade-offs instead of just recommending them. Raw CSVs untouched; all experiments in-memory on processed_churn_v2.

**Missingness (44 NA-carrying columns).** Complete-case analysis loses 73.3% of rows and biases churn -2.7pp - decisively rejected. Median+indicator (numerics) / explicit '<MISS>' level (categoricals) imputes only 1.16% of all cells; max column mean shift 4.16 (avg6mou, consistent with the avg6-window-missingness structure); correlation-matrix Frobenius shift 0.116 over the top-20-variance numerics - small. This supports the DD-56 keep-missingness-informative decision with measured cost.

**Encoding.** 21 categorical columns, 171 total one-hot dimensions - modest; no dimensionality problem at this scale. Between-level churn variance and frequency-encoding rank fidelity measured per column (dd64-summary.json) for whoever encodes later.

**Normalization.** Median top-1% share of |z| mass: 8.85% raw vs 6.10% winsorized(p1/p99) across 100 numerics; worst columns in dd64_normalization.csv. Z-score is usable but outlier-dominated columns (change_*, avg6*) stay heavy-tailed after scaling - winsorized-z halves the dominance; both variants preserved as candidates, per the no-commit rule.

### DD-65 (3 Nov 2026) - temporal/leakage audit, descriptive part. Notebook: `notebooks/instinct-deep-dive-65.ipynb`

**Checked now (data-understanding).** (1) docx window definitions (DD-50 verbatim): churn = 31-60d after observation; avg3/avg6 = previous 3/6 months; change_* = percent vs prior-3-month average - by construction every feature window ends at or before observation. (2) Recompute consistency: change_rev vs 100*(rev_Mean-avg3rev)/avg3rev: spearman 0.939, median abs diff 1.8pp - strong consistency with the documented definition; change_mou vs 100*(mou_Mean-avg3mou)/avg3mou: spearman 0.863, pearson 0.11 (extreme percent outliers dominate pearson), median abs diff 68pp - rank-consistent, not exact (window alignment/rounding unknown). (3) months>=6 floor gives every row 6 months of history; avg6-missingness is 8.3% at months 6-12 vs 0.2-0.4% above 12 - consistent with the partial-window rule (supports DD-50/52 window hypothesis). (4) Post-outcome column-name screen: no feature named like an outcome (only the target 'churn' itself).

**Not checkable from a snapshot.** The dataset has no row-level dates, so a definitive per-row temporal audit (did any feature actually postdate the observation?) cannot be run; definitional + recompute consistency is the ceiling for this data.

**Remains modeling-stage.** Split-fitting leakage, target-encoding leakage, feature-selection leakage - all require the modeling stage.

### DD-66 (3 Nov 2026) - data-authenticity forensics. Notebook: `notebooks/instinct-deep-dive-66.ipynb`

0 duplicate Customer_IDs, 0 duplicate full rows. hnd_price is 100% X.99 (all prices end .99; three points dominate: $149.99 22.2%, $29.99 21.9%, $129.99 13.5% - real handset price points, not continuous values). mou_Mean carries quarter-minute granularity (0.25-second-level values common; 26.5% integer). rev_Mean spikes at plan rates ($29.99 2.1%, $34.99 1.5%) - plan-rate discreteness survives into mean revenue. First-digit distribution of rev_Mean does NOT follow Benford (MAD 0.054, excess 3s/5s) - expected under plan pricing; descriptive only, not a fraud signal. Customer_IDs span 1,000,001-1,100,000 with 8.3% of intermediate IDs absent - consistent with noncontiguous assignment (subsampling or filtered extract are both consistent; origin not proven). hnd_price .99 pattern and price points describe the observed nonmissing support only (74.6% of rows).

### DD-67 (3 Nov 2026) - nonlinear dependence screen. Notebook: `notebooks/instinct-deep-dive-67.ipynb`

Decile-binned mutual information vs |spearman| on the 25 highest-variance numerics: ZERO non-monotone candidates among the 25 tested columns BY THIS DIAGNOSTIC (decile-binned MI vs |spearman|). eqpdays carries the most information (0.0221 bits = 2.2% of H(churn)), consistent with its top monotone rank. Scope limit: this does not close nonlinearity - decile binning can miss within-decile shape, only 25 columns were tested, and known non-monotone structure (tenure curve, equipment bands) was found by other means. Statement is 'none detected by this diagnostic', not 'none exists'.

### DD-68 (3 Nov 2026) - empirical feature-family structure. Notebook: `notebooks/instinct-deep-dive-68.ipynb`

Rank-correlation clustering (|rho|>=0.9, connected components) over 100 numerics finds 12 multi-column clusters: a single 10-member voice-usage block (attempt/complete/comp/mou_cvce/opkv/peav/plcd/unan/peak_vce), adjmou/adjqty/totcalls/totmou, call-center (cc_mou/ccrndmou/custcare), data-usage blocks, avg3/avg6 pairs, owylis/iwylis pairs. At |rho|>=0.7 these merge into just 4 macro-clusters, one giant usage block. Empirical structure matches DD-56's assigned families at 0.9 granularity; the 17 assigned families are finer than the data's own 0.7 structure but consistent at 0.9.

### DD-69 (3 Nov 2026) - subscriber decomposition + handset economics + area. Notebook: `notebooks/instinct-deep-dive-69.ipynb`

**Multi-line accounts churn MORE, monotone-ish:** uniqsubs=1 0.477 (n=61,966), 2 lines 0.522, 4 0.549, 6 0.604 - opposite of the usual family-stickiness story; consistent with subs_departed (more lines = more departure exposure). **Per-subscriber revenue:** bottom quintile (<$23.26/sub) churns 0.524 vs mid 0.472 - low per-line spend elevates churn. **Handset price x age (support-gated grid):** observed within-band differences only: within every age band, higher price bands churn lower (<200d: $0-30 0.528 -> $130-200 0.364), and the 300-400d elevation (0.57-0.65) appears in every price band. These are observed conditional differences, NOT proof of independent effects (confounding within bands is possible) and NOT a rehabilitation of the superseded sharp-300-cliff account (DD-53 stands: the elevation is broad and composition-laden). **Area (19 areas):** observed conditional churn range 0.459 (Midwest) to 0.569 (NW/Rocky Mountain), all n>=3,300 - an 11pp geographic spread; month-standardization shifts are ~0, so tenure composition does not explain it.

### DD-70 (3 Nov 2026) - window internal-consistency. Notebook: `notebooks/instinct-deep-dive-70.ipynb`

Window columns are internally coherent where checkable: avg3/avg6/avgmou intercorrelate 0.89-0.96; avgmou x months vs totmou lifetime reconciliation: spearman 0.991, median ratio 1.08, 91.1% within 0.8-1.25x. **Trend definitions measure different comparisons, and their signs agree only 45.9% of the time.** Per the docx, change_mou is percent vs the prior-3-month average, while sign(avg3-avg6) compares two multi-month window averages; across different windows, sign disagreement is EXPECTED, not a data contradiction. Practical consequence: any 'trend' claim must name its window definition; the two measures are not interchangeable.

### DD-71 (3 Nov 2026) - asl_flag x overage mechanism + prizm_social_one. Notebook: `notebooks/instinct-deep-dive-71.ipynb`

**A spending limit does not limit overage.** asl_flag=Y accounts have HIGHER overage incidence (67.8% vs 55.3%) and equal/higher overage amounts ($73.3 vs $71.4 positive-mean; overage/revenue ratio 0.27 vs 0.26). The flag does not behave like a binding cap in the observed data. This weakens one naive causal story (that limits prevent bill shock mechanically), but cannot eliminate it: a counterfactual (what these accounts' overage would have been without the limit) is not observable. DD-20's safer-segment-marker reading remains the primary account; the mechanism stays open. **prizm_social_one:** 6 levels (S 32.1%, U 23.6%, C 17.0%, T 15.0%, R 4.9%, missing 7.4%); observed conditional churn range modest: R 0.527 high, U 0.485 low; missing 0.516.

### DD-72 (3 Nov 2026) - household/demographic coherence. Notebook: `notebooks/instinct-deep-dive-72.ipynb`

Demographics stay dead as a churn axis even in joints: any-kid 0.499 vs none 0.495; kid bands 0.495-0.501; income bands 0.482-0.494; marital within 0.475-0.513 (U highest); kid x income joint flat. Coherence check PASSES: owners out-earn renters (income 6.0 vs 4.3), consistent household story - the columns are internally sensible, they just do not separate churn. Extends DD-03's marginal negative to joints.

### DD-73 (3 Nov 2026) - crclscod structure (semantics unresolved). Notebook: `notebooks/instinct-deep-dive-73.ipynb`

Top-8 levels hold 92.2% of rows (AA 36.5%, A 17.0%, BA 12.7%, CA 8.3%, EA 6.4%); 3 singletons, 18 levels under 50 rows - the screen's 0.309 level-range was rare-level noise. Big-level (n>=1,000) observed conditional churn spans 0.410 (EA, n=6,419) to 0.524 (B, n=4,110): a real 11.4pp spread among supported levels. creditcd-Y share varies 0.29-0.83 across supported levels; level mean income vs level churn spearman +0.75 (19 levels, n>=200) - the code is affluence-differentiated and higher-income levels churn more, ecological level, semantics still unresolved. No narrative beyond structure.

### DD-74 (3 Nov 2026) - 3-way standardization. Notebook: `notebooks/instinct-deep-dive-74.ipynb`

The overage zero-vs-high gap survives revenue composition too: 3-way (months x eqpdays x revenue tercile, 72 common cells) standardized gap 0.056 vs 2-way 0.053. Per-tercile: rev_mid 0.076, rev_hi 0.052, rev_lo thin (5 cells, 0.018). zero-vs-low ~0 under the 3-way contrast while zero/low-vs-high is ~0.05: this selected 3-level contrast shows the gap concentrates at the high-overage level, but it does NOT disprove a continuous dose within the positive range - contrast placement is not curve shape (DD-24/27's positive-range gradient stands as the curve evidence).

### DD-75 (3 Nov 2026) - month-10/11 anomaly probe. Notebook: `notebooks/instinct-deep-dive-75.ipynb`

The m11 peak persists within eqpdays<300 (m10 0.332 -> m11 0.646) - equipment composition alone does not explain it. The full curve: decline m6 0.384 to m9 0.288, jump m10 0.403, peak m11 0.651, decay to ~0.50 by m14+. No other profiled column (equipment share, refurb, asl, change-missing, spend, usage, income) moves discontinuously at m10/m11. Shape is consistent with a ~12-month contract cycle (interpretation, not labeled). CAVEAT (INF-0192): the extract is balanced (~50% churn) while population churn prevalence is unknown - sampling was outcome-dependent or calibrated to ~50%, so month-level churn rates in this dataset do NOT estimate population month-level rates. m11's row mass (8.0%, ~2x m10) shows stratum selection was not uniform across months, but stratum-specific selection probabilities are UNKNOWN: we cannot sign the distortion per month, and there is no guarantee the m11 peak location transports to the population. All month-level magnitudes carry this caveat.

### DD-76 (3 Nov 2026) - accounting identities + zero-usage rows. Notebook: `notebooks/instinct-deep-dive-76.ipynb`

rev_Mean best reconciles as totmrc + ovrrev + roam (median ratio 0.978) - ovrrev already contains vceovr+datovr (adding them double-counts: 0.835). Identity imperfect (53% within 10%): unobserved components (taxes/fees) exist. Mean call duration 2.63 min median (sane). **Zero-usage rows (n=1,615) churn 0.798 vs 0.490** - median tenure 18 months, median revenue $17: dormancy is the strongest single-column observed conditional churn gap recorded (cross-sectional; dormancy likely intervenes on churn timing rather than preceding it cleanly).

### DD-77 (3 Nov 2026) - care-contact selection probe (INF-0008). Notebook: `notebooks/instinct-deep-dive-77.ipynb`

Care gap under (months x usage-quintile) common support (94 cells): standardized -0.020 vs raw -0.050 (59% composition, consistent with DD-61's 56%). Direction is not uniform: care-lower in 69% of cells, but cells range -0.157 to +0.108. Among engaged rows (mou >= median), care-intensity bands show a monotone observed gradient: 0 calls 0.495 -> 3+ calls 0.438. Selection cannot be eliminated cross-sectionally - these bound the engagement-composition share only; INF-0008 stays open.

### DD-78 (3 Nov 2026) - association stability across exact months. Notebook: `notebooks/instinct-deep-dive-78.ipynb`

**The overage-any gap is not uniform across the contract cycle (support-gated per-month contrasts, n>=200/arm):** +0.07..+0.09 at months 6-9, ~0 at months 10-12, drifting negative from month 26, reaching -0.07..-0.085 at months 32-36. **The eqpdays>=300 gap by month:** ~0 at m11, 0.03-0.10 at m12-21, rising to 0.15-0.24 at m24-36. Per-month observed contrasts, not curve-shape claims; both associations are tenure-regime-dependent, not constant columns-wide effects. Sampling caveat (INF-0192) applies to levels; within-month contrasts are less exposed to it (same-month arms share the month stratum).

### DD-79 (3 Nov 2026) - dormancy deep-dive. Notebook: `notebooks/instinct-deep-dive-79.ipynb`

Zero-usage churn is ~0.80 at EVERY tenure band (6-12: 0.799; 37+: 0.821) - the dormancy gap is not a tenure artifact. Zero-usage share is 0.5-2.4% across months (rises slowly with tenure). Overlap with other adverse flags is small (change-missing 6.3%, webcap-missing 20.8%, zone 15.4%, avg6-missing 4.5% of dormant rows) - dormancy is largely a distinct adverse condition; dormant + another flag churns 0.82-0.89 vs 0.79 dormant-only. Observed conditional; dormancy/churn timing cannot be separated cross-sectionally.

### DD-80 (3 Nov 2026) - remaining headline factors by exact month. Notebook: `notebooks/instinct-deep-dive-80.ipynb`

Per-month support-gated contrasts (n>=150/arm), mean gap per tenure third: care_any drifts more protective with tenure (-0.014 m6-15 -> -0.083 m27-36); subs_departed positive in every covered month but declining (0.116 -> 0.038); webcap-missing positive in every covered month (0.077-0.131, no sign change); lowrev_q20 flips sign 6 times (noise-level, treat as unstable). Combined with DD-78: no headline binary factor has a constant column-wide gap; all are tenure-regime-dependent.

### DD-81 (3 Nov 2026) - inside the month-11 peak. Notebook: `notebooks/instinct-deep-dive-81.ipynb`

m11 churners vs non-churners separate on the SAME axes as elsewhere, at higher level: change_mou median -15.3 vs -4.3 (declining momentum), mou_Mean median 374 vs 433, zero-usage share 2.2% vs 0.6%; equipment medians identical (320 vs 318). At calm m8 the directions match (change_mou -12.3 vs -4.5) though early-tenure churners use MORE (median 507 vs 450). Observed cell contrasts: on the axes examined, churners at m11 separate in the same directions at higher level; whether the peak is a different phenomenon in kind is NOT established by matching a few axes.

### DD-83 (3 Nov 2026) - dormancy taxonomy + hnd_price_missing profile. Notebook: `notebooks/instinct-deep-dive-83.ipynb`

Dormancy taxonomy: only 23 zero-usage rows have zero lifetime usage; dormant rows with the LOWEST lifetime-usage quartile churn 0.728 vs 0.81-0.83 for higher-history dormant rows; dormant-with-care-contact (n=55) churn 0.60 (tiny n, selection); no dormant row has overage (mechanical). hnd_price_missing block (n=847, churn 0.367): median eqpdays 52 days with median tenure 18 months - fresh handsets on established accounts (99.9% webcap present, 4.6% refurb, 0.8% change-missing overlap). The protective reading is consistent with recently-replaced equipment; why price is unrecorded for swaps is unknown (insurance/bundle hypothesis, unlabeled).

### DD-82 (3 Nov 2026) - overage positive-range dose by exact month. Notebook: `notebooks/instinct-deep-dive-82.ipynb`

Among overage-positive rows, the q1-vs-q4 dose range per exact month (n>=100/cell-month): strongest at months 6-10 (0.10-0.12), ZERO at m11 (-0.007), weaker and noisier at 27+ (third-mean 0.078 early vs 0.027 late); only 6 of 31 covered months have monotone quartiles. Per-month observed contrasts: the positive-range dose is also tenure-regime-dependent, and at the m11 peak overage does not separate at all.

### DD-84 (3 Nov 2026) - device-capability ladder. Notebook: `notebooks/instinct-deep-dive-84.ipynb`

Joint ladder (webcap x dualband, n>=200): WCMB-T 0.422 and WCMB-N/Y ~0.47 vs WC ~0.56-0.57 and webcap-missing 0.56-0.62; UNKW-U 0.347 (n=222, thin). Ladder x age cells: the 300-400d elevation (0.577-0.680) appears in EVERY capability cell and EXCEEDS the ge400 band (0.517-0.621) in every cell - the age pattern is non-monotone (300-400 above both neighbors) within every capability tier, consistent with DD-53's broad-elevation account, not a single sharp boundary.

### DD-85 (3 Nov 2026) - the month-6 entry cohort. Notebook: `notebooks/instinct-deep-dive-85.ipynb`

m6 rows (n=1,295): eqpdays max 196 days - no entry-cohort equipment is older than ~6.3 months (window-local bound confirmed at the floor). m6 churners vs non: higher usage (mou 625 vs 485), higher revenue (57.3 vs 50.4), overage median 19.5 vs 6.4, more negative change_mou (-14.5 vs -3.6), more care calls (1.0 vs 0.67). Churn-labeled rows at the minimum recorded tenure are high-usage, high-overage, declining-momentum accounts. avg6 100% missing at m6 (window rule); new_cell flat at m6 too.

## Canonical synthesis (3 Nov 2026, post-steering reconciliation)

### Overage: one current account (supersedes the apparent DD-01 vs DD-24 conflict)

The coarse-bin view (DD-01/INF-0029) looked like a pure threshold (zero 0.465, any overage ~0.50-0.52 flat); the fine-bin recheck (DD-05/INF-0060) found flatness only below 50 minutes; the positive-quartile view (DD-24/INF-0117) is monotone 0.473 to 0.526; the share-of-bill construction (DD-27/INF-0122) is cleanly monotone 0.456 to 0.562; and the gradient steepens at low revenue bases (DD-27/INF-0123, worst cells 0.59). Current account: overage associates with churn as a dose gradient that is weak at coarse binning and strongest when scaled as share of the bill and at low revenue bases. The earlier 'threshold not dose' wording is retained in place but read as a granularity artifact, not the current claim.

### Missingness: one current account

Demographic-field missingness does not separate churn (DD-03/INF-0047: 0.489/0.517/0.479 across 0/1/2 missing demographics). Operational-field missingness is strongly separating: change_mou/change_rev absent (n=891) churns 0.761 (DD-30/31), hnd_webcap absent (n=10,189) churns 0.592 (DD-36). The DD-03 negative result is about demographic fields only; it does not generalize to operational fields.

### Equipment age and tenure: one current account (DD-53, post independent audit)

The unconditional 300-day equipment step (+0.23 raw; [270,300) 0.371 -> [300,330) 0.597) is LARGELY TENURE COMPOSITION, not a sharp local equipment cliff: in the critical 6-12-month window equipment age is bounded by tenure (0 rows months<=9 & eqpdays>=300; but 5.1% of all rows have eqpdays > 31 x months, so the bound is window-local, not universal - DD-63), and the eqpdays>=300 share jumps 34.8% -> 76.1% between months 10 and 11, exactly on the tenure boundary. The tenure-11 boundary is the primary structure (within eqpdays<300: m9 0.288 -> m10 0.332 -> m11 0.645). What survives as equipment-age association: a within-month gap at month 10 (+0.20, n=1,502 vs 2,811), small gaps at months 12-13 (+0.04-0.06), and a broad noisy elevation from ~320 days at tenure>=24 (+0.07-0.09, n 339-537/bin). Direct standardization over common support (months 10-43): raw gap 0.169, within-month weighted 0.110 (34% composition, residual concentrated at month 10). Every earlier stratified 'cliff' claim that did not condition on exact months (usage, price, refurb, credit, PRIZM, new_cell, handset-count, tenure-band) is superseded - see the claim register and the corrected log rows. The double-flag zone churns 0.631 (n=12,135; months 6-12 inclusive x eqpdays [300,400] inclusive) but is now read as mostly the tenure-11 boundary plus the month-10 interaction. Mechanism for the ~11-month/~300-day coincidence (contract vs construction) remains open (INF-0040); the month-10 interaction mechanism is also unexplained.

### Uncertainty accounting

Wilson CIs (DD-29) quantify sampling uncertainty only. The headline cells were selected as extremes across dozens of searched cells, so their CIs overstate confidence (exploratory selection / multiplicity). DD-38 adds split-half and wide-z SENSITIVITY checks - explicitly not independent validation, with no defensible search-family size.

### DD-38 (3 Nov 2026) - repeated-search robustness. Notebook: `notebooks/instinct-deep-dive-38.ipynb`

**Sensitivity checks, not validation (corrected wording).** (a) Split-halves drawn AFTER signal discovery on the full data cannot be independent; the halves agree within 1.6pp on all 8 headline cells - that measures sampling stability, nothing more. (b) At z=3.67 (~500-cell family) the headline intervals stay disjoint from base, but the family size is an undefensible guess at search adaptivity, so no corrected-significance claim is made. No temporal holdout exists (no date column); out-of-time generalization remains untested.

### DD-39 (3 Nov 2026) - new_cell and multi-handset accounts. Notebook: `notebooks/instinct-deep-dive-39.ipynb`

**new_cell is a dead marker** (Y 0.490 vs N 0.497; same eqpdays medians; cliff present in both).

**Multi-handset accounts change the shape of the equipment association.** Churn falls monotonically with handset count (1 phone 0.514, 4+ phones 0.42-0.44; models identical pattern), and the 300-350d cliff is dampened for phones >= 3 (peak 0.530 vs 0.618 for fewer). Descriptively: the equipment-window association concentrates in single/few-line accounts; multi-line households behave differently across the whole eqpdays range.

### DD-40 (3 Nov 2026) - subscription structure. Notebook: `notebooks/instinct-deep-dive-40.ipynb`

**Within-account attrition is a clean flag.** Accounts where actvsubs < uniqsubs (14.0% of rows) churn 0.560 vs 0.485 for fully-active accounts, flat across the sub-1 range - presence-style, not dose. Descriptively consistent with subscriber departures preceding account-level churn; cross-sectional, so direction is an interpretation.

**Devices and subscriber-count diverge.** Churn rises with uniqsubs (1 sub 0.477 to 8+ 0.707) but falls with phones (0.514 to 0.42). The phones>=3 lower-churn pattern holds within every actvsubs band. per_line_mou adds nothing beyond volume (0.467-0.51, top-decile dip). actvsubs=0 is only 81 rows.

### DD-41 (3 Nov 2026) - PRIZM segments. Notebook: `notebooks/instinct-deep-dive-41.ipynb`

**Segment marginals are weak (U 0.485, R 0.527, missing 0.516) but cliff amplitude is uniform: +0.18 to +0.22 from the 0-300 band to 300-400 in every segment. The equipment association does not belong to any social-segment composition; rural rows sit slightly hotter at every band.

### DD-42 (3 Nov 2026) - crclscod anatomy. Notebook: `notebooks/instinct-deep-dive-42.ipynb`

**The first character is the ordinal axis** (A 0.511, B 0.522, C 0.469, D 0.437, E 0.399, all n >= 4k). Within every spend quartile the level ordering survives with roughly parallel curves - credit class and spend look additive, not redundant. The INF-0044 tail extremes (D5 0.19, A2 0.62) hold direction but the rarest levels (ZF, S, V, TP) are n <= 6 and unquotable. Second character matters only through 'A' vs digits on modest n.

### DD-44 (3 Nov 2026) - area re-check with new flags. Notebook: `notebooks/instinct-deep-dive-44.ipynb`

**Every new flag generalizes geographically.** Zone churn exceeds area base by +11-19pp in all 8 largest areas (LA 0.687 hottest). webcap-missing +5-10pp everywhere; inactive-subscriber +5-8pp everywhere. The change-missing flag is extreme (0.51-0.96) but per-area n is 37-188, and Southwest is the one area where it does not lift (0.514 vs base 0.510) - heterogeneity worth one line, not a refutation.

### DD-45 (3 Nov 2026) - the two missing blocks + da_Mean. Notebook: `notebooks/instinct-deep-dive-45.ipynb`

**Missing-data patterns are not one phenomenon - and the avg6 block is a MIXTURE (corrected wording).** On aggregate avg6-missing (2,839 rows) churns 0.402, but INF-0081 (DD-10) already established the block is two populations: a new-ish bulk (mass at 4-7 months) churning 0.38-0.40 AND an established subset (54% of the block is >6 months; at 12-48 months tenure avg6-missing churns 0.63-0.66). The aggregate direction must not be read as substantiating is_new_customer; the schema mechanism (why avg6 windows are absent for established accounts) stays unresolved. change-missing-only (813 rows) churns 0.755; the 78-row intersection 0.821. The two missing patterns are nearly disjoint rows with opposite aggregate signs.

**da_Mean is dead:** 48.8% zero, mild presence gap (0.484 vs 0.507), flat positive octiles.

### DD-46 (3 Nov 2026) - handset economics. Notebook: `notebooks/instinct-deep-dive-46.ipynb`

**Price is a level shifter, not a cliff moderator.** Cheap handsets ($30 median) churn more at every band (0.506/0.634/0.564 across 0-300/300-400/400+); expensive ($150) sit lower everywhere (0.346/0.569/0.538). The window jump is absolutely larger for expensive (+0.22) than cheap (+0.13) but from a much lower base.

**Missing-flag directions now span both signs:** hnd_price missing (847 rows) churns 0.367 - protective-direction, like avg6-missing, opposite to change-missing and webcap-missing. Refurb handsets are cheaper (median $60 vs $130) - the DD-17 refurb pattern is partly price composition.

### DD-47 (3 Nov 2026) - missingness score. Notebook: `notebooks/instinct-deep-dive-47.ipynb`

**Four nearly-disjoint missingness patterns, non-additive.** Max pairwise co-occurrence 0.16%. Protective-direction flags (avg6, hnd_price) lower churn only when no adverse flag is present (0.486 to 0.379); alongside an adverse flag the lift stands (0.603 to 0.708, thin n). Adverse count: 0.486 to 0.603 to 0.632. Rows with both signs (n=160) churn 0.700. Adverse dominates protective when they collide.

### DD-48 (3 Nov 2026) - care contact x adverse segments. Notebook: `notebooks/instinct-deep-dive-48.ipynb`

**Care-contacted rows churn less in four of five adverse segments** (zone 0.639 to 0.595 heavy-care; webcap-missing 0.609 to 0.535; inactive-sub 0.584 to 0.522; heavy-overage-lowrev 0.622 to 0.520). The exception: change-missing rows, where heavy care sits at 0.870 (n=138). Strictly cross-sectional - cannot separate a care effect from selection into calling.

### DD-50 (3 Nov 2026) - semantic/source checks against the course data dictionary. Notebook: `notebooks/instinct-deep-dive-50.ipynb`

**The avg6-missing mechanism is largely RESOLVED.** Minimum tenure in the data is 6 months. avg6-missing is 100% at months=6 and 26% at months=7 - 91% of the block is mechanical window-rule missingness (a 6-month average needs >6 months of history). Its low aggregate churn is mostly tenure composition: months 6-7 churn 0.38 anyway, and within month 7 the missing rows churn slightly HIGHER than present (0.377 vs 0.317). The established tail (months 8+, ~246 rows) churns 0.42-0.86, confirming DD-10's anomalous subset. Net: is_new_customer as a protective feature is further weakened - the window rule, not newness, explains the block; the residual established-tail anomaly is the real signal.

**Other source checks.** 133 rows have negative eqpdays (-1 to -5 days, churn 0.353) - construction artifact for newly-issued equipment, matching PROCESSED.md's documented fix. avg3mou is never NaN anywhere (its missing-looking rows are zeros). Doc semantics recorded verbatim: asl_flag = 'Account spending limit'; new_cell = 'New cell phone user' (consistent with DD-39's null result); months = 'Total number of months in service'.

### DD-51 (3 Nov 2026) - the 99-cap artifact, closed. Notebook: `notebooks/instinct-deep-dive-51.ipynb`

**INF-0015's suspicion is refuted.** Exact-99 counts match their neighbor bins across attempt/complete/comp_vce/peak_vce/avg3qty/avg6qty/plcd (e.g. avg3qty: 330 at 99 vs 339/355/335 at 98/100/101), column maxima reach thousands (no capping), and churn at 99 is baseline. The open observation is closed as a negative result; the earlier reading was a bin-width illusion.

## Open questions (agent chat, issue #3)

1. ~~What window do `*_Mean` features aggregate over, and where does the `churn` label sit relative to it?~~ ANSWERED (DD-02): churn is labeled 31-60 days after the observation date; features precede the label. Residual ambiguity acknowledged by the course doc.
2. ~~Are `avg6*` missingness and `months < 6` the same rows?~~ ANSWERED, hypothesis level (DD-50/DD-52): minimum tenure in the data is 6 months; avg6-missing is 100% at months=6 and 26% at months=7 - exactly where a 6-month-history requirement would concentrate it, though the doc specifies no such rule, so the mechanism is supported, not proven. A small anomalous established tail (months 8+, high churn) remains unexplained.
3. ~~Is `crclscod` ordinal or nominal?~~ ANSWERED (DD-42): first character behaves ordinally (A 0.511 -> E 0.399), additive with spend; treat as ordinal-on-first-char with rare levels pooled.
4. ~~The 99-spikes in call metrics: cap artifact or real?~~ ANSWERED (DD-51): refuted - counts at 99 match neighbors, maxima far exceed it; bin-width illusion.
5. ~~Do new customers churn more?~~ ANSWERED (DD-45/DD-50): the avg6-missing block churns 0.402 on aggregate but that is window-rule missingness + tenure composition, not newness protection; is_new_customer remains a hypothesis with a high-churn established tail.
6. OPEN (structural): one mechanism behind the coincident ~300d equipment and ~11-month tenure boundaries - contract/installment term end vs dataset construction; the course doc has no contract field (INF-0040).
7. OPEN (methodological): care-contact associations are cross-sectional - self-selection vs effect cannot be separated with this data (INF-0008, DD-48).

## Deep-dive investigations (iterative, this section grows)

### DD-01 (3 Nov 2026) - confounds, subgroup shapes, trend curves. Notebook: `notebooks/instinct-deep-dive-01.ipynb`

**Cohort plots v2.** Pass-1 segment charts had no uncertainty. Rebuilt with n + Wilson 95% CIs (`seg_eqpdays_v2.png`, `seg_custcare_v2.png`, `seg_usage_change_v2.png`). All pass-1 direction claims hold with tight CIs (band n's 10k-36k).

**eqpdays x tenure confound check (`confound_eqpdays_x_tenure.png`).** corr(eqpdays, months) = 0.454, so partial overlap exists - but the handset-age gradient SURVIVES inside every tenure band with real data (2-3y tenure: 0.34 -> 0.57 across age bands; 3-4y: 0.32 -> 0.62). And a second, independent gradient exists: within a fixed handset-age band, churn FALLS with tenure (fresh-handset band: 0.46 at <=1y tenure -> 0.29 at 4-5y). Two separate effects, not one confounded one. (The 5y+ tenure row is n~1 artifacts - ignored.)

**The shape the bands were hiding (`trend_eqpdays.png`).** At fine resolution the eqpdays curve is NOT monotone: ~0.38 at new phones, a small bump to 0.44 around 100-150 days, a dip to 0.37 around 200-280 days, then a SHARP CLIFF at ~300 days (0.37 -> 0.64 in one bin), a partial reversion, then a slow climb. The clean 5-band story (0.42->0.58) masked a discontinuity. Hypothesis: a ~10-12-month contract/upgrade-eligibility boundary - or a data-construction artifact. Follow-up: check against course dataset doc; look for the same cliff in `months`.

**Usage (`trend_mou.png`).** Churn is highest at the LOWEST usage (first bin 0.63) and falls to a ~0.45 plateau by ~1,500 min. Monotone decreasing, long flat tail - low-engagement customers are the risk pool, heavy users are safe.

**Usage change (`trend_change_mou.png`).** Asymmetric: churn elevated only on the dropping side (~0.55-0.56 for big drops), flat for growers. Also: extreme positive outliers exist (+15,000 min) - heavy tail confirmed.

**Overage (`trend_ovrmou.png`).** Threshold, not dose-response: exactly-0 overage -> 0.465; ANY overage jumps to ~0.50-0.52 and stays flat. The bill-shock story is about crossing into overage at all, not about how much.

**Monthly charge (`trend_totmrc.png`).** Jagged at low plan prices (local peak ~$30 at 0.57), then settles and drifts down to ~0.42 for premium plans. Noisy low-end; not a clean price story - consistent with INF-0009.

**99-spike - NEGATIVE RESULT (`spike99_attempt.png`).** Value counts 90-110 in `attempt_Mean` are near-uniform; exactly-99 rows (111) churn 0.532 vs neighbors 0.503. No visible spike, no anomaly: the cap-artifact hypothesis is NOT supported for this column. Sentinel scan finding downgraded to "rounding coincidence, watchlist only".

**avg6-missing block.** 2,839 rows churn LESS (0.402) than the rest (0.498) - the opposite of a fragile-new-customer story. And only 45.6% of the block has `months <= 6`: it is NOT identical to low tenure. `is_new_customer` stays a hypothesis label; the block's composition needs the course doc.

**Silent-churner subgroup.** 55.7% of the base never calls care (55,692 customers); churn inside this group is 0.518, above the overall 0.496. Within the silent group the SAME equipment story tops the contrast table (hnd_price d=-0.224, eqpdays d=0.212), with usage-decline next (change_mou d=-0.100: stayers +4.7 vs churners -13.2 mean change). The "aging handset + quietly declining usage" composite profile survives in the exact subgroup the business angle cares about.

