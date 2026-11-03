# Reproducibility audit extension: DD-53..63 (3 Nov 2026, 21:10 IST)

Method: git archive HEAD -> /tmp/audit-dd clean dir; jupyter nbconvert --execute --inplace per notebook, in DD order; regenerated artifacts compared to committed.

## Execution (all PASS)
- DD-53: PASS
- DD-54: PASS
- DD-55: PASS
- DD-56: PASS
- DD-57: PASS
- DD-58: PASS
- DD-59: PASS
- DD-60: PASS
- DD-61: PASS
- DD-62: PASS
- DD-63: PASS

## Artifact reproduction
- JSON summaries (11): EXACT MATCH (dd53..dd63 summary.json)
- CSVs (4): BYTE-MATCH (dd54_screen, dd56_decisions, dd59_screen_cat, dd60_outlier_sensitivity)
- PNGs (5): PIXEL-MATCH via PIL ImageChops (dd54_screen, dd55_vif, dd59_screen_cat, dd60_outliers, dd61_standardization)

Result: 11/11 notebooks clean-dir reproducible; combined coverage DD-01..63 (prior audit covered 52).

DD-64 extension (21:13 IST): clean-dir EXEC PASS; dd64-summary.json + dd64_normalization.csv BYTE-MATCH; dd64_experiments.png BYTE-MATCH. Combined coverage now DD-01..64 (all 63 tracked notebooks).

Addendum (21:18 IST): after review-driven figure revisions, DD-60/61/64 re-executed and DD-65 added; clean-dir re-audit of DD-60/61/64/65: all PASS, all 7 regenerated artifacts (3 PNG + 4 JSON) BYTE-MATCH committed versions. Full coverage: DD-01..65, 64 tracked notebooks.
