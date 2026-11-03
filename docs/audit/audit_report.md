# Independent audit: laksh-ya/gci-final-assignment (3 Nov 2026, 20:00-20:06 IST)

Read-only. No repo changes. Script: independent_recompute.py; full output: recompute_output.txt.
Source hashes: Record.csv 5bd563bb77b357920832510b78d6842060d928cb5de8c0aaf79aa2a647e2271a; Client.csv 264a58512dc857fff29e11ef43fd53bc4407be23aac9dcc2c0df23536c800778. Merged 100,000 x 100, churn 0.49562.

## Conventions tested
eqpdays bins left-closed [a,a+w); ovrmou quartiles on ovrmou>0; care = custcare_Mean>0; zone = months 6-12 and eqpdays 300-400 inclusive; avg6 block = avg6mou missing.

## A. Descriptive: reproduced exactly
avg6 block (n=2,839; churn 0.4023; m6 1,295/0.3838, m7 1,298/0.3767, m8+ 246/0.6341, m12-48 158/0.6582); months min 6; avg6 missing 100% at m6, 26.07% at m7; zone n=12,135 churn 0.6309; change-missing 891/0.7609; webcap-missing 10,189/0.5915; hnd_price-missing 847/0.3672; eqpdays [270,300) 0.371 -> [300,330) 0.597; overage quartiles 0.473/0.488/0.507/0.526, share-of-bill sextiles 0.460-0.552, low-rev+top-overage 1,892/0.6031; care-by-tenure reversal at 6-9 months (0.325 vs 0.310); split-half stable across my seeds.

## B. Descriptive finding not in repo: eqpdays step is largely tenure composition
- 0 rows with months<=9 and eqpdays>=300. Share with eqpdays>=300: m10 34.8%, m11 76.1%, m12 75.0%.
- Within eqpdays<300: churn m9 0.288, m10 0.332, m11 0.645 (n=1,920). Within eqpdays>=300: m10 0.535, m11 0.653.
- Tenure>=24, 20-day bins: 280 0.433, 300 0.439, 320 0.529, 340 0.500, 360 0.467 (step ~+0.09, fades). Tenure 13-23: smooth slope.
- Coarse tenure-band stratification overstates the local effect (far-from-boundary rows dominate).

## C. Hypotheses (not established)
Tenure ~11-month boundary is the sharper one; handset age tracks tenure. No contract field exists, so mechanism is unproven. Window-rule explanation of avg6 missingness remains a hypothesis (pattern fits; no rule in doc).

## D. Quality issues found in repo artifacts
Stale text (data-quality items 1 and 3, INF-0155 "construction artifact", PROCESSED.md); unticked checklist; "validated-finding" label on 113 exploratory rows; vacuous NaN rule_checks in DD-50; 52 dives vs 48 notebooks, DD-52 notebook not found by name.

## E. Gaps worth doing
Rebuild preprocessing snapshot and plan (outliers, scaling, leakage review, VIF); global nonlinear all-column screen (my quick decile-range screen: months .288, eqpdays .237, hnd_price .214, mou_Mean .146, totmrc .131; voice-volume cluster ~.12-.13 is one redundant factor); joint/adjusted view (stratified, or models only with owner OK); provenance check (looks Cell2Cell-like, unverified); canonical findings file with supersession register.

## Caveats
Targeted audit of headline/corrected claims only, not all 157 rows. Decile-range screen is descriptive, not MI, not adjusted.
