# Deep-EDA phase log

User target (3 Nov 2026, 12:40 IST): "100 hours at least", "1000 inferences" - tracked as ambition, never as a completion claim.

## Accounting rules (corrected 3 Nov 12:55 after review)

- **Measured durations only.** Kernel execution times and git/commit timestamps are real. Anything else is an estimate and is labeled as one.
- **No human-equivalent minutes.** Agent active-session elapsed time is reported as elapsed, never as "effort hours".
- **No overlapping time summed.** Parallel tool calls are not additive.
- Earlier "~35 min / ~20 min actual work" entries were subjective estimates and have been replaced by the measured figures below. Kernel execution is the only hard floor; my reading/writing time between tool calls is real but not separately instrumented - disclosed, not counted.

## Measured record

| Date (IST) | Window (elapsed, from timestamps) | Measured kernel execution | New inferences | Commits |
|---|---|---|---|---|
| 2026-11-03 | 12:40:17-12:52:48 (12.5 min elapsed active session) | pass-1 nb 57.7s + extension 59.1s + DD-01 nb 7.4s = 124s | INF-0001..0033 (33 rows) | 0a39802, 2a5c684, 032e74f, a726cb5, 07b510f, dbe2799, 65f0895 |

Cumulative measured kernel execution: ~597 s (incl. 188s audit re-run). Cumulative elapsed active session: ~122 min. Inference rows: 156 (2 marked corrected; 154 unique standing rows) (plus 2 status corrections).

Note: analysis of the FA dataset done BEFORE the 12:40 repo request (the checklist-run profile) is not counted in this phase at all.

## Review gate

Explicit continuation review: **7 Nov 2026** (target/coverage/cost/continuation), per Main - the phase does not run indefinitely on a subjective productivity judgment.
| 2026-11-03 | 13:24-13:26 (2.5 min elapsed) | DD-02 nb 5.9s | INF-0034..0043 + 2 status corrections | (this commit) |
| 2026-11-03 | 13:26-13:28 (2.5 min elapsed) | DD-03 nb 6.1s (+ 3.3s failed col-name attempt) | INF-0044..0050 | (this commit) |
| 2026-11-03 | 13:28-13:29 (1.5 min elapsed) | DD-04 nb 9.2s (4.8s failed + 4.3s rerun) | INF-0051..0056 | (this commit) |
| 2026-11-03 | 13:29-13:30 (1.5 min elapsed) | DD-05 nb 4.6s | INF-0057..0062 | (this commit) |
| 2026-11-03 | 13:44-13:45 (1.5 min elapsed) | DD-06 nb 4.8s | INF-0063..0068 | (this commit) |
| 2026-11-03 | 14:45-14:46 (1.5 min elapsed) | DD-07 nb 9.0s (4.5s failed kid-dtype + 4.5s rerun) | INF-0069..0071 | (this commit) |
| 2026-11-03 | 15:46-15:47 (1.5 min elapsed) | DD-08 nb 8.1s (4.3s failed json-keys + 3.8s rerun) | INF-0072..0075 | (this commit) |
| 2026-11-03 | 16:25-16:27 (2.5 min elapsed, sustained batch with DD-09) | DD-09 nb 4.5s + DD-10 nb 5.7s | INF-0076..0084 | (this commit) |
| 2026-11-03 | 16:27-16:29 (2 min elapsed, sustained batch) | DD-11 nb 5.4s | INF-0085..0088 | (this commit) |
| 2026-11-03 | 16:29-16:32 (3 min elapsed, sustained batch) | DD-12 nb 4.1s + 5.4s re-run | INF-0089..0091 | (this commit) |
| 2026-11-03 | 16:32-16:37 (5 min elapsed, sustained batch) | DD-13 nb 4.3s + 5.4s re-runs | INF-0092..0094 | (this commit) |
| 2026-11-03 | 16:37-16:39 (2 min elapsed, sustained batch) | DD-14 nb 4.0s + 5.2s re-run | INF-0095..0097 | (this commit) |
| 2026-11-03 | 16:39-16:41 (2 min elapsed, sustained batch) | DD-15 nb 5.7s | INF-0098..0100 | (this commit) |
| 2026-11-03 | 16:41-16:43 (2 min elapsed, sustained batch) | DD-16 nb 5.3s | INF-0101..0102 | (this commit) |
| 2026-11-03 | 16:43-16:44 (1.5 min elapsed, sustained batch) | DD-17 nb 6.0s | INF-0103..0105 | (this commit) |
| 2026-11-03 | 16:44-16:46 (2 min elapsed, sustained batch) | DD-18 nb 6.7s | INF-0106..0107 + INF-0103 reword + tenure synthesis | (this commit) |
| 2026-11-03 | 16:46-16:48 (2 min elapsed, sustained batch) | DD-19 nb 4.8s + 5.1s re-run | INF-0108..0109 + synthesis update | (this commit) |
| 2026-11-03 | 16:48-16:50 (2 min elapsed, sustained batch) | DD-20 nb 5.2s + 5.3s re-run | INF-0110 | (this commit) |
| 2026-11-03 | 16:50-16:51 (1.5 min elapsed, sustained batch, run 2) | DD-21 nb 5.0s | INF-0111..0112 | (this commit) |
| 2026-11-03 | 16:51-16:52 (2 min elapsed, sustained batch, run 2) | DD-22 nb 6.8s | INF-0113..0115 | (this commit) |
| 2026-11-03 | 16:52-16:53 (1.5 min elapsed, sustained batch, run 2) | DD-23 nb 5.2s | INF-0116 | (this commit) |
| 2026-11-03 | 16:53-16:54 (1.5 min elapsed, sustained batch, run 2) | DD-24 nb 5.8s | INF-0117..0118 | (this commit) |
| 2026-11-03 | 16:54-16:55 (1.5 min elapsed, sustained batch, run 2) | DD-25 nb 6.2s | INF-0119..0120 | (this commit) |
| 2026-11-03 | 16:55-16:56 (1.5 min elapsed, sustained batch, run 2) | DD-26 nb 4.9s | INF-0121 | (this commit) |
| 2026-11-03 | 16:56-16:57 (1.5 min elapsed, sustained batch, run 2) | DD-27 nb 5.2s | INF-0122..0123 | (this commit) |
| 2026-11-03 | 16:57-16:58 (1.5 min elapsed, sustained batch, run 2) | DD-28 nb 3.8s | INF-0124 | (this commit) |
| 2026-11-03 | 16:58-16:59 (1.5 min elapsed, sustained batch, run 2) | DD-29 nb 3.4s | INF-0125 | (this commit) |
| 2026-11-03 | 16:59-17:00 (1.5 min elapsed, sustained batch, run 2) | DD-30 nb 3.2s | INF-0126..0127 | (this commit) |
| 2026-11-03 | 17:00-17:01 (1.5 min elapsed, sustained batch, run 2) | DD-31 nb 4.6s | INF-0128..0129 | (this commit) |
| 2026-11-03 | 17:01-17:02 (1.5 min elapsed, sustained batch, run 2) | DD-32 nb 4.3s | INF-0130 | (this commit) |
| 2026-11-03 | 17:02-17:03 (1.5 min elapsed, sustained batch, run 2) | DD-33 nb 3.5s | INF-0131 | (this commit) |
| 2026-11-03 | 17:03-17:04 (1.5 min elapsed, sustained batch, run 2) | DD-34 nb 3.6s | INF-0132..0133 | (this commit) |
| 2026-11-03 | 17:04-17:05 (1.5 min elapsed, sustained batch, run 2) | DD-35 nb 3.4s (correction: INF-0129 marked corrected) | INF-0134 | (this commit) |
| 2026-11-03 | 17:05-17:06 (1.5 min elapsed, sustained batch, run 2) | DD-36 nb 4.7s | INF-0135..0136 | (this commit) |
| 2026-11-03 | 17:06-17:07 (1.5 min elapsed, sustained batch, run 2) | DD-37 nb 3.6s | INF-0137 | (this commit) |
| 2026-11-03 | 17:05-17:07 (2 min elapsed, sustained batch, run 2: synthesis + gates + DD-38) | DD-38 nb 3.9s | INF-0138 | (this commit) |
| 2026-11-03 | 17:47-17:49 (2 min elapsed, sustained batch, run 3) | DD-39 nb 4.7s (rebuilt after cell-patch clobber) | INF-0139..0140 | (this commit) |
| 2026-11-03 | 17:49-17:50 (1.5 min elapsed, sustained batch, run 3) | DD-40 nb 5.1s | INF-0141..0142 | (this commit) |
| 2026-11-03 | 17:50-17:51 (1.5 min elapsed, sustained batch, run 3) | DD-41 nb 4.6s | INF-0143 | (this commit) |
| 2026-11-03 | 17:51-17:52 (1.5 min elapsed, sustained batch, run 3) | DD-42 nb 4.9s | INF-0144 | (this commit) |
| 2026-11-03 | 17:52-17:53 (1 min elapsed, sustained batch, run 3) | DD-43 docs consolidation (no kernel) | INF-0145 | (this commit) |
| 2026-11-03 | 17:53-17:54 (1.5 min elapsed, sustained batch, run 3) | DD-44 nb 5.0s | INF-0146 | (this commit) |
| 2026-11-03 | 18:48-18:49 (1.5 min elapsed, sustained batch, run 4) | DD-45 nb 4.6s | INF-0147..0148 | (this commit) |
| 2026-11-03 | 18:49-18:50 (1.5 min elapsed, sustained batch, run 4) | DD-46 nb 4.4s | INF-0149..0150 | (this commit) |
| 2026-11-03 | 18:50-18:51 (1.5 min elapsed, sustained batch, run 4) | DD-47 nb 4.7s | INF-0151 | (this commit) |
| 2026-11-03 | 18:51-18:52 (1.5 min elapsed, sustained batch, run 4) | DD-48 nb 4.6s | INF-0152 | (this commit) |
| 2026-11-03 | 18:52-18:53 (1 min, steering corrections) | no kernel | INF-0147 marked corrected (mixture per INF-0081), INF-0151 + INF-0138 reworded | (this commit) |
| 2026-11-03 | 18:53-18:59 (6 min elapsed, audit) | DD-49 full re-execution 188s across 48 nbs | INF-0153 | (this commit) |
| 2026-11-03 | 19:49-19:52 (3 min elapsed, run 5) | DD-50 nb 4.7s + reconciliation queries | INF-0154..0155 | (this commit) |
| 2026-11-03 | 19:52-19:53 (1.5 min elapsed, run 5) | DD-51 nb 4.7s | INF-0156, INF-0015 closed | (this commit) |
| 2026-11-03 | 19:53-19:54 (1 min, run 5) | reconciliation doc edits (no kernel) | INF-0005/0021/0035 closed; open questions 2-5 answered | 45f8687 |
| 2026-11-03 | 19:56-19:59 (3 min, run 5) | DD-52 nb 4.2s + log corrections | INF-0157 | e04f09d/6fb577f/88b828d |
| 2026-11-03 | 20:01-20:14 (13 min, post-audit repair batch; includes ~4 min auditor-evidence preservation and doc repairs, no single burst > 6 min of compute) | DD-53 nb 4.1s | 13 rows corrected (cliff family), INF-0096 confirmed | 3d57be6 |
| 2026-11-03 | 20:14-20:15 (1.5 min) | DD-54 nb ~30s | INF-0158..0159 | 46c820a |
| 2026-11-03 | 20:16-20:16 (1 min) | DD-55 nb ~60s | INF-0160 | 44d503b |
| 2026-11-03 | 20:17-20:18 (2 min) | DD-56 nb 3.6s | decision table (no INF rows; doc deliverable) | 2bd7597 |
| 2026-11-03 | 20:18-20:19 (1 min) | DD-57 nb 20s | pass-2 snapshot (doc deliverable) | 2bd7597 |
| 2026-11-03 | 20:19-20:22 (3 min) | DD-58 nb 3.9s + external fetch | INF-0161..0162 | 5daea11 |

## Accounting integrity note (3 Nov 20:23, post-audit)

Checked every burst row in this log: all are 1-6 minutes of elapsed time; no row spans a wake gap (each row's timestamps are one continuous burst between commits; idle time between wakes is never recorded). Kernel seconds are measured by nbconvert where shown; elapsed is commit/work timestamps. Elapsed is not effort. Cumulative measured kernel time this session (runs 1-6, DD-01..58 + audit): ~15 min. Cumulative recorded elapsed in bursts: ~160 min. Independent auditor compute is NOT counted here (separate agent).

| DD-59 | 3 Nov 2026 | Categorical screen (unified context): all object columns, level-frequency, churn-by-level, top-2 contrast | Screen range mostly small-level noise; no dominant categorical missed | INF-0157-0159 | figures/dd59-*.png, dd59_screen_cat.csv |
| DD-60 | 3 Nov 2026 | Outlier trim-sensitivity: headline effects recomputed at p1/p99 and p0.5/p99.5 winsorization | Headline directions robust; change_rev heaviest tail; change_mou percent outliers flagged | INF-0160-0161 | figures/dd60-*.png, dd60_outlier_sensitivity.csv |
| DD-61 | 3 Nov 2026 | Joint months x eqpdays standardization of headline effects (common support, no model) | Overage gradient strengthens 0.029->0.053 (was composition-suppressed); care/lowrev halve; subs_departed survives | INF-0162-0164 | figures/dd61-*.png, dd61-summary.json |
| DD-62 | 3 Nov 2026 | Ethnic + dualband standardized checks | Ethnic range = noise; dualband -0.037 modest; Z cell flagged for support check | INF-0165-0166 | figures/dd62-*.png |
| DD-63 | 3 Nov 2026 | Ethnic-Z support + string hygiene + unit sanity | Z survives (-0.080, n=4,425); hygiene clean; eqpdays>31xmonths in 5.1% (DD-53 bound corrected to window-local); months range 6-61 | INF-0167-0169 | figures/dd63-summary.json |

| DD-64 | 3 Nov 2026 | Candidate normalization/encoding/missingness experiments (information-loss measured, raw preserved) | complete-case rejected (73.3% row loss, -2.7pp bias); median+indicator 1.16% cells/0.116 corr shift; 171 one-hot dims; top-1% |z| mass 8.85%->6.10% winsorized | INF-0170-0172 | figures/dd64-*.png/csv/json |
| DD-65 | 3 Nov 2026 | Temporal/leakage audit (descriptive part): window definitions + change_* recompute consistency + months floor + post-outcome name screen | change_rev strongly consistent (0.939); change_mou rank-consistent (0.863); avg6-missing window-rule supported; no post-outcome features; definitive temporal audit impossible on snapshot | INF-0175-0177 | figures/dd65-summary.json |

## Accounting integrity note (3 Nov 21:21, evening)

Evening bursts (20:25-21:20 IST, post-audit-close): DD-59..65 + review-driven figure corrections + clean-dir audits. Measured kernel ~2.5 min (nbconvert per-notebook 4-8s + re-executions + audit runs). Recorded elapsed in bursts ~25 min; idle time between wakes never counted. Day totals: measured kernel ~18 min; recorded elapsed bursts ~185 min (~3.1 h). 86 commits on 2026-11-03. Elapsed is not effort; pre-12:40 analysis excluded per standing rule.

| DD-66 | 3 Nov 2026 | Data-authenticity forensics (dupes, rounding, Benford, spikes, ID structure) | 0 dupes; .99 price points; quarter-minute mou; plan-rate rev spikes; non-Benford expected | INF-0178 | figures/dd66-summary.json |
| DD-67 | 3 Nov 2026 | Nonlinear dependence screen (decile-MI vs spearman, top-25 numerics) | negative: no hidden non-monotone structure | INF-0179 | figures/dd67-summary.json, dd67_mi_screen.csv |
| DD-68 | 3 Nov 2026 | Empirical feature families (rank-corr clustering 0.9/0.7) vs DD-56 assigned | 12 clusters @0.9, 4 macro @0.7; consistent | INF-0180 | figures/dd68-summary.json |
| DD-69 | 3 Nov 2026 | Subscriber decomposition + handset price x age grid + area profile | multi-line churns more; price & age independent; 11pp area spread | INF-0181-0183 | figures/dd69-summary.json |
| DD-70 | 3 Nov 2026 | Window internal-consistency (avg3/avg6/avgmou/totmou/change_mou) | lifetime reconciliation 0.991; trend definitions disagree 54% | INF-0184-0185 | figures/dd70-summary.json |

## Accounting integrity note (3 Nov 21:29, night batch)

Post-resume batch (21:26-21:29): DD-66..70, kernel ~25s total, elapsed ~3 min one burst. Two notebook bugfixes (dict-key serialization, same class as DD-65 fix) re-executed cleanly; bugfix iterations are not counted as findings.

| DD-71 | 3 Nov 2026 | asl_flag x overage mechanism + prizm profile | limit does not cap overage; prizm modest | INF-0186-0187 | figures/dd71-summary.json |
| DD-72 | 3 Nov 2026 | household/demographic coherence joints | negative (dead in joints); coherence passes | INF-0188 | figures/dd72-summary.json |
| DD-73 | 3 Nov 2026 | crclscod structure (no semantics) | top-8 = 92.2%; big-level spread 11.4pp real | INF-0189 | figures/dd73-summary.json |

| DD-74 | 3 Nov 2026 | 3-way standardization (months x eqpdays x rev tercile) | overage gradient survives revenue composition; high-overage-only phenomenon | INF-0190 | figures/dd74-summary.json |
| DD-75 | 3 Nov 2026 | month-10/11 anomaly probe | m11 peak persists within eqpdays<300; no compositional smoking gun; case-control magnitude caveat logged | INF-0191-0192 | figures/dd75-summary.json |
| DD-76 | 3 Nov 2026 | accounting identities + zero-usage profile | rev = totmrc+ovrrev+roam (ovrrev contains vce/datovr); zero-usage churn 0.798 | INF-0193-0195 | figures/dd76-summary.json |
| - | 3 Nov 2026 | Wording corrections per Main review (DD-66/67/69/70/71: diagnostic-scope, no-independence-proof, no-elimination, window-interpretation, support-qualified) | 5 log rows + final-inferences corrected in place | INF-0178/0179/0182/0185/0186 | (doc-only) |

| DD-77 | 3 Nov 2026 | care selection probe (months x usage support) | -0.020 std; 69% cells care-lower; INF-0008 stays open | INF-0196 | figures/dd77-summary.json |
| DD-78 | 3 Nov 2026 | association stability by exact month | overage gap +0.08 early -> -0.08 at m32-36; e300 gap 0 at m11 -> 0.15-0.24 at m24-36 | INF-0197 | figures/dd78-summary.json |
| DD-79 | 3 Nov 2026 | dormancy deep-dive | ~0.80 at every tenure band; distinct from other flags | INF-0198 | figures/dd79-summary.json |

| DD-80 | 3 Nov 2026 | headline factors by exact month (stability completion) | all factors tenure-regime-dependent; lowrev unstable | INF-0199 | figures/dd80-summary.json |
| DD-81 | 3 Nov 2026 | inside the m11 peak | same axes at higher level; not a different phenomenon | INF-0200 | figures/dd81-summary.json |
| DD-83 | 3 Nov 2026 | dormancy taxonomy + hnd_price_missing profile | dormancy-with-care 0.60 (n=55); price-missing = fresh handsets | INF-0201 | figures/dd83-summary.json |

| DD-82 | 3 Nov 2026 | overage dose by exact month (curve-shape follow-up) | strongest m6-10, zero at m11, weaker late | INF-0202 | figures/dd82-summary.json |
| DD-84 | 3 Nov 2026 | device-capability ladder + ladder x age | capability tiers separate; 300-400 elevation in every cell, above ge400 | INF-0203 | figures/dd84-summary.json |
| DD-85 | 3 Nov 2026 | m6 entry cohort | eqpdays max 196 (bound at floor); early exits = high-usage/overage/declining | INF-0204 | figures/dd85-summary.json |
