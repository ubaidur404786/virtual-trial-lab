# Assessment: Generative AI for clinical research

## Context
You receive a synthetic dataset (`patients.csv`, `ulcers.csv`, `visits.csv`, see `data_dictionary.md`)
mimicking a randomised, double-blind, placebo-controlled, 12-week trial. Treatment A (oral, three times daily)
was compared with placebo for the healing of ischaemic digital ulcers (DUs) in 83 patients with a chronic
systemic autoimmune vasculopathy. The primary endpoint was the time to healing of each DU. Ulcers were assessed
at weeks 0, 4, 8 and 12. Randomisation was stratified by centre and by baseline DU count (<3 / >=3).

You may use any tools you like, including LLMs, provided you document how you used them (prompts, versions) and
you verify every number yourself.

## Hypothesis to investigate
> **H**: The effect of Treatment A on DU healing is larger in patients who also receive background therapy B
> (`background_therapy_B = 1`) than in those who do not (a possible benefit of the combination).

The trial was not designed to test H: the subgroup receiving therapy B is small, and the subgroup analysis
was exploratory.

## Tasks
**Part 1 - Understand and analyse the data .**
Summarise the design and the data, check data quality and structure, and perform the primary analysis
(time to healing of each DU, Treatment A vs placebo), plus two secondary analyses of your choice. State which
analysis choices you had to make (clustering of ulcers within patients, censoring, ties, missing visits, population)
and justify them.

**Part 2 - Explore H .**
Using the real analysis tools you consider appropriate, describe what the data say about H (estimate, uncertainty,
test of interaction) and how reliable that is.

**Part 3 - Generative AI approach to H .**
Propose and apply a Generative AI-based approach to investigate H further (for example generation of virtual patients,
in silico trial or power simulation, counterfactual or augmented data, LLM-assisted analysis). Your proposal must cover:
1. the exact question the generative model helps to answer, and what it cannot answer;
2. data requirements (what additional real data would be needed, and the access/ethical constraints);
3. the choice of model and why it suits ~83 patients, clustered ulcers and interval-censored times,
   including the alternatives you rejected;
4. risks and limitations (bias, small sample, implausible patients, circularity);
5. success criteria defined in advance, and what you conclude from your own results.

## Deliverables
A notebook (reproducible, with fixed seeds), with results displayed.

## What we look at
Correctness and critical reading of the data; quality and reproducibility of the code; honesty about what synthetic
or augmented data can and cannot prove; relevance and feasibility of the proposed approach; clarity.
