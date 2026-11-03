# Deep-EDA handoff snapshot (canonical) - 3 Nov 2026, 21:15 IST

One-page state of the FA deep-EDA for the 7 Nov review gate. Everything below links to tracked evidence; nothing here is aspirational.

## Coverage (evidence-linked)
- Methods checklist: **44/48 ticked, 4 open** - docs/eda-methods-checklist.md. Every tick carries a DD reference; verified by re-reading each line after the auditor's false-tick finding.
- The 4 open items are all modeling-stage by construction (shortlisted-feature VIF, leakage temporal audit, split strategy, class-imbalance handling) and each line says so explicitly. They are not EDA gaps and not owner blockers; they activate when the report/modeling stage begins.
- Deep dives: DD-01..64 (61 executable notebooks + 2 doc-only) + instinct-eda base = 63 notebooks. Reproducibility: DD-01..52 from prior audit; DD-53..63 audited today (11/11 clean-dir PASS from pristine HEAD; 11 JSON summaries exact match, 4 CSVs byte-match, 5 PNGs pixel-match) - docs/audit/repro-audit-dd53-63.md. DD-64 executed in-repo (audit extension for it pending next cycle).
- Independent auditor artifacts preserved: docs/audit/independent_recompute.py, recompute_output.txt, audit_report.md.

## Inference log reconciliation (one source: inferences/instinct-inference-log.csv, verified 21:13 IST)

Denominator definitions (state which one a claim uses):
- **Log rows = 174**: every INF entry ever written; audit history, includes superseded claims. IDs contiguous INF-0001..INF-0174, no duplicates, no gaps (computed).
- **Standing rows = 155**: rows whose status is not corrected or weakened (174 - 19 superseded-as-stated).
- **Currently asserted = 147** (status=current), of which standing-by-class: 108 descriptive-finding, 22 observation, 12 negative-result, 2 hypothesis, 2 moderation, plus 2 correction-notice rows (class=corrected, status=current; they assert the correction itself).

Class (what kind of claim) and status (lifecycle) are independent dimensions; both sum to 174 exactly:

| class | current | corrected | weakened | closed | open | hypothesis | row total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| descriptive-finding | 108 | 15 | 0 | 0 | 0 | 1 | 124 |
| observation | 22 | 0 | 0 | 0 | 0 | 0 | 22 |
| negative-result | 12 | 3 | 0 | 1 | 0 | 0 | 16 |
| hypothesis | 1 | 0 | 1 | 3 | 2 | 0 | 7 |
| moderation | 2 | 0 | 0 | 0 | 0 | 1 | 3 |
| corrected (notice rows) | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| column total | 147 | 18 | 1 | 4 | 2 | 2 | 174 |

Supersession: 19 rows (18 corrected + 1 weakened) no longer stand as originally stated; each names its correcting dive. No duplicate claim IDs exist, so no row double-counts another's claim.

## Artifact index
- Notebooks: notebooks/instinct-deep-dive-01..64.ipynb + instinct-eda.ipynb.
- Figures/data artifacts: notebooks/figures/ - 126 PNGs, 63 summary JSONs, 5 CSVs, all notebook-named (ddNN-*). Decisive figures inspected pixel-level today: dd61_standardization.png (raw vs standardized gaps), dd64_experiments.png (4-panel experiment summary), dd60_outliers.png (trim sensitivity).
- Documents: inferences/instinct-final-inferences.md (canonical synthesis + DD sections), docs/claim-register.md, docs/notebook-manifest.md, docs/preprocessing-decisions.md, docs/eda-methods-checklist.md, docs/deep-eda-phase-log.md, docs/audit/.
- Data products: data/processed_churn.csv.gz, data/processed_churn_v2.csv.gz (additive; raw CSVs never modified).

## Headline current account (post-standardization)
- Overage usage has a genuine dose gradient (strengthens after months x eqpdays standardization: 0.029 -> 0.053 zero-vs-high).
- care_any and low-revenue effects are roughly half composition (56% / 55% attenuation under standardization).
- subs_departed (prior line departure) survives standardization (0.075 -> 0.082).
- The 300-day equipment "cliff" is superseded: largely tenure composition + month-10 interaction + broad 320+ elevation at tenure 24+ (DD-53, 13 log rows corrected).
- change_missing marker is large but thin-supported under joint standardization (2 common cells) - flagged, not headlined.
- ethnic Z is a real standardized protective-direction marker (-0.080, n=4,425), semantics unresolved.

## Genuine irreducible gaps (with reasons)
1. crclscod semantics - no codebook exists in course materials; kept unresolved by instruction.
2. ethnic level meanings (incl. Z) - same reason; treated as markers only.
3. INF-0008 care self-selection mechanism - cross-sectional data cannot separate selection from effect.
4. INF-0040 (~300d/~11mo) and month-10 equipment-interaction mechanisms - require billing-cycle data we do not have.
5. Provenance beyond lineage - Cell2Cell lineage is strong (identical tenure params, ranges, labels) but no course attribution exists in the docx; exact identity/license cannot be proven from available sources.
6. The 4 modeling-stage checklist items - need the report/modeling stage to activate.

## Measured effort vs the 100h/1000-inference framing
- Measured kernel time (nbconvert): ~15 min through DD-58 + ~1 min today (DD-59..64).
- Recorded elapsed work bursts: ~165 min cumulative (commit-timestamp bursts, each <= 6 min, none spanning wake gaps; idle time never counted).
- Unique inference rows: 174 log rows / 155 standing / 147 currently asserted (definitions above). The 100h/1000-inference targets are ambition framing from the owner, not completion criteria; at 174 rows and ~3h measured, the descriptive scope is near exhaustion - further count growth would require padding, which is excluded by instruction.

## Scope statement
Descriptive scope is approaching genuine exhaustion without modeling: every checklist item is either done-with-evidence or explicitly modeling-stage. The remaining productive work is report synthesis (owner's stage) plus the parked owner decisions (business angle A/B/C, AI-use survey answers) which are NOT prerequisites for EDA completeness. If a reviewer finds a descriptive gap not covered here, it reopens the queue - the queue is closed only in the sense that no known descriptive item remains.
