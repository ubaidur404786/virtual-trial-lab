# Plan: `version1_DU_trial_analysis.ipynb`

Goal: one notebook that (1) keeps the order of the old report, (2) answers all 11 requests in Zaineb Garcia's email
of 22 Nov, and (3) can be read by a beginner from top to bottom.

## How every topic is written (the same pattern everywhere)

```
## Topic title
What is the question?              -> 1-3 plain sentences
Explanation                        -> the idea, with an analogy
[Paper screenshot]                 -> only where the paper says something we compare with
Code + figure                      -> short cells, numbers printed BEFORE the picture
Comment                            -> what the number means, in plain words
> Extra details (dummy example)    -> tiny hand calculation, ASCII flow input -> calculation -> output,
                                      sometimes a small Python figure
```

## Folder

```
prepare_notebook/
  PLAN_version1.md                   <- this file
  version1_DU_trial_analysis.ipynb   <- the new notebook (reads the CSV files from the folder above)
  paper_figures/                     <- crops of the SEDUCE paper (CC BY-NC 4.0, cited under each image)
```

## Section map (old order kept; NEW = added for the email)

| # | Section | Email item | What is new |
|---|---|---|---|
| 0 | Title, "what changed in version 1", how to read | all | map of the 11 requests -> sections |
| 1 | About the study: **A = sildenafil 20 mg t.i.d., B = concomitant bosentan** | **1** | paper screenshots (title/abstract, bosentan rule), dictionary vs paper check computed from the CSVs, glossary (vasospasm = Raynaud, subtype = diffuse/limited SSc ...), why the combination is plausible |
| 2 | Libraries + the 8 testing steps | - | unchanged idea, shorter |
| 3 | Load data, check table links | - | unchanged |
| 4 | Missing values | - | unchanged |
| 5 | Patients, ulcers, visits | - | wording |
| 6 | Baseline: sildenafil vs placebo | 1 | paper Table 1 screenshot, compare a few rows |
| 7 | Primary analysis: KM + Cox | 1, 2 | wording; adjusted model (DU count) like the paper; paper Figure 2 screenshot; extra: Cox partial likelihood by hand |
| 8 | Secondary analyses | 1, 2 | wording; number of DUs per patient at W8/W12 (Poisson, like paper Table 3) -> also needed for item 10 |
| 9 | H: is sildenafil better with bosentan? | 1, 2 | wording; bosentan subgroup **adjusted for severity** like the paper (their p went 0.08 -> 0.41); extra: why "two p-values" is not a test |
| 10 | **NEW: Our results vs the paper** | **2** | side-by-side table (primary HR, bosentan subgroup, placebo healing W4/W8/W12, dropouts), why numbers differ, why synthetic data cannot give clinical conclusions |
| 11 | **NEW: Limitations the paper admits** | **3** | screenshots + plain-words list + what the paper does not say |
| 12 | Part 3: the virtual-trial generator (rebuilt) | 4-11 | fast Cox tool checked against lifelines; generator v2 returns `last` per ulcer and has switches (hazard shape, dropout, frailty, confounding, new ulcers); calibration + S1/S2 |
| 13 | **B4: S3 with 2,000 null trials** | **4** | Monte-Carlo SE, Wilson CI, p-value histogram; is 8% real or noise? why? |
| 14 | **B5: power table** | **5** | grid: interaction HR {1, 1.5, 2, 2.45, 3} x n {83, 120, 200, 300, 400, 600}; table + curves + hand check (Schoenfeld) |
| 15 | **B6: S4 fixed** | **6** | direct check "no healing after the last visit" on real, null, calibrated data; a deliberately broken generator to prove the check can fail; censoring pattern real vs virtual |
| 16 | **C7: four-cell scenarios** | **7** | healing % per cell from published values (SEDUCE 66% placebo, RAPIDS-1 ~30%, RAPIDS-2: bosentan no healing effect), % -> hazard by hand, power per scenario |
| 17 | **C8: confounding by indication** | **8** | sicker patients take B more, true interaction = 1 -> false-alarm rate; then severity modifies sildenafil effect; then adjust for severity |
| 18 | **C9: winner's curse** | **9** | true interaction 1.5, 5,000 trials; observed HR when p in [0.05, 0.10] and p < 0.05; exaggeration ratio; our 2.45 sits in that window |
| 19 | **C10: design comparison** | **10** | standard vs randomise within B strata vs enrich B to 50% vs patient-level count endpoint (ulcers at W12); smallest n for 80% power |
| 20 | **C11: robustness** | **11** | non-constant hazard, treatment-related/informative dropout, stronger frailty: type I and power; do conclusions hold? |
| 21 | Circularity warning | - | kept |
| 22 | **Final analysis: the answer to the problem** | all | problem -> what we found -> what it means -> what to do next; interview one-liners |
| 23 | Summary table, references, AI use | - | new references (paper, Korn 2004, RAPIDS-2, Gelman & Carlin 2014, Brookes 2004, Schoenfeld 1983, Lin 1994) |

## Technical choices

- Same seed `SEED = 2026` everywhere; every simulated rate is printed with its Monte-Carlo SE.
- The simulations need about 60,000 Cox fits. `lifelines` takes ~0.1 s per fit, too slow. I write a small numpy
  Cox fit (Efron ties + the same robust SE as lifelines) and **prove it gives the same numbers** as lifelines
  on the real data and on random virtual trials before using it.
- Effect sizes in Part B/C are given on the **scale the Cox model sees** (marginal HR) and converted to the
  generator scale with the calibration factor (attenuation by frailty, explained in section 12).
- Real data are never mixed with virtual patients for inference (circularity).
- The web app is not changed in this step (wording update can follow once the notebook is final).
