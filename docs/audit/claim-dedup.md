# Claim-level de-duplication audit (3 Nov 2026, 21:34 IST)

Method: surface-similarity over log claim text (token Jaccard, stopwords removed, IDs/evidence paths included in tokenization). Union-find clustering at thresholds 0.5 (aggressive merge) and 0.35 (loose). This is NOT full semantic equivalence - clusters need human judgment; numbers below are bounds, not verdicts.

## Threshold 0.5: 195 rows -> 183 clusters (1 multi-row, largest 13)

- cluster n=13: INF-0025, INF-0036, INF-0046, INF-0067, INF-0073, INF-0083, INF-0095, INF-0097, INF-0099, INF-0139, INF-0140, INF-0143, INF-0149
    - INF-0025 [corrected]: eqpdays trend is non-monotone at fine resolution: SHARP CLIFF at ~300 days (0.37->0.64 in one bin); 5-band cohort view masked it
    - INF-0036 [corrected]: eqpdays cliff is robust: fixed 30-day windows delta +0.23 at the (270,300]->(300,330] boundary (n 4,907/7,423, tight CIs), sharp a
    - INF-0046 [corrected]: eqpdays 300-400 band is the hottest equipment band at EVERY usage decile (0.54-0.70) - the equipment cliff is not a usage-level co

## Threshold 0.35: 195 rows -> 183 clusters (1 multi-row, largest 13)

- cluster n=13: INF-0025, INF-0036, INF-0046, INF-0067, INF-0073, INF-0083, INF-0095, INF-0097, INF-0099, INF-0139, INF-0140, INF-0143, INF-0149
    - INF-0025 [corrected]: eqpdays trend is non-monotone at fine resolution: SHARP CLIFF at ~300 days (0.37->0.64 in one bin); 5-band cohort view masked it
    - INF-0036 [corrected]: eqpdays cliff is robust: fixed 30-day windows delta +0.23 at the (270,300]->(300,330] boundary (n 4,907/7,423, tight CIs), sharp a
    - INF-0046 [corrected]: eqpdays 300-400 band is the hottest equipment band at EVERY usage decile (0.54-0.70) - the equipment cliff is not a usage-level co

## Standing-claims analysis (claim text only, evidence paths excluded)

Standing rows (status not corrected/weakened): 176 of 195.
Sensitivity across thresholds: thr 0.5: 176 clusters (0 multi, largest 1); thr 0.4: 176 clusters (0 multi, largest 1); thr 0.3: 174 clusters (2 multi, largest 2); thr 0.25: 170 clusters (5 multi, largest 3).

The only duplicate family DETECTED BY THIS LEXICAL HEURISTIC in the full log is the 13-member equipment-cliff family - all 13 already marked corrected. Among standing rows, the heuristic detects no claim-level duplication down to Jaccard 0.25. Detection is not proof: token overlap cannot establish semantic distinctness, so 'only one duplicate family' and any distinct-claim count are unsupported by this method.

Distinct-claim accounting (bounds, not verdicts):
- Log rows: 195 (history, includes superseded).
- Standing rows: 176 (superseded 19 removed by status).
- Detected duplicate claims among standing rows by this diagnostic: 0 detected (method limit: token overlap cannot prove semantic distinctness; differently-worded duplicates would pass).
- Standing rows: 176. Semantic distinctness is NOT established by the lexical heuristic - no count of 'unique validated inferences' toward the 1000 target is claimed from this analysis.
