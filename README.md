# DU trial assessment: sildenafil vs placebo, and the sildenafil x bosentan question

**Interactive app (Virtual Trial Lab):** https://ubaidur404786.github.io/virtual-trial-lab-app/
The whole analysis as one pipeline, from the data to the decision. You can try it before reading the notebooks.

## Notebooks
| Notebook | What it is |
|---|---|
| [`Ubaid_DU_followup_answers.ipynb`](Ubaid_DU_followup_answers.ipynb) | **Latest:** answers to the 11 follow-up review requests (A1-A3, B4-B6, C7-C11) |
| [`Ubaid_DU_trail_analysis.ipynb`](Ubaid_DU_trail_analysis.ipynb) | the first submitted report (Parts 1-3) |
| [`Ubaid_DU_trail_analysis v2.ipynb`](Ubaid_DU_trail_analysis%20v2.ipynb) | version 2 of the report (its figures are in `version2_figures/`) |

## Dataset (synthetic, as provided)
| File | Content |
|---|---|
| [`patients.csv`](patients.csv) | one row per patient (83): arm (A = sildenafil or placebo), background therapy B (bosentan), baseline and week-12 measures |
| [`ulcers.csv`](ulcers.csv) | one row per digital ulcer, linked to its patient: healed or not, and at which visit (time to healing) |
| [`visits.csv`](visits.csv) | one row per patient per visit (weeks 0, 4, 8, 12): number of active ulcers |
| [`data_dictionary.md`](data_dictionary.md) | the meaning of every column |
| [`task_brief.md`](task_brief.md) | the assessment brief |

## Run the notebooks
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```
Or with conda: `conda env create -f environment.yml`, then `conda activate du-trial`. The seed is fixed (`SEED = 2026`), so every run gives the same numbers.
