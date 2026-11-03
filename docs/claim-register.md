# Claim register: canonical claims, status, supersession

Current-state claims live in the "Canonical synthesis" section of `inferences/instinct-final-inferences.md`. This register maps each historically asserted claim to its current status and the evidence that superseded or confirmed it. Log rows in `inferences/instinct-inference-log.csv` carry the same status in their `status` column.

## Status vocabulary

- `standing` - current best descriptive account, listed in the synthesis
- `confirmed` - survived a dedicated robustness/common-support check
- `corrected` - superseded; original text retained in history, pointer here
- `weakened` - partially supported; scope narrowed
- `open` - genuinely unresolved with available data
- `negative-result` - tested and refuted

## Register

| Claim | Origin | Status | Superseding/confirming evidence |
| --- | --- | --- | --- |
| eqpdays 300-400d "sharp cliff", universal across stratifications | DD-01/02 (INF-0025/0036) | CORRECTED | DD-53 exact-month common-support test + independent audit: unconditional step largely tenure composition; no sharp local cliff |
| Cliff not a usage-level confound | DD-03 (INF-0046) | CORRECTED | DD-53: usage stratification does not condition on months |
| Cliff invariant to price/refurb/credit/PRIZM/new_cell/handset count | DD-06/09/41/44 (INF-0067/0073/0099/0139/0140/0143/0149) | CORRECTED | DD-53: all are unconditional-gap stratifications |
| Cliff inside every tenure band | DD-14 (INF-0095) | CORRECTED | DD-53: 6-12 band gap is months composition; small real gaps only at 24+ |
| Cliffs stack; double-flag zone 0.633/0.631 | DD-14 (INF-0097) | CORRECTED (interpretation) | DD-53: zone is mostly tenure-11 boundary; zone definition pinned (inclusive [300,400] = 12,135 rows, churn 0.6309; exclusive = 12,032) |
| Months 10->11 jump inside every equipment band | DD-14 (INF-0096) | CONFIRMED | DD-53: within eqpdays<300 0.332->0.645; within >=300 0.535->0.653 |
| Post-cliff plateau re-ascends to 1000d+ | DD-12 (INF-0083) | CORRECTED | DD-53: high-eqpdays support only at high tenure; shape claim inherits composition |
| avg6-missing block = new customers | DD-10 (INF-0081) | CORRECTED | DD-50/52: window-rule-consistent pattern (100% missing at m6, 26.1% at m7); 'mass at 4-7mo' misread (min tenure 6); '54% established' = months>=7 incl. window rows; true tail 8.7% |
| 99-cap artifact suspected | DD-01 (INF-0015) | NEGATIVE-RESULT | DD-51: exact-99 counts match neighbors; refuted |
| Negative eqpdays = construction artifact | DD-50 (INF-0155) | WEAKENED | DD-52: consistent with construction offset, mechanism unproven |
| crclscod first char ordinal | DD-42 (INF-0142) | UNRESOLVED nominal semantics | DD-42 monotone pattern is behavioral only; crclscod is NOT the public CreditRating column (DD-58); nominal levels preserved |
| Window rule explains avg6 missingness | DD-50 (INF-0154) | HYPOTHESIS (supported) | DD-50/52: pattern fits exactly; course doc specifies no availability rule - not proven |
| Care contact lowers churn | DD-11/12/48 (INF-0008 family) | WEAKENED + OPEN | DD-52: reversed at tenure 5-9mo and change-missing segment; null at hnd_price-missing; self-selection unresolvable cross-sectionally |
| Overage dose gradient | DD-05/24/27 (INF-0060/0117/0122/0123) | STANDING | synthesis: monotone as share-of-bill, steeper at low revenue; auditor reproduced quartiles exactly |
| change_mou-missing 0.761 / webcap-missing 0.592 | DD-30/36 (INF-0129/0134) | STANDING | auditor reproduced exactly (891/0.7609; 10,189/0.5915) |
| Inactive-subscriber flag 0.560 | DD-40 | STANDING | cross-sectional interpretation caveat applies |
| One mechanism for ~300d/~11mo coincidence | INF-0040 | OPEN | no contract field exists; min-tenure-6 is a source-construction property (DD-58) |
| Balanced/constructed sample | INF-0002 | SUPPORTED | DD-58: original case documents ~50% calibration construction; market calibration required |
| Cell2Cell lineage | DD-58 | STRONG LINEAGE EVIDENCE, not identity/provenance | matching moments/ranges/labels; no course attribution; not row-identical to public files; license unknown |
| Care self-selection | INF-0008 | OPEN | unresolvable cross-sectionally |

## Robustness-tested claims (the only ones with a dedicated check)

- DD-02 suite (bin sensitivity, per-bin n, months cross-check, mass points) - applied to the unconditional eqpdays step; note DD-53 supersedes its interpretation
- DD-38 split-half/wide-z - sensitivity checks only, not validation (corrected wording in synthesis)
- DD-49 reproducibility audit - 48/48 at run time; extended to 52/52 (DD-50/51/52/53) on 3 Nov
- DD-53 exact-month common-support reconciliation + independent audit reproduction (docs/audit/)
