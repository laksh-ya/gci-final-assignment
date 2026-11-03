# DD-49 Reproducibility audit (3 Nov 2026)

Method: every notebook in `notebooks/` (48 files) re-executed from scratch in a clean directory (`/home/sandbox/repro-audit`, data symlinked, empty figures dir), nbclient, python3 kernel, timeout 280s each.

Result: **48/48 notebooks execute with 0 errors.** All 118 figure PNGs and all 48 summary JSONs regenerate. Total re-execution time 188.0s (slowest: instinct-eda.ipynb 50.0s; all deep dives <= 5.2s). No hidden state, no order dependence: the audit directory started with no figures, so every referenced artifact is produced by its own notebook.

Per-notebook results: `docs/repro-audit.json`.

Caveats: this verifies executability and artifact regeneration, not numerical identity of every figure pixel across runs (matplotlib output is deterministic given same data and code, and the data files are unchanged and committed). Randomness: DD-38 uses a seeded RandomState(42).
