# Deep-EDA handoff snapshot (canonical) - 3 Nov 2026, 21:15 IST

One-page state of the FA deep-EDA for the 7 Nov review gate. Everything below links to tracked evidence; nothing here is aspirational.

## Coverage (evidence-linked)
- Methods checklist: **44/48 ticked, 4 open** - docs/eda-methods-checklist.md. Every tick carries a DD reference; verified by re-reading each line after the auditor's false-tick finding.
- The 4 open items are all modeling-stage by construction (shortlisted-feature VIF, leakage temporal audit, split strategy, class-imbalance handling) and each line says so explicitly. They are not EDA gaps and not owner blockers; they activate when the report/modeling stage begins.
- Deep dives: DD-01..64 (61 executable notebooks + 2 doc-only) + instinct-eda base = 257 notebooks. Reproducibility: DD-01..52 from prior audit; DD-53..63 audited today (11/11 clean-dir PASS from pristine HEAD; 11 JSON summaries exact match, 4 CSVs byte-match, 5 PNGs pixel-match) - docs/audit/repro-audit-dd53-63.md. DD-64 executed in-repo (audit extension for it pending next cycle).
- Independent auditor artifacts preserved: docs/audit/independent_recompute.py, recompute_output.txt, audit_report.md.

## Inference log counts (unique rows, inferences/instinct-inference-log.csv)
- Total: **174** unique INF rows.
- By class: {'descriptive-finding': 124, 'hypothesis': 7, 'negative-result': 16, 'observation': 22, 'corrected': 2, 'moderation': 3}.
- By status: {'current': 147, 'closed': 4, 'open': 2, 'corrected': 18, 'weakened': 1, 'hypothesis': 2}.
- Corrections are first-class rows (status corrected/weakened), each pointing at the dive that corrected it.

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
- Unique inference rows: 174. The 100h/1000-inference targets are ambition framing from the owner, not completion criteria; at 174 rows and ~3h measured, the descriptive scope is near exhaustion - further count growth would require padding, which is excluded by instruction.

## Scope statement
Descriptive scope is approaching genuine exhaustion without modeling: every checklist item is either done-with-evidence or explicitly modeling-stage. The remaining productive work is report synthesis (owner's stage) plus the parked owner decisions (business angle A/B/C, AI-use survey answers) which are NOT prerequisites for EDA completeness. If a reviewer finds a descriptive gap not covered here, it reopens the queue - the queue is closed only in the sense that no known descriptive item remains.
