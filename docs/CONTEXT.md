# Project context: GCI telecom churn final assignment

Written 28 Nov 2026 for a new collaborator or coding assistant. Facts below come from the course brief, the data, and the notebook run. It contains no chat logs or tool output.

## 1. Brief
GCI World 2026, final assignment: a business proposal on telecom churn from the course data. Deliverables, limits and deadline are in `README.md`, section Requirements. Course portal form: https://edu.omnicamp.us/en/courses/170/reports/125/. Brief and data folder: https://drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh

## 2. Data
- `Client.csv` and `Record.csv`, joined 1:1 on `Customer_ID`: 100,000 customers, 100 columns, 342,969 missing cells, target `churn`, 49.56% positive.
- The positive rate is a balanced-sample construct. Real operators report about 1% monthly churn (T-Mobile US postpaid phone churn 0.93% FY2025).
- The data is consistent with the Duke/Teradata churn data family (Lemmens and Croux 2006: churn measured days 31 to 60 after sampling, about 1.8% monthly). Identity of this exact file, and the dates of the features, are not verified.
- `data/` in this repository holds the course files committed on 3 Nov. The repository must stay private.

## 3. Analysis and results (all from `final/lakshyar.ipynb`)
- Features: customer ID, demographic, credit and geographic fields excluded from model inputs. A curated feature-availability register is embedded in the notebook.
- Split 60/10/10/20 (train, selection, calibration, test), stratified, seed 20261118. Model chosen on selection AUC only: LightGBM 15 leaves 0.6825, 7 leaves 0.6734, logistic 0.6229. Sigmoid calibration on a separate set. Test used once.
- Test AUC 0.6871, 95% bootstrap interval 0.6795 to 0.6940. Logistic test AUC 0.6205. Brier 0.2229 calibrated, 0.2233 uncalibrated, 0.25 for a constant.
- Top-10% queue (2,000 test customers): 1,556 churned, precision 77.8%, recall 15.7%, lift 1.57. A random 2,000 would hold 991.
- Capture of test churners: top 1,000 = 8.4%, 2,000 = 15.7%, 5,000 = 35.3%, 10,000 = 63.1%.
- Customer-ID-block stress split AUC 0.7125 (ID order is not time). Out-of-fold AUC 0.6809 for the full policy and 0.6205 for the 48-field service-only policy.
- Findings: churn is 56% for handsets older than 300 days against 38 to 44% for newer ones. Within the same tenure (12, 18, 24 months) the newest-handset quartile churns least. Usage falling by more than 120 minutes goes with 54% churn against 47% for rising usage. Top permutation signals: months of service, handset age, change in minutes of use.
- Subgroup screen: top-10% queue share between 7.0% and 12.5% across income, area and ethnicity groups with at least 300 test rows; within-group AUC 0.65 to 0.73.
- Economics are assumptions, not company data: 120 units of six-month contribution per saved customer, 2 units per contact. Break-even retention gain 1.7 points with no incentive, 5.8 points with a 5-unit incentive. Pilot size: 10% to 8% churn needs about 3,213 customers per arm (80% power, two-sided 5%).
- The proposal: target the top 10% by risk, match the offer to the reason (handset or usage), keep a random holdout, scale only on measured uplift. Risk is not treatment response.

## 4. File map
- `lakshyar.pdf`, `lakshyar.pptx`: the deck (14 slides). Not in the repo (binary upload failed); owner-only copies are on Drive, linked in the README. `final/lakshyar.ipynb`: the notebook. `final/deck-source/`: chart and deck scripts.
- `README.md`: requirements and status. This file: context.
- Earlier work from 3 to 22 Nov (`notebooks/`, `inferences/`, `docs/eda-methods-checklist.md`, `qa/`, `slides/` v4 deck, project package files) is retained as history. The v4 to v7 decks and the first consolidated notebook are superseded by `final/`.

## 5. Done and pending
Done: notebook (clean run), deck, README requirements, this document.
Pending: owner review; account-name confirmation; AI-history decision; Q1 to Q4; the submission. See README, section 5.

## 6. Harsh Tripathi's repository
`harshtripathi272/gci-telecom-churn` is a separate private repository with its own research. On 28 Nov it was read (README, supersession notice, experiment ledger, market and provenance notes) for orientation only. Its author marks its economics as invalid, and no licence or reuse permission was seen. None of its code or numbers is used here. Its provenance pointer (Lemmens and Croux 2006) was checked against the paper itself. Not incorporated: its experiment series and any later findings.

## 7. Known limits
Balanced sample; feature timing unknown; same data used for all choices; association, not cause; no run on a GCI environment; usage and handset signals need a randomised pilot before any scale-up.
