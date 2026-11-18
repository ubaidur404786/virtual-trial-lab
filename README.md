# DU trial assessment: Treatment A vs placebo, and the A x B interaction

Main deliverable: **`DU_trial_analysis.ipynb`**. It contains a plain-English explanation before each step, the code, and the results (Parts 0-3).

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

## 4. Concept diagrams (for your own study)
`diagrams/*.excalidraw`: open them at https://excalidraw.com (menu → Open, or drag a file onto the canvas). To regenerate them: `python diagrams/make_diagrams.py`.

## Files
| File | What it is |
|---|---|
| `patients.csv`, `ulcers.csv`, `visits.csv`, `data_dictionary.md` | trial data (synthetic), as provided |
| `task_brief.md` | the assessment brief |
| `DU_trial_analysis.ipynb` | the analysis notebook |
| `requirements.txt` / `environment.yml` | exact package versions |
| `Helping Guide/` | course notes on z-, t-tests and p-values that the explanations follow |
