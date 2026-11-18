# Data dictionary

All data are **synthetic**. They were generated to resemble a randomised, double-blind, placebo-controlled,
12-week trial of an oral drug ("Treatment A", fixed dose, three times daily) versus matching placebo
in patients with a chronic systemic autoimmune vasculopathy and at least one active ischaemic digital ulcer (DU).

Three linked tables (key: `patient_id`).

## patients.csv (83 rows, one per patient, intention-to-treat population)
| Variable | Description |
|---|---|
| patient_id, centre_id | Patient and centre identifiers (25 centres) |
| treatment | `A` or `Placebo` (1:1 randomisation, stratified by centre and DU count) |
| stratum_du_ge3 | 1 if baseline DU count >= 3 (stratification factor) |
| baseline_du_count | Number of active DUs at week 0 (>= 1) |
| enrolment_season | `cold` (1 Sep - 30 Mar) or `warm` (1 Apr - 31 Aug) |
| age_years, sex | Demographics |
| disease_subtype | `Subtype 1/2/3`, from most to least extensive skin involvement |
| years_since_first_non_vasospasm_symptom | Disease duration (years) |
| skin_score_0_51 | Skin thickness score (0-51) |
| antibody_1_pos, antibody_2_pos | Autoantibody status (1 = positive) |
| history_renal_event, pulm_hypertension | History flags |
| lung_fibrosis | `none`, `limited` (<20% extent), `extensive` (>20%) |
| current_smoker, occupational_cold_exposure, vasoconstrictive_drug | Risk factor flags |
| years_since_first_du, previous_du_episodes, du_count_prior_12m | DU history |
| prior_* | Previous procedures (digital / wrist / cervical sympathectomy, surgical amputation, auto-amputation), flags |
| prior_iv_prostanoid | Previous intravenous prostanoid therapy |
| calcium_channel_blocker | Concomitant calcium channel blocker |
| background_therapy_B | Concomitant oral background therapy B at randomisation (stable dose for >= 1 month) |
| pain_vas_prev_week_w0 | Pain (0-100 VAS) over the week before entry |
| pain_vas_w0/w12, haq_w0/w12, cochin_w0/w12, vasospasm_vas_w0/w12 | Pain VAS (0-100), disability index (0-3), hand function score (0-90), vasospasm severity VAS (0-100) at week 0 and 12. W12 missing if not assessed. |
| discontinued_treatment, discontinuation_reason | Early study-drug discontinuation (adverse events listed) |
| last_assessed_week | Last visit with an assessment (4, 8 or 12). Ulcer data after this week are unobserved. |
| assessed_w12 | 1 if assessed at week 12 |
| per_protocol | 1 if compliance >= 66% (per-protocol population) |
| complete_healing_w12 | 1 if all baseline DUs were healed at W12 (assessed patients only) |
| any_new_du_w8_or_w12 | 1 if a new DU (not present at baseline) was active at W8 or W12 (assessed patients only) |
| no_du_w12 | 1 if no active DU at W12 (assessed patients only) |

## ulcers.csv (192 rows, one per baseline DU)
| Variable | Description |
|---|---|
| du_id, patient_id | Ulcer and patient identifiers. Ulcers of the same patient are not independent. |
| largest_diameter_mm | Largest diameter at week 0 |
| duration_days_patient_estimate | Duration before entry (patient's estimate, days) |
| event_healed | 1 if complete re-epithelialisation was observed by the last assessed visit |
| healing_visit_week | First visit (4, 8 or 12) at which the DU was observed healed |
| time_weeks | Time to healing (event) or last assessed week (censored) |
| healed_by_w4/w8/w12 | Cumulative healing indicators |

Important: healing can only be observed **at visits** (weeks 4, 8, 12), so times are coarse and heavily tied.
This table contains baseline DUs only; new ulcers are summarised in `visits.csv`.

## visits.csv (332 rows: 83 patients x visits 0, 4, 8, 12)
| Variable | Description |
|---|---|
| visit_week, assessed | Visit week and whether the patient was assessed |
| active_baseline_du | Active DUs that were present at baseline |
| active_new_du | Active DUs that were not present at baseline |
| active_total_du | Sum of the two (missing if not assessed) |
| active_total_du_locf | Same, last observation carried forward for missed visits (used for the ITT counts per patient) |
