# Plan: Virtual Trial Lab, version 2 (the app as one pipeline)

## 1. What I change, and what I keep

| Keep (already works) | Change |
|---|---|
| The React app in `web_app/` (live on GitHub Pages, animated with framer-motion, 18 chapters) | The order: one clear **pipeline** from the data to the decision |
| `src/lib/stats.js`: Cox, Kaplan-Meier and the generator in the browser, already equal to lifelines (`node test_stats.mjs`) | A **"Read in detail" side panel** on every chapter, written like `explanation.md` |
| The interactive charts and the "What we know so far" list | **Python figures** in the side panel (dummy example first, then the real data) |
| The paper crops | Every chapter shows its **chain**: data → formula → output → what it means → next step |
| | The numbers come from the **submitted notebook** `Ubaid_DU_followup_answers.ipynb`, checked by a script |
| | **"Use your own data"**: upload new CSV files and the first stages run again on them |

The Streamlit `app/` stays as it is. I only update the React app, because it is the live one and the animated one.

## 2. The screen (3 columns)

```
┌──────────────┬───────────────────────────────────┬──────────────────────┐
│ PIPELINE     │  CHAPTER (play with it)           │  READ IN DETAIL      │
│              │                                   │  (opens/closes)      │
│ 1 Data    ✓  │  Question:  "Is the 8% real?"     │  Step 1  the table   │
│ 2 Question ✓ │                                   │  Step 2  the formula │
│ 3 Real test ●│  [ animated chart + sliders ]     │  Step 3  the output  │
│ 4 Paper      │                                   │  Step 4  what it     │
│ 5 Trust      │  chain strip:                     │          means       │
│ 6 Power      │  DATA → FORMULA → OUTPUT → MEANING│  [python figure]     │
│ 7 Explore H  │                                   │  [paper crop]        │
│ 8 Decision   │  [ Show the answer ]              │  "More: notebook     │
│              │                                   │   Task 4"            │
│ Evidence     │                                   │                      │
│ board  ▮▮▮▯  │                                   │                      │
└──────────────┴───────────────────────────────────┴──────────────────────┘
```

- **Left:** the 8 pipeline stages, each with its chapters. Below it the **evidence board**: every answer you reveal adds one piece of evidence ("for H", "against H", "neutral") and a small bar fills up toward the decision.
- **Middle:** the chapter you play with (as now).
- **Right:** the detail panel. Closed by default so the screen stays clean; one button opens it. On a phone it becomes a sheet from the bottom.

## 3. The pipeline (8 stages, 18 chapters, same tags as the email)

| Stage | Chapters | Formula / method | Output | What it tells us → next stage |
|---|---|---|---|---|
| **1 Data** | Files and links · Censoring | join by `patient_id`; 1 row = 1 ulcer | 83 patients, 192 ulcers, 55 censored | we need a survival model, not a count |
| **2 Question** | A1: what A and B are | H: does A work better with B? | A = sildenafil, B = bosentan | the test must look at A × B |
| **3 Real test** | Kaplan-Meier · Cox · Interaction · 8 steps of a test | Cox: `hazard = base × exp(b1·A + b2·B + b3·A×B)` | HR 1.42 (p 0.18); interaction 2.45 (p 0.08) | a hint, not proof → is it noise or too few patients? |
| **4 Paper** | A2 match · A3 limits | compare tables | same counts, same direction; paper is underpowered | the real trial cannot answer H → build virtual trials |
| **5 Trust** | Generator · B4 (8% false alarms) · B6 (S4 fixed) | 2,000 trials with no H; Wilson CI | 8.25% (CI 7.1 to 9.5) | the test is a bit too optimistic; we know by how much |
| **6 Power** | B5 power table | Schoenfeld + simulation | 83 patients: 54% power at 2.45, 38% at 2.0; 80% needs ~171 to 278 (more than 600 at 1.5) | 83 patients were never enough |
| **7 Explore H** | C7 % healed · C8 confounding · C9 winner's curse · C10 designs · C11 robustness | simulation of each case | 2.45 is probably too high; best design 50% bosentan, ~250 patients | the direction holds in every check |
| **8 Decision** | Circularity · Final answer | — | "not enough evidence; a new trial needs ~250 to 300 patients, half on bosentan" | the end |

Every number in this table is checked against the notebook before I build (section 6).

## 4. The "Read in detail" panel (the same style as explanation.md)

Each chapter's panel has the same 4 steps, in simple English:

1. **The table**: a small dummy table first (6 rows), then the real one, with the column names of the CSV files.
2. **The formula**: one line, then the same line with the numbers filled in (for example `13.31 / 6.85 = 1.94`).
3. **The output**: what Python prints (for example the `cph.summary` table) and which number to look at.
4. **What it means**: 2 or 3 lines, and which chapter it feeds next (a link).

Plus one Python figure, the paper crop if the paper says something about it, and "More: notebook, Task N".

The text comes from what I already wrote and checked: `explanation.md` (hypothesis tests, Cox chain) and the follow-up notebook (Tasks 1 to 11). No new ideas.

## 5. Python figures (saved as files, then shown in the app)

One script `web_app/figures/make_app_figures.py` makes all the figures with matplotlib, from the 3 CSV files and the notebook's results, and saves them in `web_app/src/assets/explain/`:

| Figure | Stage |
|---|---|
| dummy 6-row table → real table (1 row = 1 ulcer) | 1 |
| censoring: which ulcers we stop watching | 1 |
| the 4 groups (A × B) and their healing curves | 3 |
| b1, b2, b3 → the 4 hazard ratios (grid) | 3 |
| from b3 to the p-value (normal curve) | 3 |
| null trials: histogram of p-values, 8.25% below 0.05 | 5 |
| power curve vs number of patients | 6 |
| winner's curse: true HR vs what 83-patient trials report | 7 |
| design comparison (patients for 80% power) | 7 |
| the whole pipeline as one picture (the cover of the panel) | 8 |

The figures in `explanations/hypothesis_testing/` (fig13 to fig16) are reused when they fit. Same colours as the app, readable in light and dark mode.

## 6. Same numbers as the notebook

- A new export script reads the results from the **executed** `Ubaid_DU_followup_answers.ipynb` (its outputs, nothing is re-run) and writes `src/data/sim_results.json`.
- A check script compares every number the app shows with the notebook (like `check_followup.py`).
- The footer links to the follow-up notebook instead of the old one.

## 7. "Use your own data" (for more data in the future)

- A chapter where you drop new `patients.csv`, `ulcers.csv`, `visits.csv` (same columns as `data_dictionary.md`).
- The app checks the columns and tells you clearly what is missing.
- **Runs again in the browser on the new data:** stages 1 to 3 (counts, censoring, Kaplan-Meier, Cox, interaction) and a quick power check (a few hundred virtual trials made from the new data).
- **Not run again:** the big simulations of stages 5 to 7 (110,000 Cox fits take minutes). The app says so and points to the notebook, which works on new files without changes.
- Nothing is uploaded anywhere: the files stay in the browser.

## 8. Animation and ease of use

- The pipeline lights up stage by stage; the chain strip animates data → formula → output → meaning.
- Numbers count up, formulas fill in step by step, charts draw in.
- A guided tour (already there) now walks the pipeline and opens the detail panel at the right step.
- Hover a word (hazard, censored, power, p-value) to see a 1-line meaning.
- The app respects "reduce motion", works on a phone (16 px sides, no sideways scroll), and in dark mode.

## 9. Checking at the end

1. `node test_stats.mjs`: the browser Cox still equals lifelines.
2. The number check script: app = notebook.
3. `npm run build`, then open it in the browser pane: every chapter, the detail panel, the upload with the real files (it must give the same numbers as stage 3), light/dark, phone width, no console errors.
4. Copy `dist/index.html` to `Virtual_Trial_Lab.html`. I push to GitHub Pages only when you say so.

## 10. Time (deadline Thu 3 Dec, 13:00)

| Phase | What | Time |
|---|---|---|
| 1 | figures script + numbers from the notebook + check script | ~1.5 h |
| 2 | new layout: pipeline, chain strip, detail panel, evidence board | ~2.5 h |
| 3 | detail text for the 18 chapters | ~2 h |
| 4 | "Use your own data" | ~1.5 h |
| 5 | checks and build | ~1 h |

If time is short, phase 4 can come after the deadline: the app is complete without it.
