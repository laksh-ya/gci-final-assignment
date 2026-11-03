# Reproducibility audit extension: DD-66..85 (3 Nov 2026, 21:40 IST)

Method: git archive HEAD -> /tmp/audit-dd2 clean dir; jupyter nbconvert --execute --inplace per notebook, in DD order; regenerated artifacts compared byte-level (cmp) to committed.

## Execution (all PASS, 0 tracebacks)
- DD-66 through DD-85 inclusive: 20/20 notebooks EXEC OK.

## Artifact reproduction
- 20 summary JSONs (dd66..dd85-summary.json): BYTE-MATCH committed.
- 1 CSV (dd67_mi_screen.csv): BYTE-MATCH committed.
- No PNGs in this range (summary-only dives).

Result: 20/20 notebooks clean-dir reproducible. Combined coverage: DD-01..85, all 84 tracked notebooks (83 deep-dive + base; labels 43/49 doc-only).
