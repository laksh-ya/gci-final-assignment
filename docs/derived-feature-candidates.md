# Derived feature candidates (3 Nov 2026, consolidated from DD-01..42)

Each entry: construction, validated behavior, evidence. All associations are cross-sectional and descriptive; sampling-robust per DD-38 where headline-level.

## Tier 1 - large, robust, replicated

| feature | construction | behavior | evidence |
| --- | --- | --- | --- |
| equip_window_300_400 | eqpdays in [300,400] | churn 0.592 vs 0.372 pre-300; universal across tenure bands, 8 largest areas, PRIZM segments, new_cell, usage deciles | DD-02/03/29/38/41 |
| tenure_6_12 | months in [6,12] | month-11 population selected (DD-19); zone member | DD-02/19 |
| double_flag_zone | months 6-12 AND eqpdays 300-400 | 0.631 [0.615, 0.647 Bonferroni-500]; excess broadly shared, weak moderators | DD-14/26/38 |
| missing_change_flag | change_mou isna (== change_rev isna) | 0.761, robust across zones/tenure bands except 36m+; cause unknown (not missing avg3 base) | DD-30/31/35/38 |
| missing_webcap_flag | hnd_webcap isna | 0.592 (n=10,189) | DD-36/38 |
| inactive_subscriber_flag | actvsubs < uniqsubs | 0.560 vs 0.485, flat across sub-1 range | DD-40 |
| adverse_flag_score | count of {equip window, tenure 6-12, any overage, change_mou<=-40, low spend, dormant, ...} | monotone gradient; construction-robust; tail cells n<10 unquotable | DD-18/29 |
| ovr_share_bill | ovrrev_Mean / rev_Mean | monotone 0.456 -> 0.562 across deciles | DD-27 |
| spend_low_q | totmrc_Mean bottom quintile | steepens overage/instability gradients; worst cells low-rev + heavy overage 0.59-0.60 | DD-16/27 |

## Tier 2 - moderate, directional

| feature | construction | behavior | evidence |
| --- | --- | --- | --- |
| zero_voice_activity | recv+plcd = 0 | 0.574 (n=8,070) | DD-34/38 |
| zero_peak_usage | peak_vce = 0 | 0.571 vs ~0.48 | DD-33 |
| any_data_usage | comp_dat > 0 | 0.460 vs 0.501 | DD-33/38 |
| handset_count | phones (cap 8) | 0.514 -> 0.42 descending; dampens equipment cliff | DD-39 |
| lor | length of residence | monotone 0.526 -> 0.449 | DD-36 |
| crclscod_first_char | A/B/C/D/E | 0.511/0.522/0.469/0.437/0.399, additive with spend | DD-42 |
| adjrev_share | (totrev-adjrev)/totrev | zone-conditional: low churn outside zone only | DD-37 |
| drop_rate | drop_vce/attempt | mild top-decile rise only | DD-32 |

## Tier 3 - context / controls

- months (tenure), hnd_price, mou_Mean or avgmou (volume factor; family is one factor, |r|<=0.99 - DD-09), change_mou CLIPPED or rank-transformed (tails to +/-31,000% - DD-30), custcare_Mean, area (top-8 + other).

## Explicitly dead / do-not-use

- new_cell (DD-39), income as standalone (DD-36), recv/plcd balance (DD-34), call-quality presence flags (engagement-confounded, DD-32), recv_sms/callfwdv (99%+ zero, DD-25), high-correlation pairs owylis_vce_Mean~mouowylisv_Mean (rho 0.85) and iwylis pair (0.79) - DD-34's 'duplicate' wording corrected in DD-55.
- ethnic: differentials exist (Z 0.397, H 0.508) but it is a sensitive attribute; excluded from candidate targeting features by choice, kept for fairness audit only.

## Leakage/uncertainty flags

- churn label = churn 31-60 days after observation; _Mean windows precede the label per course doc, but window alignment is unverifiable - keep the temporal caveat.
- avg6* has 2,839 NaNs; avg3* complete. totcalls/totmou lifetime - tenure-normalize before use (DD-23: lifetime inverted-U is tenure composition).
