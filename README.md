# DU trial assessment: sildenafil vs placebo, and the sildenafil x bosentan question

**Interactive app (Virtual Trial Lab), live:** https://ubaidur404786.github.io/virtual-trial-lab-app/
Play with the whole analysis as one pipeline, from the data to the decision, before reading the notebooks. Offline copy: `Virtual_Trial_Lab.html` (one file, opens in any browser). Source: https://github.com/ubaidur404786/virtual-trial-lab-app (published from `web_app/`).

## Notebooks
| Notebook | What it is |
|---|---|
| [`Ubaid_DU_followup_answers.ipynb`](Ubaid_DU_followup_answers.ipynb) | **Latest:** answers the 11 follow-up review requests (A1-A3, B4-B6, C7-C11). HTML copy: `Ubaid_DU_followup_answers.html` |
| [`Ubaid_DU_trail_analysis.ipynb`](Ubaid_DU_trail_analysis.ipynb) | the first submitted report (Parts 1-3) |
| [`Ubaid_DU_trail_analysis v2.ipynb`](Ubaid_DU_trail_analysis%20v2.ipynb) | version 2 of the report. HTML copy: `Ubaid_DU_trail_analysis v2.html` |
| `DU_trial_analysis.ipynb` | my earlier working notebook |

## Dataset (synthetic, as provided)
| File | Content |
|---|---|
| [`patients.csv`](patients.csv) | one row per patient (83): arm (A = sildenafil or placebo), background therapy B (bosentan), baseline and week-12 measures |
| [`ulcers.csv`](ulcers.csv) | one row per digital ulcer, linked to its patient: healed or not, and at which visit (time to healing) |
| [`visits.csv`](visits.csv) | one row per patient per visit (weeks 0, 4, 8, 12): number of active ulcers |
| [`data_dictionary.md`](data_dictionary.md) | the meaning of every column |
| [`task_brief.md`](task_brief.md) | the assessment brief |

Figures used by the notebooks: `followup_figures/`, `version2_figures/`, `images/`. Scripts that build and check the notebooks: `prepare_notebook/`.

## 1. Set up the environment (choose ONE option)

**Option A: the ready-made virtual environment (already created in `.venv`)**
```bash
.venv\Scripts\activate
jupyter lab
```
In Jupyter, choose the kernel **"Python (du-trial)"**.

**Option B: recreate it yourself with pip**
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name du-trial --display-name "Python (du-trial)"
```

**Option C: conda (Anaconda)**
```bash
conda env create -f environment.yml
conda activate du-trial
python -m ipykernel install --user --name du-trial --display-name "Python (du-trial)"
```

## 2. Run the notebook from top to bottom
```bash
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=3600 DU_trial_analysis.ipynb
```
A full run takes about 20 minutes on a laptop, mostly the 1,000-sample bootstrap and the 3,000 virtual trials in Part 3. The seed is fixed (`SEED = 2026`), so every run gives the same numbers.

## 3. The live app (Virtual Trial Lab)
```bash
.venv\Scripts\activate
streamlit run app/app.py
```
It opens at http://localhost:8501. To get a public link, deploy the `app/` folder for free on Streamlit Community Cloud (share.streamlit.io): main file `app/app.py`, with requirements in `app/requirements.txt`.
The app needs `app/generator_params.json`, which the notebook writes (copy it into `app/`).

## 3b. The animated tutorial (web app, React)
To update the live app after changing `web_app/`: commit here, then `git subtree push --prefix web_app https://github.com/ubaidur404786/virtual-trial-lab-app.git main`. GitHub Actions rebuilds and redeploys it.

`Virtual_Trial_Lab.html` is ready to open. To change and rebuild it:
```bash
cd web_app
npm install
npm run dev      # live preview at http://localhost:5173
npm run build    # writes dist/index.html (copy it to ../Virtual_Trial_Lab.html)
node test_stats.mjs   # checks the JS Cox model against the notebook numbers
```
Its data come from `python web_app/export_real_data.py` (the 3 CSV files) and from `python web_app/export_version1_results.py`, which re-runs the code of `prepare_notebook/version1_DU_trial_analysis.ipynb` (`web_app/src/data/sim_results.json`). In the app, A = sildenafil and B = bosentan (hover a drug name).

## 4. Concept diagrams (for your own study)
`diagrams/*.excalidraw`: open them at https://excalidraw.com (menu → Open, or drag a file onto the canvas). To regenerate them: `python diagrams/make_diagrams.py`.

## Files
| File | What it is |
|---|---|
| `patients.csv`, `ulcers.csv`, `visits.csv`, `data_dictionary.md` | trial data (synthetic), as provided |
| `task_brief.md` | the assessment brief (with the 4 files above, the only material provided) |
| `Ubaid_DU_trail_analysis.ipynb` | the assessment report notebook |
| `Virtual_Trial_Lab.html` | animated, playable tutorial of the whole analysis (built from `web_app/`) |
| `web_app/` | source of the tutorial (React + Vite); `src/lib/stats.js` holds the generator, Kaplan-Meier and Cox code |
| `DU_trial_analysis.ipynb` | my earlier working notebook |
| `requirements.txt` / `environment.yml` | exact package versions |
| `Helping Guide/` | my own study notes on z-, t-tests and p-values (not part of the assessment material) |
