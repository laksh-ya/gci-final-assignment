# Deep-EDA handoff snapshot (canonical) - 3 Nov 2026, refreshed 21:40 IST

One-page state of the FA deep-EDA for the 7 Nov review gate. Everything below links to tracked evidence; nothing here is aspirational.

## Coverage (evidence-linked)
- Methods checklist: **45/48 ticked, 3 open** - docs/eda-methods-checklist.md. Every tick carries a DD reference; verified by re-reading each line after the auditor's false-tick finding.
- The 3 open items are all modeling-stage by construction (shortlisted-feature VIF, split strategy, class-imbalance handling) and each line says so explicitly. They are not EDA gaps and not owner blockers; they activate when the report/modeling stage begins.
- Deep dives: DD-01..85 = 85 labels; labels 43 and 49 are doc-only, so 83 numbered notebooks + base instinct-eda.ipynb = 84 notebooks total. Reproducibility: DD-01..65 clean-dir PASS (docs/audit/repro-audit-dd53-63.md + addenda); DD-66..85 clean-dir PASS (20/20 notebooks, 20 JSON + 1 CSV byte-match, no PNGs) - docs/audit/repro-audit-dd66-85.md. Full coverage: all 84 tracked notebooks.
- Independent auditor artifacts preserved: docs/audit/independent_recompute.py, recompute_output.txt, audit_report.md.

## Inference log reconciliation (one source: inferences/instinct-inference-log.csv, verified 21:38 IST)

Denominator definitions (state which one a claim uses):
- **Log rows = 204**: every INF entry ever written; audit history, includes superseded claims. IDs contiguous INF-0001..INF-0204, no duplicates, no gaps (computed 21:38 IST).
- **Standing rows = 185**: rows whose status is not corrected or weakened (204 - 19 superseded-as-stated).
- **Currently asserted = 176** (status=current): 132 descriptive-finding + 24 observation + 15 negative-result + 1 hypothesis + 2 moderation + 2 corrected = 176.

Class (what kind of claim) and status (lifecycle) are independent dimensions; both sum to 177 exactly:

| class | current | corrected | weakened | closed | open | hypothesis | row total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| descriptive-finding | 132 | 15 | 0 | 0 | 0 | 1 | 148 |
| observation | 24 | 0 | 0 | 0 | 0 | 0 | 24 |
| negative-result | 15 | 3 | 0 | 1 | 0 | 0 | 19 |
| hypothesis | 1 | 0 | 1 | 3 | 3 | 0 | 8 |
| moderation | 2 | 0 | 0 | 0 | 0 | 1 | 3 |
| corrected | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| column total | 176 | 18 | 1 | 4 | 3 | 2 | 204 |

Supersession: 19 rows (18 corrected + 1 weakened) no longer stand as originally stated; each names its correcting dive. ID uniqueness establishes row identity only; it does NOT prove claim-level de-duplication. Claim-level audit: docs/audit/claim-dedup.md (lexical heuristic, refreshed on the 204-row log) - the only duplicate family it detects is the already-corrected equipment-cliff family; among the 185 standing rows it detects no duplicates at thresholds >= 0.3 (2 two-row pairs at 0.25). The method cannot establish semantic distinctness, so no distinct-claim count toward the 1000 target is claimed.

## Artifact index
- Notebooks: notebooks/instinct-deep-dive-01..85.ipynb (labels 43/49 doc-only) + instinct-eda.ipynb = 84 notebooks.
- Figures/data artifacts: notebooks/figures/ - 126 PNGs, 84 summary JSONs, 6 CSVs, all notebook-named (ddNN-*). DD-66..85 are summary-only dives (20 JSON + 1 CSV, no PNGs). Decisive figures inspected pixel-level: dd61_standardization.png (raw vs standardized gaps), dd64_experiments.png (4-panel experiment summary), dd60_outliers.png (trim sensitivity).
- Documents: inferences/instinct-final-inferences.md (canonical synthesis + DD sections), docs/claim-register.md, docs/notebook-manifest.md, docs/preprocessing-decisions.md, docs/eda-methods-checklist.md, docs/deep-eda-phase-log.md, docs/audit/.
- Data products: data/processed_churn.csv.gz, data/processed_churn_v2.csv.gz (additive; raw CSVs never modified).

## Headline current account (post-standardization)
- Overage usage shows an observed conditional dose-gradient association (strengthens after months x eqpdays standardization: 0.029 -> 0.053 zero-vs-high; cross-sectional, not causal).
- care_any and low-revenue effects are roughly half composition (56% / 55% attenuation under standardization).
- subs_departed (prior line departure) survives standardization (0.075 -> 0.082).
- The 300-day equipment "cliff" is superseded: largely tenure composition + month-10 interaction + broad 320+ elevation at tenure 24+ (DD-53, 13 log rows corrected).
- change_missing marker is large but thin-supported under joint standardization (2 common cells) - flagged, not headlined.
- ethnic Z shows an observed standardized protective-direction conditional association (-0.080, n=4,425); level semantics unresolved, marker only.

## Genuine irreducible gaps (with reasons)
1. crclscod semantics - no codebook exists in course materials; kept unresolved by instruction.
2. ethnic level meanings (incl. Z) - same reason; treated as markers only.
3. INF-0008 care self-selection mechanism - cross-sectional data cannot separate selection from effect.
4. INF-0040 (~300d/~11mo) and month-10 equipment-interaction mechanisms - require billing-cycle data we do not have.
5. Provenance beyond lineage - Cell2Cell lineage is strong (identical tenure params, ranges, labels) but no course attribution exists in the docx; exact identity/license cannot be proven from available sources.
6. The 3 remaining modeling-stage checklist items (shortlisted-feature VIF, split strategy, class-imbalance) - need the modeling stage to activate. Leakage's descriptive part is done (DD-65: definitional + recompute consistency); a definitive per-row temporal audit is impossible on snapshot data with no dates.

## Measured effort vs the 100h/1000-inference framing
- Measured kernel time (nbconvert): ~17 min through DD-65 (last verified tally 21:19 IST); DD-66..85 kernel time not yet re-tallied - undercount, not estimate.
- Recorded elapsed work bursts: ~165 min cumulative as of 21:19 IST (commit-timestamp bursts, each <= 6 min, none spanning wake gaps; idle time never counted). Later bursts (DD-66..85 batches) not yet re-tallied - undercount, not padding.
- Unique inference rows: 204 log rows / 185 standing / 176 currently asserted (definitions above).
- **Shortfall: the user's explicitly requested 100 hours / 1000-inference minimum is NOT fulfilled** - last verified measured effort is ~165 min elapsed work bursts (~17 min kernel compute, both undercounts pending re-tally) and 204 log rows. We do not reframe this as met. Our saturation judgment (ours, not the user's): the known descriptive question space is covered, so additional rows would be slicing for count rather than new understanding. Whether to accept descriptive-scope saturation, commission specific further questions, or require more hours regardless is the user's decision - flagged for the 7 Nov gate.

## Scope statement
Descriptive scope is saturated by our judgment (not the user's) without modeling: every checklist item is either done-with-evidence (45/48) or explicitly modeling-stage (3/48). The remaining productive work is report synthesis (owner's stage) plus the parked owner decisions (business angle A/B/C, AI-use survey answers) which are NOT prerequisites for EDA completeness. If a reviewer finds a descriptive gap not covered here, it reopens the queue - the queue is closed only in the sense that no known descriptive item remains.
