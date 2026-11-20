GCI full project - corrected analytical draft v4
18 November 2026. AI-assisted analytical DRAFT, not submitted.

Current presentation: slides/lakshyar-draft-v4.pdf and .pptx, 15 slides including references. This corrected successor supersedes earlier drafts. Read docs/source-corrections.txt: the official dictionary DOES define churn 31-60 days after observation, previous-three/six-month averages and percentage-change fields. Actual row dates, arrival cutoffs and sampling mechanism remain unverified. No prediction or score changed because of this source correction.

Contents
- Official Client.csv and Record.csv, source dictionary DOCX and extracted definitions CSV.
- Executed main notebook: reproducible 1:1 join, focused EDA, fixed logistic/LightGBM comparisons, independent selection/calibration splits, fitting-holdout evaluation, uncertainty, ID-block stress, subgroup audits, business scenarios and pilot sizing.
- Executed robustness notebook: 70k original train+selection rows, fixed three-fold model/policy comparison, all fold and capacity outputs. Original test/calibration excluded from this extension.
- Executed prior-sensitivity notebook: hypothetical label-shift weighting of saved fitting-holdout scores, without model refitting or selection. Distinguishes sample from population-weighted capacity.
- Fifth executed numeric-representation notebook: fixed sign-preserving log and percentile-cap sensitivities for the logistic baseline, not new selection.
- Fourth executed stability/missingness notebook, grouped permutation, native/median/indicator-only fixed-fold comparisons and all saved scores.
- Market supplement, feature definition/availability register, pilot protocol, references and numerical/visual QA.

Run from this project root
1. Install requirements.txt in an isolated Python environment. Python 3.10.12 used.
2. python run_project.py regenerates original results/figures; raw files are unchanged.
3. python robustness_extension.py regenerates fixed-fold sensitivity.
4. python prior_sensitivity.py regenerates label-shift scenarios.
5. python stability_missingness.py regenerates missingness and reliance diagnostics.
6. python transformation_sensitivity.py regenerates fixed logistic representation diagnostics.
7. python build_slides.py then python revise_slides.py regenerate the editable corrected v4 deck. Export its PDF in PowerPoint or LibreOffice.
Or execute each notebook with this root as working directory.

Main findings
Original fixed 15-leaf LightGBM fitting-holdout AUC 0.6870906; top-10% captures 15.6966% of observed churners, sample lift 1.5697. Earlier whole-snapshot EDA means this is NOT pristine project-level validation. Sample precision 77.8% is not live risk. New prospective evaluation is needed.

Three-fold original-policy OOF AUC 0.680928 vs service-only 0.620516. This raises the priority of checking feature availability, not proof of leakage or causal value. The raw derived field subs_departed is only uniqsubs minus actvsubs, a household-count gap, not confirmed departure events.

Recommended pilot: verify data timing, consent, costs and margins; randomize service contact vs business-as-usual within risk strata; compare targeting value at equal capacity. Risk is not treatment response. Economic gains are explicitly conditional scenarios, not measured ROI. Future deployment horizon must be agreed separately from the documented training label.

Review and remaining gaps
Student must understand, adapt and review the project before submission; copied AI output is not the student's own work under the course brief. No subjective understanding response or other-tool declaration is invented. A compliant user-facing AI-history reference is unresolved. docs/portal-references-draft.txt matches current slide source tags but is not submission-ready until that gap is resolved.

The original 100-hour/1000-inference depth request remains unfulfilled. Fast CPU execution times are recorded only as job wall time, never as human effort. No paid resources, metered model APIs, third-party training accounts or competition entries were changed.

Privacy and destination
This material remains owner-only in the private package. Historical EDA in https://github.com/laksh-ya/gci-final-assignment is not overwritten. New repository file publication is incomplete after bounded ordinary upload/editor failures; the portable package contains the current analytical work. Final submission remains untouched.
