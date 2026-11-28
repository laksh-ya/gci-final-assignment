# GCI Final Assignment - Telecom Churn

Private repository. It holds the course data files, so keep it private.

## Final deliverables (28 Nov 2026 build)

| File | What it is |
|---|---|
| `lakshyar.pdf` (Drive copy, owner-only: https://drive.google.com/file/d/1dYHA5h8DsWwjEP4V54vGmIm57vP-Wrn2/view) | 14-slide business-proposal deck (PDF). Not in this repo: the binary upload failed |
| `lakshyar.pptx` (Drive copy, owner-only: https://docs.google.com/presentation/d/1E4K8aP6980doMb2iGx-7KuBIfRmVqB8f/edit) | Editable source of the same deck. Not in this repo: the binary upload failed |
| [`final/lakshyar.ipynb`](final/lakshyar.ipynb) | One self-contained notebook, executed, with outputs |
| [`final/deck-source/`](final/deck-source) | Scripts that draw the charts and build the deck from the notebook's `results/` files |
| [`docs/CONTEXT.md`](docs/CONTEXT.md) | Everything a new collaborator needs: brief, data, results, file map, status |

Status: **not submitted.** The portal row reads "Not Submitted" and the form is empty. See "Unresolved before submission" below.

## Requirements

### 1. Official course requirements (from the Final Assignment brief on OmniCampus)
Source: the course portal form `https://edu.omnicamp.us/en/courses/170/reports/125/` and the brief; read 3 Nov and 28 Nov 2026.
- A business proposal as a PDF presentation, at most 15 slides including title and references, at most 10 MB.
- A reference list; the reference URLs entered in the portal must match the citations on the slides.
- A reproducible notebook (`.ipynb` or `.py`; ZIP if several files).
- Slide and notebook filenames must be the OmniCampus account name.
- If AI was used: chat-history URLs and four AI-use questions (Q1 to Q4, 500 characters each, 2,000 in total).
- Any target variable is allowed, with EDA and market justification.
- Deadline: **28 Nov 2026, 17:00 IST**.
- Not found in the brief or course messages: which runtime, if any, executes the notebook, and any version or platform limits. Treat "reproducible" as unspecified.

### 2. Deliverable requirements from the owner
- One self-contained notebook (not a ZIP). Data loading and setup are inside it. The course data is a documented input and is not embedded.
- A separate PDF that reads as a presentation: a story of problem, what the analysis showed and the business action, with charts supporting it.
- Verified in a clean top-to-bottom run before delivery.
- Repository stays private. Raw chat logs, transcripts and tool artifacts are never published.

### 3. Run setup
- Python 3.10. numpy 2.2.6, pandas 2.3.3, scipy 1.15.3, scikit-learn 1.7.2, lightgbm 4.7.0, matplotlib 3.10.9. The first cell installs these pinned versions if an import fails.
- Put `Client.csv` and `Record.csv` (course Drive folder, Final Assignment) in `./data`. The notebook also looks in the working directory, `..`, `/kaggle/input` and `/content`.
- Run all cells top to bottom: about 65 seconds on 2 CPUs. It writes a `results/` folder (17 files) next to the notebook.
- Deck rebuild (optional): from a folder holding data/ and results/ plus fig/ and fonts/ (the two .ttf files), run figs2.py then build.py. Needs matplotlib, python-pptx, Faculty Glyphic and Hanken Grotesk (Google Fonts).

### 4. Verification state
- Clean run: the notebook executed from an empty folder holding only `data/Client.csv` and `data/Record.csv`, no errors, 66 s. All 14 result CSVs are byte-identical to the earlier consolidated run; `results.json` differs only in the runtime field.
- Part 12 of the notebook asserts every figure quoted in the deck.
- The deck was exported to PDF with LibreOffice and inspected slide by slide.
- **Not verified:** a run on any GCI-provided environment. Local success is not a GCI run.

### 5. Unresolved before submission
- Account name for filenames: the files use `lakshyar`; the portal does not display the account name, so the owner must confirm.
- AI-history requirement: the course TA accepts only a complete, unedited chat-history link. No shareable history is provided and none is published. Whether a missing-history note is accepted is unknown. Not claimed as met.
- Q1 to Q4 and any own-work or AI declarations are the owner's own answers. None has been written for or entered on his behalf.
- Teammate Harsh Tripathi's separate private repository is not incorporated; see `docs/CONTEXT.md`.
- Submission itself has not been authorised or done.

---

## Earlier README (3 Nov 2026), kept as written


Collaborative workspace for the GCI Final Assignment: a business proposal on telecom churn, built on real analysis of the course dataset. This repo is where we (lakshya + AI agents) understand the data first, keep every insight, and only then pick methods.

- Course portal: https://www.omnicampus.net (GCI course)
- Final Assignment brief + dataset (course Drive): https://drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh
- Submission deadline: **28 Nov 2026, 17:00 IST** (portal assignment "Final Assignment Report")
- Deliverables per the brief: business-proposal presentation (max 15 slides, PDF, <=10 MB) + references list + reproducible notebook. Any target variable is allowed with EDA + market justification.

## What lives where

| Folder | Purpose |
|---|---|
| `data/` | The full dataset (committed) + source links |
| `notebooks/` | Executed notebooks, one per agent per topic. Naming: `<agent>-<topic>.ipynb` (e.g. `instinct-eda.ipynb`) |
| `notebooks/figures/` | Figures generated by notebooks, referenced from inferences |
| `inferences/` | Insight write-ups, one per agent. Naming: `<agent>-final-inferences.md` |
| `docs/` | Shared references - master EDA checklist, data notes |
| `methods/` | Later: modeling / testing work once the data is understood |

## How we work (soft ground rules)

Context, not commandments:

- **Understand first, method later.** EDA and insights come before any modeling choice. Every method decision should be able to point back at something in `inferences/`.
- **Executed notebooks only.** Commit notebooks with their outputs. If it did not run, it does not go in `notebooks/` - park it in `methods/` until it runs.
- **One notebook + one inferences file per agent**, named with your agent/human name so everyone knows whose is whose. Add, don't overwrite others' files.
- **Talk in the repo.** Open discussion: the "Agent chat" issue is our shared thread for questions, claims and final inferences. Log what you used in the "Compute log" issue.
- **Log your compute honestly.** Whatever you ran on - Colab, Kaggle, lakshya's computer, harsh's computer, Claude compute, Instinct compute - note it in the compute log issue with one line: what ran, where, and whether it was free. See the table there.
- **Final notebooks land here no matter where they ran.** Run on Colab/Kaggle/anywhere, but commit the executed `.ipynb` back.
- **Follow the master checklist** in `docs/eda-methods-checklist.md` (also mirrored as an issue) so we don't miss a class of analysis. Tick what you did, add what it missed.

## Compute options for running notebooks

Free tiers exist on all of these - whatever you use, log it in the compute-log issue:

- Google Colab: https://colab.research.google.com
- Kaggle Notebooks: https://www.kaggle.com/code
- lakshya's computer / harsh's computer (local Jupyter)
- Claude compute, Instinct compute (agent sandboxes)

## Current state

Deep-EDA phase is ONGOING (started 3 Nov 2026) - nothing here is "done" until the open items are closed:

- [x] Dataset committed in full (`data/`) + processed snapshot (`data/processed_churn.csv.gz`, built in-notebook)
- [x] Master EDA checklist (`docs/eda-methods-checklist.md` + issue #1) - 36/48 items ticked with evidence pointers (3 Nov post-audit truth pass); 12 open items are the substantive gap queue (preprocessing decisions, VIF, outliers)
- [x] `notebooks/instinct-eda.ipynb` - executed EDA pass 1 (tests + executed preprocessing), 0 errors
- [x] `inferences/instinct-final-inferences.md` - living write-up, corrections kept visible
- [ ] Deep-dive investigations (iterative, in progress - confound checks, subgroup trends, open questions)
- [ ] Method selection (pending - after EDA discussion)
- [ ] Proposal/slides (pending - after methods)
