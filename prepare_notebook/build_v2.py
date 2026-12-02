# Build "Ubaid_DU_trail_analysis v2.ipynb" from the backup copy (= version 1 + my first edits).
# Old cells are kept; new cells are inserted next to the old part they belong to and tagged "v2".
# Run from the project folder:  python prepare_notebook/build_v2.py
import json, os, copy

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "prepare_notebook", "v2_before_build_backup.ipynb")
DST = os.path.join(ROOT, "Ubaid_DU_trail_analysis v2.ipynb")
nb = json.load(open(SRC, encoding="utf-8"))
old = nb["cells"]

BOX = '<div style="border: 3px solid #2b8a3e; border-radius: 10px; padding: 14px;">\n\n'
END = "\n\n</div>"
RED = lambda s: f'<span style="color: red;">{s}</span>'


def lines(text):
    t = text.strip("\n").split("\n")
    return [l + "\n" for l in t[:-1]] + [t[-1]]


def md(text, box=True):
    body = BOX + text.strip("\n") + END if box else text.strip("\n")
    return {"cell_type": "markdown", "metadata": {"tags": ["v2"]}, "source": lines(body)}


def code(text):
    return {"cell_type": "code", "metadata": {"tags": ["v2"]}, "execution_count": None, "outputs": [],
            "source": lines(text)}


def task_head(n, part, sentence, anchor=None):
    a = f'<a id="{anchor or f"task-{n}"}"></a>\n\n'
    return (a + f'<h2 style="color: red;">Task {n} (Part {part})</h2>\n\n'
            f'<h3 style="color: red;">{sentence}</h3>\n\n'
            f'<h2 style="color: green;">Comment{n} Start :</h2>\n\n')


def task_end(n):
    return f'\n\n<h2 style="color: green;">Comment{n} End :</h2>'


def cont(n, title):
    return f'<h3 style="color: green;">Task {n}, {title}</h3>\n\n'


def side(*items, width=330):
    """HTML table with 2-3 images side by side. items = (file, caption)."""
    tds = "".join(f'<td width="{100 // len(items)}%" valign="top"><img src="version2_figures/{f}" width="{width}"><br>{c}</td>'
                  for f, c in items)
    return f"<table><tr>{tds}</tr></table>"


def one(f, c, width=360):
    return f'<img src="version2_figures/{f}" width="{width}"><br>{c}'


# ----------------------------------------------------------------------------------------------
# 1. edits of old cells (exact text replacements, only additions in red)
# ----------------------------------------------------------------------------------------------
def replace(i, a, b):
    src = "".join(old[i]["source"])
    assert a in src, (i, a)
    old[i]["source"] = lines(src.replace(a, b, 1))


def append(i, text):
    src = "".join(old[i]["source"]).rstrip("\n")
    old[i]["source"] = lines(src + "\n\n" + text)


def set_md(i, text):
    old[i]["source"] = lines(text)


SIL, BOS = RED("sildenafil"), RED("bosentan")

# Part headings in one style
PART = '<h1 style="color: red; border-bottom: 3px solid red; padding-bottom: 6px;">{}</h1>'
set_md(3, PART.format("Part 1: About the data"))
set_md(39, PART.format("Part 2: Data analysis"))
set_md(54, PART.format("Part 3: Hypothesis testing (H)"))
set_md(61, PART.format("Part 4: Generative AI (virtual trials)"))

# Cell 1: the Version 2 note
set_md(1, f"""<h1 style="color: red;">Version 2</h1>

**If you already read version 1, read only the green boxes.** In version 2 I answer all the questions of your email (Tasks 1 to 11) and I compare my results with the {RED("paper")} (Hachulla E. et al., *Efficacy of sildenafil on ischaemic digital ulcer healing in systemic sclerosis: the placebo-controlled SEDUCE study*, Ann Rheum Dis 2015, doi:10.1136/annrheumdis-2014-207001).

I did not change any old text, code or result. Everything new is marked like this:

| Mark | Meaning |
|---|---|
| a **green box** with a red **Task** title and green "Comment Start / End" headings | my answer to one task of your email |
| a {RED("red word")} in an old sentence | a new fact added to the old text, for example the drug name |
| a code cell that starts with `# VERSION 2` | new code. If it reruns an old cell, its first lines say which cell and what changed |

The code cells between two green boxes of the same task belong to that task.

**Where is each task?** (click to jump)

| Task | Email part | Question | Where in the notebook |
|---|---|---|---|
| [Task 1](#task-1) | A | What are A and B? | Part 1, at the top (data check after Section 3) |
| [Task 2](#task-2) | A | My results vs the paper | Part 3, after 9.2 |
| [Task 3](#task-3) | A | What the paper says about its own limitations | Part 3, after Task 2 |
| [Tools](#v2-tools) | B, C | A faster Cox function and a new generator (needed for Tasks 4 to 11) | Part 4, after 10.8 |
| [Task 6](#task-6) | B | S4 fixed: "no healing after the last visit" | Part 4, after the tools |
| [Task 4](#task-4) | B | S3 again with 2,000 trials: is 8% real or noise? | Part 4, after 10.9 |
| [Task 5](#task-5) | B | Power table (effect sizes x sample sizes) | Part 4, after Task 4 |
| [Task 7](#task-7) | C | Four-cell scenarios from published healing rates | Part 4, new Section 10.13 |
| [Task 8](#task-8) | C | Confounding: sicker patients take bosentan more | 10.13 |
| [Task 9](#task-9) | C | Winner's curse | 10.13 |
| [Task 10](#task-10) | C | Which design reaches 80% power with fewest patients? | 10.13 |
| [Task 11](#task-11) | C | Robustness of the generator | 10.13 |
| [Final answer](#v2-final) | | The answer to the whole problem | end of 10.13 |

**Paper crops.** I show only small parts of the paper (one sentence, one table row or one figure), each with the page, the section and the paragraph, so you can check it quickly in the PDF. The paper is Open Access (CC BY-NC 4.0).

**New figures** are small and saved in the folder `version2_figures/`. The code cells save them and the green box shows them side by side.

**Detailed explanation.** For the interaction test step by step (what b1, b2, b3 mean, the hazard ratios, z and p) with a small dummy example, see `explanations/hypothesis_testing/explanation.md`, Part 3b.

*Note: the colours and boxes show in Jupyter, VS Code and Colab. The GitHub preview removes them.*""")

# Cell 2: plan of the report, add the tasks in red
replace(2, "6. Are the two groups similar at the start? (baseline)",
        "6. Are the two groups similar at the start? (baseline)\n\n" + RED("Version 2: Task 1 (what A and B are)"))
replace(2, "9. Hypothesis H: does A work better with therapy B?",
        "9. Hypothesis H: does A (" + SIL + ") work better with therapy B (" + BOS + ")?\n\n"
        + RED("Version 2: Task 2 (results vs paper) and Task 3 (the paper's limitations)"))
replace(2, "10. Generative approach (virtual trials)",
        "10. Generative approach (virtual trials)\n\n" + RED("Version 2: new tools, Tasks 4, 5, 6 (Part B), new Section 10.13 with Tasks 7 to 11 (Part C) and the final answer"))

# Task 1: wording, drug names in red brackets in old headings and comments (text only)
replace(44, "**18%** of A ulcers", f"**18%** of A ({SIL}) ulcers")
replace(45, "## 7.2 Cox model (A vs Placebo)", f"## 7.2 Cox model (A ({SIL}) vs Placebo)")
replace(47, "ulcers **seem** to heal faster with A", f"ulcers **seem** to heal faster with A ({SIL})")
replace(50, "**70%** of A patients", f"**70%** of A ({SIL}) patients")
replace(53, "with A and by **9.5** points", f"with A ({SIL}) and by **9.5** points")
replace(57, "Without B, A does nothing", f"Without B ({BOS}), A ({SIL}) does nothing")
replace(60, "I added an interaction term A x B", f"I added an interaction term A x B ({RED('sildenafil x bosentan')})")
replace(62, "(no A x B effect)", f"(no A x B ({RED('sildenafil x bosentan')}) effect)")
replace(82, "| Do ulcers heal faster with A? (primary)", f"| Do ulcers heal faster with A ({SIL})? (primary)")
replace(82, "| **H:** A works better with B", f"| **H:** A ({SIL}) works better with B ({BOS})")

# red pointers under old results that Task 2 compares with the paper
POINT = lambda where: RED(f"**Version 2:** compared with the paper in {where}.")
append(28, POINT("[Task 2, Step 2.4 (dropouts)](#task-2-dropouts)"))
append(44, POINT("[Task 2, Step 2.3 (healing % at W4, W8, W12)](#task-2-healing)"))
append(47, POINT("[Task 2, Step 2.1 (primary HR)](#task-2)"))
append(57, POINT("[Task 2, Step 2.2 (bosentan subgroup)](#task-2-subgroup)"))
append(60, RED("**Version 2:** a step-by-step explanation of this interaction test (what b1, b2, b3 mean, how HR, z and p are "
               "computed) with a dummy example is in `explanations/hypothesis_testing/explanation.md`, Part 3b. "
               "The comparison with the paper starts in [Task 2](#task-2) just below."))
append(72, RED("**Version 2:** the S4 check above could never fail (the code forces it). It is fixed in [Task 6](#task-6) below."))
append(80, RED("**Version 2 updates of this table:** S3 with 2,000 trials gives **8.25%** (CI 7.1 to 9.5): the FAIL is real, "
               "not noise ([Task 4](#task-4)). With 1,000 trials per cell, the power at 83 patients for 2.45 is **54%**, not 60% "
               "([Task 5](#task-5)). S4 now checks \"no healing after the last visit\" directly ([Task 6](#task-6))."))

# Task 1 box (cell 4): keep my text, add the crops and the steps
t1 = "".join(old[4]["source"])
t1 = t1.replace('<h2 style="color: green;">Comment1 End :</h2>', "").rstrip()
t1 = t1.replace('The bosentan rule in the paper is word for word the rule in the dictionary ("stable for at least 1 month"):\n',
                'The bosentan rule in the paper is word for word the rule in the dictionary ("stable for at least 1 month"):\n\n'
                + side(("paper_t1_abstract_drug.png", "<b>Paper crop 1a</b>: page 1, <i>Abstract → Methods</i>, first sentence: "
                        "\"sildenafil 20 mg or placebo, three times daily for 12 weeks\"."),
                       ("paper_t1_bosentan_rule.png", "<b>Paper crop 1b</b>: page 2, <i>Methods → Patients</i>, end of the paragraph: "
                        "bosentan allowed if the dose was stable for at least 1 month. This is the dictionary rule for \"background therapy B\".")) + "\n\n")
assert "Paper crop 1a" in t1
t1 = '<a id="task-1"></a>\n\n' + BOX + t1.strip() + f"""

**Step 1.2: check with the data.** I do not trust only the names. In [Task 1, Step 1.2](#task-1-check) (after Section 3, where the data are loaded) I compare 12 numbers of the paper with our CSV files.

**Step 1.3: what bosentan alone does** (important to read H correctly)

{one("paper_t1_bosentan_alone.png", "<b>Paper crop 1c</b>: page 1, <i>Introduction</i>, top of the right column: bosentan prevented <b>new</b> ulcers but did <b>not</b> make the existing ulcers heal faster.")}

So in simple words: bosentan alone is not expected to heal ulcers. H says something else: bosentan may make **sildenafil** work better. The two drugs open the small vessels in two different ways (bosentan blocks endothelin, a hormone that squeezes the vessel; sildenafil raises cGMP (a messenger that relaxes the vessel muscle)). This is why H is plausible, but it is a **hypothesis**, not a known fact.

**Step 1.4: wording in the notebook.** I did not rewrite old sentences. I added the drug names in red brackets next to "A" and "B" in the old headings and comments, for example "A ({SIL})". In the code and in the old figures the labels stay `A` and `B`, because these are the values in the CSV files.""" + END
old[4]["source"] = lines(t1)

# ----------------------------------------------------------------------------------------------
# 2. new cells, inserted AFTER the old cell with the given index
# ----------------------------------------------------------------------------------------------
INS = {}

# ---------------- Task 1, Step 1.2 (after the data are loaded, cell 13)
INS[13] = [
    md(f"""<a id="task-1-check"></a>

{cont(1, "Step 1.2: does the data dictionary really describe the SEDUCE trial?")}
The code below puts 12 numbers next to each other: what the paper prints (Results page 3, Table 1 page 3, Methods pages 1-2) and what I compute from `patients.csv`, `ulcers.csv` and `visits.csv`."""),
    code(r'''# VERSION 2 - Task 1, Step 1.2: paper numbers vs our CSV files
# (new cell; it also prepares small tools used by all version 2 cells: colours and a figure saver)
import os, time, warnings
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.proportion import proportion_confint
warnings.filterwarnings("ignore")
GREEN, GREY, PURPLE, ORANGE = "#2e7d32", "#9e9e9e", "#6a1b9a", "#ef6c00"
V2_RC = {"font.size": 8, "axes.titlesize": 9, "axes.spines.top": False, "axes.spines.right": False}

def v2_save(fig, name):
    """Save a small version 2 figure in version2_figures/ (it is shown in the green box below)."""
    os.makedirs("version2_figures", exist_ok=True)
    fig.savefig(f"version2_figures/{name}.png", dpi=120, bbox_inches="tight")
    plt.close(fig)
    print(f"figure saved: version2_figures/{name}.png")

v2_A, v2_P = patients[patients.treatment == "A"], patients[patients.treatment == "Placebo"]
v2_Bp = patients[patients.background_therapy_B == 1]
v2_ulc_all = ulcers.merge(patients[["patient_id", "treatment", "background_therapy_B"]], on="patient_id")
facts = [
    ("ITT patients sildenafil / placebo", "42 / 41", f"{len(v2_A)} / {len(v2_P)}"),
    ("DUs at entry, total (sildenafil / placebo)", "192 (89 / 103)",
     f"{len(v2_ulc_all)} ({(v2_ulc_all.treatment == 'A').sum()} / {(v2_ulc_all.treatment == 'Placebo').sum()})"),
    ("Centres", "25", f"{patients.centre_id.nunique()}"),
    ("Bosentan patients (sildenafil / placebo)", "28 (15 / 13)",
     f"{len(v2_Bp)} ({(v2_Bp.treatment == 'A').sum()} / {(v2_Bp.treatment == 'Placebo').sum()})"),
    ("DUs in bosentan patients", "80", f"{v2_ulc_all.background_therapy_B.sum()}"),
    ("Mean DUs per patient (sildenafil / placebo)", "2.1 / 2.5",
     f"{v2_A.baseline_du_count.mean():.1f} / {v2_P.baseline_du_count.mean():.1f}"),
    ("Per-protocol patients (sildenafil / placebo)", "35 / 38", f"{v2_A.per_protocol.sum()} / {v2_P.per_protocol.sum()}"),
    ("Women, %", "78.3", f"{(patients.sex == 'Female').mean() * 100:.1f}"),
    ("Years since first non-Raynaud symptom (S / P)", "9.6 / 4.1",
     f"{v2_A.years_since_first_non_vasospasm_symptom.mean():.1f} / {v2_P.years_since_first_non_vasospasm_symptom.mean():.1f}"),
    ("Bosentan, % (sildenafil / placebo)", "35.7 / 31.7",
     f"{v2_A.background_therapy_B.mean() * 100:.1f} / {v2_P.background_therapy_B.mean() * 100:.1f}"),
    ("Randomisation strata", "<3 / >=3 DUs", "column stratum_du_ge3 (<3 / >=3)"),
    ("Visits", "W0, W4, W8, W12", str(sorted(visits.visit_week.unique()))),
]
v2_check = pd.DataFrame(facts, columns=["fact", "paper", "our CSV files"])
print(v2_check.to_string(index=False))'''),
    md(f"""{cont(1, "Step 1.2 result")}
**Every number matches the paper:** 83 patients (42 / 41), 192 DUs (89 / 103), 25 centres, 28 bosentan patients with 80 DUs (15 / 13), 35 / 38 per-protocol patients, even the strange difference in disease duration (9.6 vs 4.1 years). So the synthetic data were made **from the SEDUCE trial**, and A = sildenafil, B = bosentan is safe.

**Small glossary to read the CSV files with the paper's words:**

| Column in the CSV | Name in the paper |
|---|---|
| `treatment` = A / Placebo | sildenafil 20 mg three times a day / placebo |
| `background_therapy_B` | concomitant bosentan (taken at entry, stable for 1 month) |
| `vasospasm_vas_w0/w12` | Raynaud's phenomenon severity (fingers turn white/blue in the cold) |
| `skin_score_0_51` | modified Rodnan skin score (how hard the skin is) |
| `pulm_hypertension` | pulmonary arterial hypertension (high blood pressure in the lungs) |
| `prior_iv_prostanoid` | previous intravenous iloprost |
| `stratum_du_ge3` | randomisation stratum: fewer than 3 / 3 or more DUs at entry |

So **H** in the paper's words: *the effect of sildenafil on DU healing is larger in patients who already take bosentan.*{task_end(1)}"""),
]

# ---------------- Task 2 and Task 3 (after 9.2 comment, cell 60)
INS[60] = [
    md(task_head(2, "A", "Add a short section comparing your results with the paper: primary HR, B-subgroup result, placebo healing rates and dropouts. Explain why your numbers differ and why the synthetic data cannot be used to draw clinical conclusions.") + """**What is the question?** The data were made from the SEDUCE trial. Do my results give the same numbers as the paper? Where they differ, why?

**How I compare, for each number:**

```
paper crop (page, section, paragraph)  |  my number (which code cell)  |  same or different?
```

**Steps:** 2.1 primary HR, 2.2 bosentan subgroup, 2.3 placebo healing % at W4 / W8 / W12, 2.4 dropouts, 2.5 everything in one table, 2.6 why my numbers differ, 2.7 why synthetic data cannot give clinical conclusions.

**Step 2.1: the primary HR.** The paper gives 4 Cox models: all patients (ITT (intention to treat: everybody as randomised)) and only the patients who took the drug well (per protocol), each without and with adjustment for the number of DUs at entry. In Section 7.2 I fitted only the first one, so I rerun it with the other 3 versions."""),
    code(r'''# VERSION 2 - Task 2, Step 2.1
# Rerun of the Cox model of Section 7.2 (code cell with cph.fit(...)) with two changes:
#   (1) a second model adjusted for baseline_du_count (number of DUs at entry), as in the paper
#   (2) the same 2 models on the per-protocol patients only (per_protocol == 1)
v2_ulc = ulc.merge(patients[["patient_id", "baseline_du_count", "per_protocol", "last_assessed_week"]],
                   on="patient_id", how="left", validate="many_to_one")

def v2_cox(data, cols, label):
    """Cox model with robust SE clustered by patient (as in Section 7.2); returns the row of the first column."""
    m = CoxPHFitter().fit(data[["time_weeks", "event_healed", "patient_id"] + cols],
                          duration_col="time_weeks", event_col="event_healed", cluster_col="patient_id")
    r = m.summary.loc[cols[0]]
    return {"model": label, "HR": r["exp(coef)"], "CI low": r["exp(coef) lower 95%"],
            "CI high": r["exp(coef) upper 95%"], "p": r["p"]}

primary = pd.DataFrame([
    v2_cox(v2_ulc, ["A"], "ITT, unadjusted"),
    v2_cox(v2_ulc, ["A", "baseline_du_count"], "ITT, adjusted for DU count"),
    v2_cox(v2_ulc[v2_ulc.per_protocol == 1], ["A"], "per protocol, unadjusted"),
    v2_cox(v2_ulc[v2_ulc.per_protocol == 1], ["A", "baseline_du_count"], "per protocol, adjusted"),
])
primary["paper"] = ["1.33 (0.88-2.00) p=0.18", "1.27 (0.85-1.89) p=0.25", "1.49 (0.98-2.28) p=0.06", "1.43 (0.93-2.19) p=0.10"]
print(primary.round(3).to_string(index=False))'''),
    md(f"""{side(("paper_t2_primary_hr.png", "<b>Paper crop 2a</b>: page 3, <i>Results → Primary end point</i>, paragraph 1, first sentence."),
                ("paper_t2_per_protocol.png", "<b>Paper crop 2b</b>: page 4, <i>Results → Per protocol analysis</i>, first sentence."))}

| Model | Paper | My result (code cell above) | Same? |
|---|---|---|---|
| ITT, unadjusted | 1.33 (0.88 to 2.00), p = 0.18 | **1.42** (0.85 to 2.36), p = 0.18 | same p, HR a bit higher |
| ITT, adjusted for DU count | 1.27 (0.85 to 1.89), p = 0.25 | **1.34** (0.82 to 2.19), p = 0.25 | same p, HR a bit higher |
| Per protocol, unadjusted | 1.49 (0.98 to 2.28), p = 0.06 | **1.64** (0.94 to 2.87), p = 0.08 | close |
| Per protocol, adjusted | 1.43 (0.93 to 2.19), p = 0.10 | **1.55** (0.93 to 2.59), p = 0.10 | close |

**In simple words:** the same story as the paper. All HRs are above 1 (in favour of sildenafil), none is significant. My HRs are about 0.1 higher; Step 2.6 explains why.

<a id="task-2-subgroup"></a>

**Step 2.2: the bosentan subgroup.** The paper compares sildenafil vs placebo **only in the 28 bosentan patients**, first without adjustment, then adjusted for the severity of the ulcer disease (= number of DUs at entry, *Methods → Statistical analysis*, page 2)."""),
    code(r'''# VERSION 2 - Task 2, Step 2.2
# Rerun of the code cell in Section 9.1 (subgroups "No B" / "With B") with ONE change:
#   a second model in each subgroup that also contains baseline_du_count (the paper's "adjusted for severity")
rows = []
for b_value, label in [(0, "no bosentan"), (1, "bosentan")]:
    sub = v2_ulc[v2_ulc.B == b_value]
    r = v2_cox(sub, ["A"], label)
    r_adj = v2_cox(sub, ["A", "baseline_du_count"], label)
    rows.append({"subgroup": label, "patients": sub.patient_id.nunique(), "ulcers": len(sub), "HR": r["HR"],
                 "CI low": r["CI low"], "CI high": r["CI high"], "p": r["p"], "p adjusted for DU count": r_adj["p"]})
sub_tab = pd.DataFrame(rows)
print(sub_tab.round(3).to_string(index=False))
print("\npaper, bosentan subgroup: HR 1.75 (0.94-3.26), p = 0.08; adjusted for severity p = 0.41")'''),
    md(f"""{one("paper_t2_bosentan_subgroup.png", "<b>Paper crop 2c</b>: page 4, <i>Results → Subgroup of patients receiving bosentan concomitantly</i>, the whole paragraph.", 380)}

| Bosentan subgroup (28 patients, 80 DUs) | Paper | My result | Same? |
|---|---|---|---|
| HR of sildenafil, unadjusted | 1.75 (0.94 to 3.26), p = 0.08 | **2.24** (0.96 to 5.22), p = 0.06 | same direction, bigger HR |
| p adjusted for severity | **0.41** | **0.06** | **different** |
| Interaction test (sildenafil x bosentan) | not done in the paper | 2.45 (0.90 to 6.72), p = 0.08 (Section 9.2) | the paper has no such test |

**In simple words:** in the paper, the bosentan result **disappears** when severity is taken into account (p goes from 0.08 to 0.41). This means: bosentan users were sicker patients, and the "better effect" was partly a severity effect. In our synthetic data it does **not** disappear (p stays 0.06). So the person who made the synthetic data **did not copy the link between bosentan and severity**. This is important for H and I study it in [Task 8](#task-8).

<a id="task-2-healing"></a>

**Step 2.3: the placebo healing rates.** The paper shows the % of DUs healed at each visit in Figure 2 (page 5)."""),
    code(r'''# VERSION 2 - Task 2, Step 2.3: % of DUs healed at W4, W8, W12 (all 192 DUs, ITT), and a test at each visit
from statsmodels.stats.proportion import proportions_ztest
heal_pct = v2_ulc.groupby("treatment")[["healed_by_w4", "healed_by_w8", "healed_by_w12"]].mean() * 100
heal_pct.index = ["sildenafil", "placebo"]
print("% of DUs healed (my data):\n", heal_pct.round(1))
print("paper Figure 2: placebo 29 / 51 / 66, sildenafil 34 / 65 / 78, p = 0.35 / 0.01 / 0.03")

# test at each visit, like the paper's Figure 2: each DU counted as independent (no clustering)
for w in ["healed_by_w4", "healed_by_w8", "healed_by_w12"]:
    k = v2_ulc.groupby("A")[w].sum().values[::-1]; n_ = v2_ulc.groupby("A")[w].count().values[::-1]
    print(f"{w}: z-test on DUs (ignores clustering) p = {proportions_ztest(k, n_)[1]:.3f}")

with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.2, 3))
    x = np.arange(3)
    ax.bar(x - 0.2, heal_pct.loc["placebo"], 0.4, color=GREY, label="placebo")
    ax.bar(x + 0.2, heal_pct.loc["sildenafil"], 0.4, color="black", label="sildenafil")
    for xi, v in zip(x, heal_pct.loc["placebo"]): ax.text(xi - 0.2, v + 1.5, f"{v:.0f}%", ha="center", fontsize=7)
    for xi, v in zip(x, heal_pct.loc["sildenafil"]): ax.text(xi + 0.2, v + 1.5, f"{v:.0f}%", ha="center", fontsize=7)
    ax.set(xticks=x, xticklabels=["W4", "W8", "W12"], ylim=(0, 95), ylabel="% of DUs healed",
           title="My data (same layout as the paper's Figure 2)")
    ax.legend(frameon=False, fontsize=7)
    v2_save(fig, "v2_t2_healing_my_data")'''),
    md(f"""{side(("paper_t2_figure2_healing.png", "<b>Paper crop 2d</b>: page 5, <i>Figure 2</i> (top of the page). Hatched = placebo, black = sildenafil."),
                ("v2_t2_healing_my_data.png", "<b>Fig 2e</b> (Step 2.3): my data, code cell above."), width=360)}

| % of DUs healed | W4 | W8 | W12 |
|---|---|---|---|
| Placebo, paper | 29 | 51 | 66 |
| Placebo, my data | **29** | **51** | **66** |
| Sildenafil, paper | 34 | 65 | 78 |
| Sildenafil, my data | **34** | **65** | **78** |

**Same, exactly.** The healing % per visit were copied on purpose when the synthetic data were made. The placebo healing is **high** (66% at W12, the paper expected about 30%, see Task 3).

The paper's Figure 2 also prints p-values at each visit (0.35 / 0.01 / 0.03). The paper does not say which test made them. With the same % healed, a simple z-test that counts every DU as independent gives **0.50 / 0.06 / 0.08** in my data (code cell above), so I **cannot reproduce** the paper's per-visit p-values; they must come from another test. Both versions ignore that ulcers of one patient are linked. The paper's own primary analysis (Cox with patients as clusters) gives p = 0.18, the same as mine. Same lesson as Section 7: 192 ulcers from 83 patients are not 192 independent pieces of evidence.

<a id="task-2-dropouts"></a>

**Step 2.4: the dropouts** (patients who left the study early)."""),
    code(r'''# VERSION 2 - Task 2, Step 2.4: who stopped, who was not seen at week 12, why
v2_drop = patients.groupby("treatment").agg(
    randomised=("patient_id", "size"),
    stopped_drug=("discontinued_treatment", "sum"),
    not_assessed_w12=("assessed_w12", lambda s: int((s == 0).sum())),
    per_protocol=("per_protocol", "sum"))
v2_drop["stopped for adverse event"] = patients.discontinuation_reason.fillna("").str.startswith("AE").groupby(patients.treatment).sum()
v2_drop.index = ["sildenafil", "placebo"]
print(v2_drop.T)
print("\nreasons:", patients.dropna(subset=["discontinuation_reason"]).groupby("treatment").discontinuation_reason.apply(list).to_dict())
print("\nlast visit seen (patients):\n", pd.crosstab(patients.last_assessed_week, patients.treatment))'''),
    md(f"""{side(("paper_t2_withdrawals.png", "<b>Paper crop 2f</b>: page 3, <i>Results → Patients</i>, paragraph 1."),
                ("paper_t2_safety.png", "<b>Paper crop 2g</b>: page 4, <i>Results → Safety</i>, first sentence."),
                ("paper_t2_figure1_trial_profile.png", "<b>Paper crop 2h</b>: page 2, <i>Figure 1</i> (trial profile), right column."), width=260)}

| Dropouts | Paper | My data (code cell above) | Same? |
|---|---|---|---|
| Randomised / in the ITT analysis | 84 / 83 (one placebo patient never evaluated) | 83 (42 / 41) | same (the never-evaluated patient is not in the data) |
| Stopped the study drug (sildenafil / placebo) | 14 withdrew (8 / 6 in Figure 1) | **8 / 5** | close (13 vs 14: the patient who was never evaluated is missing) |
| Stopped because of an adverse event (side effect) | 5 / 3 | **5 / 3** (same reasons) | **same** |
| Not seen at week 12 | not printed as such | 5 / 3 | |
| Per protocol | 35 / 38 | 35 / 38 | same |

**In simple words:** the dropouts are copied too, even the side effects. One difference matters for later: in our data most patients who stopped the drug were **still examined at week 12** (only 8 are missing at W12), so their ulcers are not censored early. In Part B/C my generator copies these last visits from the real patients.

**Step 2.5: everything in one table**

| Quantity | Paper (real patients) | My notebook (synthetic) | Same or different |
|---|---|---|---|
| Patients, DUs, bosentan users, per protocol | 83, 192, 28, 73 | 83, 192, 28, 73 | same (copied) |
| % DUs healed W4 / W8 / W12, placebo | 29 / 51 / 66 | 29 / 51 / 66 | same (copied) |
| % DUs healed W4 / W8 / W12, sildenafil | 34 / 65 / 78 | 34 / 65 / 78 | same (copied) |
| All entry DUs healed at W12 (patients) | 26/37 vs 23/38 | 26/37 vs 23/38 (Section 8.1) | same (copied) |
| Stops for side effects | 5 / 3 | 5 / 3 | same (copied) |
| **Primary HR** (ITT) | 1.33, p = 0.18 | 1.42, p = 0.18 | close (random part) |
| **Bosentan subgroup HR** | 1.75, p = 0.08 | 2.24, p = 0.06 | close (random part) |
| Bosentan subgroup adjusted for severity | p = 0.41 | p = 0.06 | **different** (link not copied) |
| Interaction test | not done | 2.45, p = 0.08 | not in the paper |

**Step 2.6: why do my numbers differ?** First I check how much the HR can move **by chance alone** in a trial of 83 patients: I redraw 83 patients from my data 200 times (bootstrap (sampling the patients again with replacement)) and refit the Cox model each time."""),
    code(r'''# VERSION 2 - Task 2, Step 2.6: bootstrap of the primary HR (same Cox model as Section 7.2, refitted 200 times)
boot_rng = np.random.default_rng(SEED)
ids = patients.patient_id.values
groups = {pid: d for pid, d in v2_ulc[["patient_id", "time_weeks", "event_healed", "A"]].groupby("patient_id")}
boot_hr = []
for b in range(200):
    pick = boot_rng.choice(ids, len(ids))
    d = pd.concat([groups[p].assign(patient_id=f"{p}_{k}") for k, p in enumerate(pick)])
    m = CoxPHFitter().fit(d, "time_weeks", "event_healed", cluster_col="patient_id")
    boot_hr.append(m.hazard_ratios_["A"])
boot_hr = np.array(boot_hr)
print(f"bootstrap HR: median {np.median(boot_hr):.2f}, 95% range {np.percentile(boot_hr, 2.5):.2f} to {np.percentile(boot_hr, 97.5):.2f}")

with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.2, 3))
    ax.hist(boot_hr, bins=25, color=PURPLE, alpha=.7, edgecolor="white")
    ax.axvline(1.33, color="red", lw=2, label="paper 1.33")
    ax.axvline(primary.HR[0], color="black", lw=2, ls="--", label=f"my data {primary.HR[0]:.2f}")
    ax.set(xlabel="primary HR in a redrawn trial of 83 patients", ylabel="count", title="How much can the HR move by chance?")
    ax.legend(frameon=False, fontsize=7)
    v2_save(fig, "v2_t2_bootstrap")'''),
    md(f"""{one("v2_t2_bootstrap.png", "<b>Fig 2i</b> (Step 2.6): 200 redrawn trials, code cell above.", 360)}

When I only redraw the same 83 patients, the HR moves between about **0.9 and 2.5**. The gap between the paper (1.33) and my data (1.42) is tiny compared with this. So the difference is **normal chance**, not a discovery.

**The 5 reasons, in simple words:**

1. **The data are a copy, not the real patients.** The person who made them kept the summary numbers (counts, % healed per visit, Table 1) but drew **new random healing times** for each ulcer. Which ulcer heals at W4 or W8, and in which patient, is new random noise. The HR depends on these details, so it moves.
2. **The same totals do not give the same HR.** The HR depends on *who* heals *when*, on how many ulcers each patient has, and on the clustering. Two datasets with the same % healed can give different HRs (Fig 2i).
3. **Different software.** The paper used SAS 9.3 (the method for tied times is not written; SAS uses Breslow by default). I use lifelines with Efron ties (two ways to handle ulcers that heal at the same visit). With only 3 visit times this can move the HR a little.
4. **The severity link was not copied** (Step 2.2): the adjusted bosentan result is 0.41 in the paper and 0.06 here.
5. **A small trial gives unstable numbers.** The 95% CI of the primary HR goes from 0.85 to 2.36. 1.33 vs 1.42 is well inside it.

**Step 2.7: why the synthetic data cannot be used for clinical conclusions**

```
 83 real patients --(someone fits a model)--> generator --(random draws)--> our 83 synthetic patients
        ^                                                                          |
        |___________ any "finding" here comes from the left side or from the dice _|
```

- **No new patients.** The synthetic data contain no information that was not already in the 83 real patients. A signal is either **copied from the paper** (then it is not new evidence) or **noise of the generator** (then it is not true).
- **We do not know the generator.** We do not know which links (severity, centre, season, calcium channel blockers) were kept. Step 2.2 shows that at least one real link was lost.
- **A clinical claim needs real patients**, ethics approval and an analysis plan written before the data are seen. Using a synthetic copy to "confirm" the paper counts the same 83 people twice.
- **What the synthetic data are good for:** testing code, methods, tests and trial designs. This is exactly what Part 4 and Tasks 4 to 11 do.{task_end(2)}"""),
    md(task_head(3, "A", "Note what the paper says about its own limitations.") + f"""**What is the question?** What do the authors themselves say went wrong or could be better?

**Step 3.1: what the paper says** (each crop is one limitation; the long Discussion is on pages 5 and 6)

{side(("paper_t3_high_placebo.png", "<b>Crop 3a</b>: page 5, <i>Discussion → The potential reasons for not reaching the primary end point</i>, first bullet."),
       ("paper_t3_inaccurate_time.png", "<b>Crop 3b</b>: page 5, same section, second bullet (right column)."), width=330)}

{side(("paper_t3_ccb.png", "<b>Crop 3c</b>: page 5, same section, third bullet, last sentences."),
       ("paper_t3_endpoint.png", "<b>Crop 3d</b>: page 6, <i>Strengths and limitations</i>, paragraph 1, end."), width=330)}

{side(("paper_t3_dose_recruitment.png", "<b>Crop 3e</b>: page 6, <i>Strengths and limitations</i>, paragraph 2 (the whole paragraph)."),
       ("paper_t3_sample_size_plan.png", "<b>Crop 3f</b>: page 2, <i>Methods → Statistical analysis</i>, the sample-size sentence."), width=330)}

**Step 3.2: the limitations in simple words**

| # | What the authors say | What it means | Where I see it in my notebook |
|---|---|---|---|
| 1 | **Unexpectedly high placebo healing** (66% at W12 instead of about 30% in an older bosentan trial) (crop 3a) | very good local wound care in expert centres; less "room" for sildenafil to show a difference | placebo 66% in my data too (Task 2.3); [Task 7](#task-7) shows what it does to power |
| 2 | **Inaccurate time to healing**: DUs checked only at W4, W8, W12 (crop 3b) | a DU healed at W8 + 5 days and one at W8 + 25 days both count as "healed at W12" (interval censoring (we only know the healing happened between two visits), many ties) | [Task 4](#task-4) shows that these ties also make the robust test a bit too optimistic |
| 3 | **Calcium channel blockers** (another vessel-opening drug) more often in placebo patients (crop 3c) | another drug may have helped the placebo ulcers heal | 23 of 42 vs 28 of 41 users in my data |
| 4 | **Time to healing is hard to measure**; future trials "might prefer the number of DU at each time point" (crop 3d) | the authors propose another main endpoint | I test this idea in [Task 10](#task-10) |
| 5 | **Low compliance cut-off** (66% of pills) for per protocol (crop 3e) | the per-protocol group still contains patients who took little drug | |
| 6 | **Dose may be too low** (20 mg three times a day; up to 80 mg in lung hypertension) (crop 3e) | a real effect may be hidden by a low dose | |
| 7 | **Not enough patients**: 83 instead of 120, the money ran out (crop 3e) | less power, although 192 DUs > 144 planned | |
| 8 | **Sample size planned for a one-sided test, but two-sided tests were done**, so the study is underpowered (crops 3e, 3f) | even by its own plan the trial was too small | worked out by hand in Step 3.4 |

**Step 3.3: what the paper does NOT say** (my own reading)

- **No interaction test.** The bosentan finding is a subgroup p-value (0.08) that disappears after adjustment (0.41). Still the conclusion calls it "promising" (crop below).
- **The bosentan subgroup was not randomised** (bosentan was not given by a coin toss) and it was not corrected for looking at many subgroups.
- **A chance imbalance at the start:** disease duration 9.6 vs 4.1 years, not discussed.
- **Calcium channel blocker %** in Table 1 are computed on the 51 users, not on each arm (23/42 = 54.8%, not 45.1%), and the text repeats the wrong %.
- **"29 patients (70.3%)"** in the text but 26 in Table 3 (26/37 = 70.3%).
- **Funding by Pfizer** (the maker of sildenafil) is declared, which is good practice.

{one("paper_t3_conclusion.png", "<b>Crop 3g</b>: page 6, <i>Conclusion</i>, last sentence.", 340)}

**Step 3.4: limitation 8 by hand (one-sided vs two-sided).** The paper plans 81 healing events for 80% power to see HR = 1.737 (crop 3f). The Schoenfeld formula (a standard formula: number of events needed for a Cox test) gives:

```
d = 4 x (z_alpha + z_power)^2 / (ln HR)^2        ln(1.737) = 0.552,  (ln HR)^2 = 0.305

one-sided 5% : z = 1.645  ->  d = 4 x (1.645 + 0.842)^2 / 0.305 = 81     <- the paper's 81
two-sided 5% : z = 1.960  ->  d = 4 x (1.960 + 0.842)^2 / 0.305 = 103

power of 81 events with a two-sided test = Phi( sqrt(81 x 0.305 / 4) - 1.96 ) = Phi(0.525) = 70 %, not 80 %
```"""),
    code(r'''# VERSION 2 - Task 3, Step 3.4: power vs number of healing events (Schoenfeld formula), HR = 1.737 as planned
d_events = np.arange(20, 201)
lnhr = np.log(1.737)
power_one = stats.norm.cdf(np.sqrt(d_events * lnhr**2 / 4) - 1.645)
power_two = stats.norm.cdf(np.sqrt(d_events * lnhr**2 / 4) - 1.960)
print(f"81 events: power one-sided {stats.norm.cdf(np.sqrt(81 * lnhr**2 / 4) - 1.645):.2f}, "
      f"two-sided {stats.norm.cdf(np.sqrt(81 * lnhr**2 / 4) - 1.96):.2f}")
with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.2, 3))
    ax.plot(d_events, power_one * 100, color=ORANGE, label="one-sided (the plan)")
    ax.plot(d_events, power_two * 100, color=PURPLE, label="two-sided (what was done)")
    ax.axhline(80, ls="--", color="grey"); ax.axvline(81, ls=":", color="black")
    ax.set(xlabel="number of healing events", ylabel="power %", title="81 events give 80% only one-sided")
    ax.legend(frameon=False, fontsize=7)
    v2_save(fig, "v2_t3_sample_size")'''),
    md(f"""{one("v2_t3_sample_size.png", "<b>Fig 3h</b> (Step 3.4): code cell above.", 360)}

**In simple words:** the "81 events" came from a **one-sided** test. With the two-sided test the authors actually used, the same 81 events give only **70% power**, and this is before the clustering of ulcers is taken into account. So the paper is right when it says the study was underpowered (crop 3e), and the reason is in its own plan.{task_end(3)}"""),
]

# ---------------- Version 2 tools + Task 6 (after the old S1-S4 comment, cell 72)
INS[72] = [
    md("""<a id="v2-tools"></a>

<h2 style="color: red;">Version 2 tools for Part B and Part C (read once)</h2>

**Why new tools?** Tasks 4 to 11 need about **100,000 virtual trials**. `lifelines` needs about 0.08 s per Cox fit, so this would take more than 2 hours. Also, Task 6 needs the **last visit of every ulcer**, and Tasks 8, 10, 11 need switches (severity, dropout, design) that the old `make_virtual_trial` does not have.

**What I add (nothing old is changed):**

| Tool | What it does | Check |
|---|---|---|
| `cox_fit` | the same Cox model as lifelines (Efron ties, robust SE clustered by patient), written in numpy, about 15 times faster | same numbers as lifelines on the real data and on 20 random virtual trials |
| `make_trial` | the generator of Section 10.6 plus switches, and it returns the last visit of each ulcer | |
| calibration | the same tuning as Section 10.7, redone with the new tools | |

**Tool 1: a fast Cox function.** The data have only 3 distinct times (W4, W8, W12), so a short numpy version is easy."""),
    code(r'''# VERSION 2 - Tools, Tool 1: fast Cox function (Efron ties + the same robust sandwich SE as lifelines 0.30)
def cox_fit(t, e, X, cluster, max_iter=30):
    """t: times (4/8/12), e: 1 = healed, X: (rows, p) covariates, cluster: patient number 0..G-1.
    Returns log-HRs, robust SEs, p-values, naive (model) SEs."""
    X = np.asarray(X, float)
    n, p = X.shape
    event_times = np.unique(t[e == 1])
    at_risk = [t >= s for s in event_times]                 # who can still heal at this visit
    healed_now = [(t == s) & (e == 1) for s in event_times]  # who healed at this visit
    beta = np.zeros(p)

    def score_and_information(b):
        r = np.exp(X @ b)
        U, I = np.zeros(p), np.zeros((p, p))
        for R, D in zip(at_risk, healed_now):
            d = D.sum()
            S0r, S0d = r[R].sum(), r[D].sum()
            S1r, S1d = r[R] @ X[R], r[D] @ X[D]
            S2r = (X[R] * r[R, None]).T @ X[R]
            S2d = (X[D] * r[D, None]).T @ X[D]
            f = np.arange(d) / d                              # Efron: the d tied healings share the risk set
            den = S0r - f * S0d
            m = (S1r[None, :] - f[:, None] * S1d[None, :]) / den[:, None]
            U += X[D].sum(0) - m.sum(0)
            I += S2r * (1 / den).sum() - S2d * (f / den).sum() - m.T @ m
        return U, I

    for _ in range(max_iter):                                # Newton-Raphson
        U, I = score_and_information(beta)
        step = np.linalg.solve(I, U)
        if np.abs(step).max() > 2:
            step *= 2 / np.abs(step).max()
        beta = beta + step
        if np.abs(step).max() < 1e-9:
            break
    U, I = score_and_information(beta)
    V = np.linalg.inv(I)                                     # naive variance

    # score residuals as lifelines computes them (rows sorted by time, then event), summed per patient
    order = np.lexsort((np.arange(n), e, t))
    Xo, eo = X[order], e[order].astype(float)
    phi = np.exp(Xo @ beta)
    rPhi = np.cumsum(phi[::-1])[::-1]
    rPhiX = np.cumsum((phi[:, None] * Xo)[::-1], axis=0)[::-1]
    c0 = np.cumsum(eo / rPhi)
    c1 = np.cumsum(eo[:, None] * rPhiX / rPhi[:, None] ** 2, axis=0)
    resid = -phi[:, None] * (Xo * c0[:, None] - c1) + eo[:, None] * (Xo - rPhiX / rPhi[:, None])
    Ug = np.zeros((cluster.max() + 1, p))
    np.add.at(Ug, cluster[order], resid)
    robust = V @ (Ug.T @ Ug) @ V                             # sandwich: bread x meat x bread
    se = np.sqrt(np.diag(robust))
    return beta, se, 2 * stats.norm.sf(np.abs(beta / se)), np.sqrt(np.diag(V))

# Proof 1: the real data, the interaction model of Section 9.2 (cph_int)
cl = pd.factorize(v2_ulc.patient_id)[0]
b, se, p, _ = cox_fit(v2_ulc.time_weeks.values, v2_ulc.event_healed.values, v2_ulc[["A", "B", "A_x_B"]].values, cl)
print("fast     :", np.round(np.exp(b), 4), np.round(se, 4), np.round(p, 4))
print("lifelines:", cph_int.summary["exp(coef)"].values.round(4), cph_int.summary["se(coef)"].values.round(4),
      cph_int.summary["p"].values.round(4))'''),
    md("""**Tool 1 result:** the same HRs, the same robust SEs and the same p-values as lifelines, to 4 decimals.

**Tool 2: the generator, version 2.** The same steps as `make_virtual_trial` (Section 10.6), with switches:

```
 input: n patients, effects (HRs), switches
   1. bosentan:   yes with prob 34%            (switch: depends on severity        -> Task 8)
   2. ulcers:     copied from real patients with the same bosentan status (1 to 8)
   3. frailty Z:  one "healing strength" per patient, Gamma(mean 1, variance theta)   (switch: stronger -> Task 11)
   4. sildenafil: coin toss 1:1                (switch: 1:1 inside each bosentan group -> Task 10)
   5. speed of each ulcer = Z x baseline hazard x HR_A^A x HR_B^B x HR_AxB^(A*B)   (switch: hazard changes over time -> Task 11)
   6. true healing visit: the first of W4, W8, W12 at which the ulcer is healed
   7. last visit: copied from real patients    (switch: dropout depends on drug / on not healing -> Task 11)
   8. what we see: healed only if healed by the LAST visit, otherwise censored AT the last visit   -> Task 6 checks this
 output: one row per ulcer (patient, A, B, time, healed, LAST VISIT) + one count per patient (Task 10)
```"""),
    code(r'''# VERSION 2 - Tools, Tool 2: generator version 2 (same idea as make_virtual_trial in Section 10.6, plus switches)
POOLS = dict(counts_B0=patients.loc[patients.background_therapy_B == 0, "baseline_du_count"].values,
             counts_B1=patients.loc[patients.background_therapy_B == 1, "baseline_du_count"].values,
             counts_all=patients.baseline_du_count.values,
             last_weeks=patients.last_assessed_week.values,
             p_B=patients.background_therapy_B.mean())
VISITS = np.array([4, 8, 12])


def make_trial(n, rng, *, base_h=(0.15, 0.15, 0.15), frailty=0.5, hr_A=1.0, hr_B=1.0, hr_AxB=1.0,
               p_B=None, randomise="simple",
               b_mode="random", pB_severe=0.65, pB_mild=0.20, severe_slow=0.5, hr_A_severe=None,
               dropout="real", q4=3/83, q8=5/80, drop_mult_A=1.0, drop_mult_unhealed=1.0,
               new_du_mean=0.0, bug_ignore_last=False):
    """One virtual trial. Returns a dict of numpy arrays (ulcer level: pid, t, e, last_u; patient level: A, B, S ...)."""
    p_B = POOLS["p_B"] if p_B is None else p_B
    # 1-2. bosentan and number of ulcers
    if b_mode == "random":
        B = rng.binomial(1, p_B, n)
        n_ulc = np.where(B == 1, rng.choice(POOLS["counts_B1"], n), rng.choice(POOLS["counts_B0"], n))
    else:                                             # confounded: severity first, then bosentan
        n_ulc = rng.choice(POOLS["counts_all"], n)
    S = (n_ulc >= 3).astype(int)                      # severity = 3 or more ulcers (the stratification factor)
    if b_mode == "confounded":
        B = rng.binomial(1, np.where(S == 1, pB_severe, pB_mild))
    # 3. frailty (shared healing strength); severe patients heal slower in the confounded world
    Z = rng.gamma(1 / frailty, frailty, n) if frailty > 0 else np.ones(n)
    if b_mode == "confounded":
        Z = Z * np.where(S == 1, severe_slow, 1.0)
    # 4. sildenafil (A) vs placebo
    A = np.zeros(n, int)
    if randomise == "simple":
        A = rng.permutation(np.arange(n) % 2)
    else:                                             # 1:1 inside each bosentan stratum
        for b in (0, 1):
            idx = np.flatnonzero(B == b)
            A[idx] = rng.permutation(np.arange(len(idx)) % 2)
    # 5. patient multiplier on the healing speed
    effA = np.full(n, hr_A, float)
    if hr_A_severe is not None:
        effA[S == 1] = hr_A_severe                    # sildenafil works differently in severe patients (Task 8)
    mult = Z * effA ** A * hr_B ** B * hr_AxB ** (A * B)
    # 6. true healing visit of each ulcer (piecewise-constant hazard; inf = still open at W12)
    pid = np.repeat(np.arange(n), n_ulc)
    need = rng.exponential(1.0, pid.size) / mult[pid]          # "amount of hazard" this ulcer needs
    H = np.cumsum(np.asarray(base_h) * 4)                      # cumulative hazard at W4, W8, W12
    k = np.searchsorted(H, need)                               # 0/1/2 = healed by W4/W8/W12, 3 = not healed
    true_visit = np.where(k < 3, VISITS[np.minimum(k, 2)], np.inf)
    # 7. last assessed visit
    if dropout == "real":
        last = rng.choice(POOLS["last_weeks"], n)
    else:                                             # dropout model: after W4 and after W8
        open4 = np.zeros(n, bool); np.logical_or.at(open4, pid, true_visit > 4)
        open8 = np.zeros(n, bool); np.logical_or.at(open8, pid, true_visit > 8)
        mA = np.where(A == 1, drop_mult_A, 1.0)
        d4 = rng.random(n) < np.minimum(q4 * mA * np.where(open4, drop_mult_unhealed, 1.0), 1)
        d8 = rng.random(n) < np.minimum(q8 * mA * np.where(open8, drop_mult_unhealed, 1.0), 1)
        last = np.where(d4, 4, np.where(d8, 8, 12))
    last_u = last[pid]
    # 8. what the investigator sees
    if bug_ignore_last:                               # deliberately WRONG version, used only to test S4 (Task 6)
        e = (true_visit <= 12).astype(int)
    else:
        e = (true_visit <= last_u).astype(int)
    t = np.where(e == 1, true_visit, last_u).astype(float)
    still_open = np.bincount(pid, weights=(true_visit > last_u), minlength=n)
    new = rng.poisson(new_du_mean, n) if new_du_mean > 0 else np.zeros(n)
    return dict(n=n, pid=pid, A=A, B=B, S=S, n_ulc=n_ulc, last=last, last_u=last_u, t=t, e=e,
                count_end=still_open + new)


def v2_interaction_test(tr, adjust=False):
    """The SAME test as Section 9.2 (Cox with A, B, AxB, robust SE). adjust=True adds severity and A x severity."""
    pid = tr["pid"]
    A, B, S = tr["A"][pid], tr["B"][pid], tr["S"][pid]
    cols = [A, B, A * B] + ([S, A * S] if adjust else [])
    b, se, p, se_naive = cox_fit(tr["t"], tr["e"], np.column_stack(cols), pid)
    return np.exp(b[2]), p[2], b[2], se[2], se_naive[2]


def to_frame(tr):
    """Virtual trial as a DataFrame (for lifelines or for looking at it)."""
    pid = tr["pid"]
    return pd.DataFrame({"patient_id": pid, "A": tr["A"][pid], "B": tr["B"][pid], "time_weeks": tr["t"],
                         "event_healed": tr["e"], "last_visit": tr["last_u"]})


def v2_all_or_none(pid, e):
    """Among patients with 2+ ulcers: share where all ulcers healed or none healed (same check as Section 10.7)."""
    g = pd.DataFrame({"p": pid, "e": e}).groupby("p")["e"].agg(["mean", "size"])
    return g[g["size"] >= 2]["mean"].isin([0, 1]).mean()


# Proof 2: 20 random virtual trials of different sizes and worlds: fast Cox vs lifelines
chk_rng = np.random.default_rng(1)
diffs = []
for i in range(20):
    tr = make_trial(int(chk_rng.integers(60, 300)), chk_rng, hr_AxB=float(chk_rng.uniform(0.7, 3)),
                    dropout="model", drop_mult_unhealed=3)
    hr, p, *_ = v2_interaction_test(tr)
    df_ = to_frame(tr).assign(A_x_B=lambda d: d.A * d.B).drop(columns="last_visit")
    m = CoxPHFitter().fit(df_, "time_weeks", "event_healed", cluster_col="patient_id")
    diffs.append([abs(m.summary.loc["A_x_B", "exp(coef)"] - hr), abs(m.summary.loc["A_x_B", "p"] - p)])
print("largest difference over 20 trials: HR %.1e, p %.1e" % tuple(np.max(diffs, axis=0)))
t0 = time.time(); [v2_interaction_test(make_trial(83, chk_rng)) for _ in range(100)]
print(f"time per virtual trial of 83 patients: {(time.time() - t0) * 10:.1f} ms")
to_frame(make_trial(83, np.random.default_rng(SEED))).head()'''),
    md("""**Tool 2 result:** over 20 random virtual trials, the fast function and lifelines differ by less than 0.0001. One virtual trial of 83 patients takes a few milliseconds, so 2,000 trials take about 15 seconds. The table above shows the new column `last_visit` (needed for Task 6).

**Tool 3: calibration redone with the new tools.** Same idea as Section 10.7: first speed and frailty, then the factor that makes the Cox model **see** the real effects (Cox always sees a smaller effect than the one inside the generator, because of the shared healing strength: attenuation)."""),
    code(r'''# VERSION 2 - Tools, Tool 3: calibration
# Rerun of the code cells in Section 10.7 (speed/frailty search, then the factor) with 3 changes:
#   (1) generator version 2 and the fast Cox function
#   (2) 5 big virtual trials per factor instead of 3, factors in steps of 0.05 instead of 0.1
#   (3) the factor is interpolated to give exactly 2.45, instead of picking the closest value of a list
v2_real_pl0 = v2_ulc[(v2_ulc.A == 0) & (v2_ulc.B == 0)]
v2_target_healed = v2_real_pl0.healed_by_w12.mean()
v2_target_cluster = v2_all_or_none(v2_ulc.patient_id.values, v2_ulc.event_healed.values)
v2_best = None
for frailty in [0, 0.5, 1.0, 1.5, 2.0]:
    for speed in np.arange(0.06, 0.20, 0.01):
        v_ = make_trial(4000, np.random.default_rng(SEED), base_h=(speed,) * 3, frailty=frailty)
        dist = abs(v_["e"].mean() - v2_target_healed) + abs(v2_all_or_none(v_["pid"], v_["e"]) - v2_target_cluster)
        if v2_best is None or dist < v2_best[0]:
            v2_best = (dist, round(speed, 2), frailty)
_, V2_SPEED, V2_FRAILTY = v2_best
BASE = (V2_SPEED,) * 3
print(f"speed = {V2_SPEED} per week, frailty variance theta = {V2_FRAILTY}   (Section 10.7: 0.15 and 0.5)")

v2_calib = []
for factor in np.arange(1.20, 1.61, 0.05):
    hr = {k: np.exp(np.log(v) * factor) for k, v in REAL_HR.items()}
    seen = [v2_interaction_test(make_trial(4000, np.random.default_rng(SEED + s), base_h=BASE, frailty=V2_FRAILTY,
                                           hr_A=hr["A"], hr_B=hr["B"], hr_AxB=hr["AxB"]))[0] for s in range(5)]
    v2_calib.append({"factor": round(factor, 2), "generator AxB": hr["AxB"], "Cox sees (geometric mean of 5)": np.exp(np.mean(np.log(seen)))})
v2_calib = pd.DataFrame(v2_calib)
V2_FACTOR = float(np.interp(np.log(2.45), np.log(v2_calib["Cox sees (geometric mean of 5)"]), v2_calib["factor"]))

def gen(hr_seen):
    """Convert an HR 'as the Cox model sees it' into the HR to put inside the generator."""
    return float(np.exp(V2_FACTOR * np.log(hr_seen)))

V2_GEN = {k: gen(v) for k, v in REAL_HR.items()}
print(v2_calib.round(3).to_string(index=False))
print(f"\nfactor = {V2_FACTOR:.3f} (Section 10.7: 1.4); generator effects:", {k: round(v, 2) for k, v in V2_GEN.items()})

# S1 and S2 again with the new generator (rerun of the code cell in Section 10.8, S1/S2 part)
v2_big = make_trial(5000, np.random.default_rng(SEED), base_h=BASE, frailty=V2_FRAILTY,
                    hr_A=V2_GEN["A"], hr_B=V2_GEN["B"], hr_AxB=V2_GEN["AxB"])
v2_s1 = pd.DataFrame({"real %": v2_ulc.groupby(["A", "B"])["event_healed"].mean() * 100,
                      "virtual %": to_frame(v2_big).groupby(["A", "B"])["event_healed"].mean() * 100}).round(1)
v2_s1.index = ["placebo / no bosentan", "placebo / bosentan", "sildenafil / no bosentan", "sildenafil / bosentan"]
v2_s1["difference"] = v2_s1["virtual %"] - v2_s1["real %"]
v2_real_c = v2_all_or_none(v2_ulc.patient_id.values, v2_ulc.event_healed.values) * 100
v2_virt_c = v2_all_or_none(v2_big["pid"], v2_big["e"]) * 100
print("\n", v2_s1)
print(f"S1: {'PASS' if (v2_s1.difference.abs() <= 10).all() else 'FAIL'};  "
      f"S2 all-or-none real {v2_real_c:.1f}%, virtual {v2_virt_c:.1f}%: {'PASS' if abs(v2_virt_c - v2_real_c) <= 10 else 'FAIL'}")
WORLD = dict(base_h=BASE, frailty=V2_FRAILTY, hr_A=V2_GEN["A"], hr_B=V2_GEN["B"])   # the calibrated world, H false'''),
    md("""**Tool 3 result:** speed 0.15 per week and frailty 0.5, the same as Section 10.7. The factor is **1.36** (Section 10.7 picked 1.4 from a coarser list), so the generator uses an interaction of **3.38** inside each patient to make the Cox model see **2.45**. S1 and S2 still PASS with the new generator (all 4 groups within about 5 points; all-or-none 57% virtual vs 50% real).

> **Why does Cox see a smaller effect? (attenuation, a small dummy)**
> ```
> 2 kinds of patients, half each: fast healers (Z = 2), slow healers (Z = 0.5); sildenafil doubles everybody's speed (HR 2)
> later visits: in the sildenafil arm the fast healers are ALREADY healed, so the open ulcers are mostly slow healers
>               -> at late visits sildenafil "looks" less good than 2  -> the HR Cox sees is about 1.7
> ```
> This is why the generator effect must be bigger than the effect we want Cox to see."""),
    md(task_head(6, "B", "Fix S4 so that it checks \"no healing after the last visit\" directly, and explain the results, including the calibrated ones.") + """**The problem with S4 in Section 10.8.** S4 checked "times are only 4, 8, 12" and "healed times are 12 or less". Both are true **because the code forces them** (it rounds to a visit and stops at 12). So S4 **could never fail**. A check that cannot fail tells us nothing.

**The fix.** The new generator returns the last visit of every ulcer, so S4 now checks ulcer by ulcer:

```
1. healed ulcer      ->  healing visit <= last visit of its patient   (no healing seen after the patient left)
2. censored ulcer    ->  time == last visit                            (censored exactly when we stopped watching)
3. times only 4, 8, 12          4. 1 to 8 ulcers per patient
```

I run it on (a) the **real data**, (b) the **null** generator (H false), (c) the **calibrated** generator (H true, 2.45), and (d) a **broken** generator on purpose (`bug_ignore_last=True`: it lets ulcers heal after the patient left), to prove that the check **can** fail."""),
    code(r'''# VERSION 2 - Task 6: S4 checked directly (replaces the S4 part of the code cell in Section 10.8)
def S4_check(t, e, last_u, pid):
    """Direct S4 checks on one dataset (arrays at ulcer level). Returns a dict of True/False."""
    t, e, last_u = np.asarray(t, float), np.asarray(e), np.asarray(last_u, float)
    n_per_patient = pd.Series(pid).value_counts()
    return {"healed -> visit <= last visit": bool((t[e == 1] <= last_u[e == 1]).all()),
            "censored -> time == last visit": bool((t[e == 0] == last_u[e == 0]).all()),
            "times only 4/8/12": bool(np.isin(t, [4, 8, 12]).all()),
            "1 to 8 ulcers per patient": bool(n_per_patient.between(1, 8).all()),
            "ulcers healed after last visit (count)": int((t[e == 1] > last_u[e == 1]).sum())}

s4_rng = np.random.default_rng(SEED + 7)
null_tr = make_trial(5000, s4_rng, **WORLD)
cal_tr = make_trial(5000, s4_rng, **{**WORLD, "hr_AxB": V2_GEN["AxB"]})
bug_tr = make_trial(5000, s4_rng, **{**WORLD, "hr_AxB": V2_GEN["AxB"]}, bug_ignore_last=True)
s4 = pd.DataFrame({
    "real data": S4_check(v2_ulc.time_weeks, v2_ulc.event_healed, v2_ulc.last_assessed_week, v2_ulc.patient_id),
    "null generator": S4_check(null_tr["t"], null_tr["e"], null_tr["last_u"], null_tr["pid"]),
    "calibrated generator": S4_check(cal_tr["t"], cal_tr["e"], cal_tr["last_u"], cal_tr["pid"]),
    "BROKEN generator (test)": S4_check(bug_tr["t"], bug_tr["e"], bug_tr["last_u"], bug_tr["pid"]),
})
V2_S4 = bool(s4.loc[s4.index[:4], ["null generator", "calibrated generator"]].all().all())
print(s4.to_string())
print("\nS4:", "PASS" if V2_S4 else "FAIL")'''),
    md(cont(6, "a check the code does NOT force: the censoring pattern") + """S4 above passes partly because step 8 of the generator enforces it. A more useful realism check compares things that are **not** written into the code: how many patients leave at W4 / W8 / W12, and how many ulcers end censored (never seen healed)."""),
    code(r'''# VERSION 2 - Task 6 (continued): censoring pattern, real vs virtual
def censor_profile(last, e, n_patients):
    lw = pd.Series(last).value_counts(normalize=True).reindex([4, 8, 12]).fillna(0) * 100
    return {"% patients last seen W4": lw[4], "% last seen W8": lw[8], "% last seen W12": lw[12],
            "% ulcers censored": 100 * (1 - np.mean(e)), "patients": n_patients}

prof = pd.DataFrame({
    "real": censor_profile(patients.last_assessed_week, v2_ulc.event_healed, len(patients)),
    "null generator": censor_profile(null_tr["last"], null_tr["e"], null_tr["n"]),
    "calibrated generator": censor_profile(cal_tr["last"], cal_tr["e"], cal_tr["n"]),
}).round(1)
print(prof)'''),
    md(cont(6, "results explained") + """| Dataset | No healing after the last visit | Censored exactly at the last visit | Ulcers healed after the last visit |
|---|---|---|---|
| Real data | True | True | 0 |
| Null generator (5,000 patients) | True | True | 0 |
| Calibrated generator (5,000 patients) | True | True | 0 |
| **Broken generator** | **False** | True | **213** |

- **Real data:** no ulcer healed after its patient's last visit, and every censored ulcer is censored exactly at the last visit. The real data are consistent.
- **Null and calibrated generators:** all checks pass. **S4 PASS**, now with a check that means something.
- **Broken generator:** the new S4 **catches the bug** (213 ulcers "healed" after the patient left). So the check is no longer always true: it **can** fail.
- **Honest note:** the generators pass because step 8 of the generator enforces the rule. So S4 checks that **the code does what it says**, not that the virtual patients are realistic.
- **The censoring pattern (not forced by the code):** patients last seen at W4 / W8 / W12: real 3.6 / 6.0 / 90.4%, virtual about 3 / 6 / 90%, because the last visits are copied from real patients. Censored ulcers: **27.9%** calibrated vs **28.6%** real (very close). In the null world it is 33.3%: without the interaction fewer sildenafil + bosentan ulcers heal. This is expected, not a defect.""" + task_end(6)),
]

# ---------------- Task 4 and Task 5 (after the old S3 / power cell, cell 75)
INS[75] = [
    md(task_head(4, "B", "Rerun S3 with at least 2,000 trials, so we know whether the 8% false-alarm rate is real or noise.") + """**The question.** In Section 10.9, 300 virtual trials **without** any interaction gave p < 0.05 in **8.0%** (24 of 300). A fair test gives 5%. Is 8% a real problem of the test, or bad luck with only 300 trials?

**The idea.** A simulated rate is itself an estimate. Counting "p < 0.05" in R trials is like tossing a coin R times, so the rate has its own noise, the **Monte-Carlo standard error** (MC-SE: how much the simulated rate moves if we repeat the whole simulation):

```
MC-SE = sqrt( rate x (1 - rate) / R )

Section 10.9:  24 of R = 300  -> rate 0.080
               MC-SE  = sqrt(0.08 x 0.92 / 300) = 0.0157
               95% CI = 8.0 +/- 1.96 x 1.57 = 4.9% to 11.1%   <- CONTAINS 5%: with 300 trials, 8% could be noise

with R = 2,000: a fair test would land in 5.0 +/- 1.96 x sqrt(0.05 x 0.95 / 2000) = 4.0% to 6.0%
                so a rate above about 6% would now be a REAL problem
```

**What I run:** 2,000 virtual trials of 83 patients in the calibrated world **without** interaction (true interaction = 1), each analysed with the same Cox interaction test (fast version)."""),
    code(r'''# VERSION 2 - Task 4: S3 with 2,000 trials
# Rerun of the "H false" part of the code cell in Section 10.9 with 3 changes:
#   (1) 2,000 trials instead of 300, (2) generator version 2 + fast Cox, (3) Monte-Carlo SE and Wilson CI printed
def rejection_rate(pvals, alpha=0.05):
    """Rate of p < alpha with its Monte-Carlo SE and Wilson 95% CI (in %)."""
    k, R = int((np.asarray(pvals) < alpha).sum()), len(pvals)
    lo, hi = proportion_confint(k, R, method="wilson")
    return {"rate %": 100 * k / R, "MC-SE %": 100 * np.sqrt(k / R * (1 - k / R) / R), "CI low %": 100 * lo,
            "CI high %": 100 * hi, "trials": R}

def run_trials(R, n, rng, adjust=False, **world):
    """Run R virtual trials; return the arrays of observed interaction HR, p, log-HR, robust SE, naive SE."""
    out = np.array([v2_interaction_test(make_trial(n, rng, **world), adjust=adjust) for _ in range(R)])
    return dict(hr=out[:, 0], p=out[:, 1], b=out[:, 2], se=out[:, 3], se_naive=out[:, 4])

t0 = time.time()
null83 = run_trials(2000, 83, np.random.default_rng(SEED), **WORLD)
S3_res = rejection_rate(null83["p"])
print(f"2,000 null trials of 83 patients ({time.time() - t0:.0f} s)")
print({k: round(v, 2) for k, v in S3_res.items()})
print(f"naive (non-robust) SE would give: {rejection_rate(2 * stats.norm.sf(np.abs(null83['b'] / null83['se_naive'])))['rate %']:.1f}%")

R_axis = np.arange(1, len(null83["p"]) + 1)
running = np.cumsum(null83["p"] < 0.05) / R_axis * 100
band = 1.96 * np.sqrt(0.05 * 0.95 / R_axis) * 100
with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.2, 3))
    ax.plot(R_axis, running, color=PURPLE, label="running false-alarm rate")
    ax.fill_between(R_axis, 5 - band, 5 + band, color="green", alpha=.15, label="a fair 5% test (95% band)")
    ax.axvline(300, ls=":", color="black"); ax.text(320, 13.5, "Section 10.9\n(300 trials)", fontsize=7)
    ax.set(ylim=(0, 16), xlabel="number of virtual trials", ylabel="% with p < 0.05", title="Does the rate settle at 5%?")
    ax.legend(frameon=False, fontsize=6, loc="lower right")
    v2_save(fig, "v2_t4_running_rate")
    fig, ax = plt.subplots(figsize=(4.2, 3))
    ax.hist(null83["p"], bins=20, color=PURPLE, alpha=.7, edgecolor="white")
    ax.axhline(len(null83["p"]) / 20, color="red", ls="--", label="flat = fair test")
    ax.set(xlabel="p-value of the interaction test", ylabel="trials", title="p-values when H is false")
    ax.legend(frameon=False, fontsize=7)
    v2_save(fig, "v2_t4_pvalue_hist")'''),
    md(f"""{side(("v2_t4_running_rate.png", "<b>Fig 4a</b> (Step 4.2): the false-alarm rate as trials are added."),
                ("v2_t4_pvalue_hist.png", "<b>Fig 4b</b> (Step 4.2): the 2,000 p-values. A fair test gives a flat histogram."))}

**Step 4.3: result.** With **2,000** trials the false-alarm rate is **8.25%** (MC-SE 0.62 points), **95% CI 7.1% to 9.5%**.

| | Section 10.9 | Task 4 |
|---|---|---|
| trials | 300 | **2,000** |
| false alarms | 8.0% | **8.25%** |
| 95% CI of the rate | 4.9% to 11.1% (contains 5%) | **7.1% to 9.5%** (does not contain 5%) |
| S3 (3% to 7%) | FAIL, but not proven | **FAIL, proven** |

**In simple words:** the 8% was **real**, not noise. Fig 4a shows why 300 trials could not decide: after 300 trials the running rate still jumps up and down; it settles after about 1,000 trials, above the green "fair" band. Fig 4b: the p-values are flat in the middle, but the first bar (p < 0.05) is too tall. The test is "too optimistic": about 1 false alarm in 12 instead of 1 in 20. Without the robust SE (naive Cox SE) it would be much worse, about 13%.

**Step 4.4: why is the test too optimistic? Two checks.**
- **Check 1: does it go away with more patients?** The robust (sandwich) SE is known to be too small when there are few clusters (few patients). If this is the reason, the problem should shrink with 200 or 400 patients.
- **Check 2: is it the ties?** Healing is only seen at 3 visits, so most ulcers share the same 3 times. On the **same** virtual trials I compare (a) the test used everywhere (lifelines formula, Efron), (b) a robust SE that groups the ulcers healed at the same visit (Breslow residuals), (c) the same trial with the healing times spread inside each 4-week interval (no ties; only a diagnostic, impossible with real data)."""),
    code(r'''# VERSION 2 - Task 4, Step 4.4, check 1: the same null world with 200 and 400 patients (1,000 trials each)
persist = []
for n_ in [200, 400]:
    res = run_trials(1000, n_, np.random.default_rng(SEED + n_), **WORLD)
    persist.append({"patients": n_, **rejection_rate(res["p"])})
persist = pd.DataFrame([{"patients": 83, **S3_res}] + persist)
print(persist.round(2).to_string(index=False))'''),
    code(r'''# VERSION 2 - Task 4, Step 4.4, check 2: is it the tied visit times? (2,000 null trials, 3 ways to compute z)
def cox_breslow_robust(t, e, X, cluster):
    """Cox with Breslow ties and tie-grouped score residuals (textbook Lin-Wei sandwich)."""
    X = np.asarray(X, float); n, p = X.shape; b = np.zeros(p)
    times = np.unique(t[e == 1]); R_ = [t >= s for s in times]; D_ = [(t == s) & (e == 1) for s in times]
    for _ in range(30):
        r = np.exp(X @ b); U = np.zeros(p); I = np.zeros((p, p))
        for R, D in zip(R_, D_):
            d = D.sum(); S0 = r[R].sum(); S1 = r[R] @ X[R]; S2 = (X[R] * r[R, None]).T @ X[R]
            U += X[D].sum(0) - d * S1 / S0; I += d * (S2 / S0 - np.outer(S1, S1) / S0**2)
        step = np.linalg.solve(I, U); b = b + step
        if np.abs(step).max() < 1e-9: break
    r = np.exp(X @ b); res = np.zeros((n, p))
    for R, D in zip(R_, D_):
        d = D.sum(); S0 = r[R].sum(); xbar = r[R] @ X[R] / S0
        res[D] += X[D] - xbar                                  # the ulcers that healed at this visit
        res[R] -= d * (r[R, None] / S0) * (X[R] - xbar)        # everybody at risk shares the expected part
    V = np.linalg.inv(I); Ug = np.zeros((cluster.max() + 1, p)); np.add.at(Ug, cluster, res)
    return b, np.sqrt(np.diag(V @ Ug.T @ Ug @ V))

tie_rng = np.random.default_rng(SEED + 1)
zs = {"(a) lifelines formula, Efron": [], "(b) Breslow, tie-grouped residuals": [], "(c) no ties (diagnostic)": []}
for _ in range(2000):
    tr = make_trial(83, tie_rng, **WORLD)
    pid = tr["pid"]; X = np.column_stack([tr["A"][pid], tr["B"][pid], tr["A"][pid] * tr["B"][pid]])
    b, se, _, _ = cox_fit(tr["t"], tr["e"], X, pid); zs["(a) lifelines formula, Efron"].append(b[2] / se[2])
    b2, se2 = cox_breslow_robust(tr["t"], tr["e"], X, pid); zs["(b) Breslow, tie-grouped residuals"].append(b2[2] / se2[2])
    t_spread = np.where(tr["e"] == 1, tr["t"] - tie_rng.uniform(0, 4, tr["t"].size), tr["t"])
    b3, se3, _, _ = cox_fit(t_spread, tr["e"], X, pid); zs["(c) no ties (diagnostic)"].append(b3[2] / se3[2])
tie_tab = pd.DataFrame([{"method": k, **rejection_rate(2 * stats.norm.sf(np.abs(v))), "SD of z (fair = 1)": np.std(v)}
                        for k, v in zs.items()])
print(tie_tab.round(3).to_string(index=False))'''),
    md(cont(4, "Step 4.4 results") + """| Check | Result | Meaning |
|---|---|---|
| 1. more patients | **8.3%** at 83, **7.2%** at 200, **6.8%** at 400 | the excess **shrinks** as the trial grows: the known small-sample problem of the sandwich SE. The interaction is estimated mainly from the small placebo + bosentan group (13 patients in SEDUCE) |
| 2. ties | SD of z: (a) **1.115** (7.3%), (b) 1.080 (6.6%), (c) 1.086 (6.9%) | grouping the tied healings correctly gives about the same as having no ties. So about **a third** of the excess comes from how lifelines treats the tied visit times, the rest from the small number of patients |

> **What "SD of z" tells us (dummy):** if the SE is right, z = estimate / SE has SD 1 and |z| > 1.96 happens 5% of the time.
> ```
> SE 10% too small  ->  z 10% too big  ->  SD of z = 1.10
> P(|z| > 1.96) becomes P(|N(0,1)| > 1.96 / 1.10) = P(|N(0,1)| > 1.78) = 7.5 %
> ```
> So a robust SE only about 10% too small turns 5% false alarms into about 7.5%.

**In simple words:** in a trial of SEDUCE size, a "p = 0.05" from this interaction test is really closer to p = 0.08, and our observed p = 0.08 is really closer to p = 0.12. **Fixes for a future analysis:** a tie-aware robust SE (Breslow residuals, or a discrete-time model with one row per ulcer per 4-week interval), a small-sample correction of the sandwich SE, or a **permutation test** (shuffle the sildenafil labels inside the bosentan groups and recompute z). The simplest practical fix: use the simulated cut-off |z| > 2.19 (= 1.96 x 1.115) instead of 1.96.""" + task_end(4)),
    md(task_head(5, "B", "Replace the single 2.45 scenario with a grid of effect sizes and sample sizes, and give a power table.") + """**The question.** Section 10.9 tested only one effect size (2.45, the value we observed). But the true effect is unknown (CI 0.90 to 6.72). How much power (the chance to find the effect if it is real) does a trial have for **each** plausible effect and **each** trial size?

**The grid.**
- effect sizes (interaction HR **as the Cox model sees it**): **1.0** (= false alarms), **1.5, 2.0, 2.45, 3.0**. Each is converted to the generator with the factor of Tool 3.
- trial sizes: **83** (SEDUCE), **120** (SEDUCE plan), **200, 300, 400, 600** patients.
- 1,000 virtual trials per cell (the null cell at 83 reuses the 2,000 of Task 4). MC-SE is at most 1.6 points per cell.

This cell takes about 5 minutes."""),
    code(r'''# VERSION 2 - Task 5: power grid
# Rerun of the "H true" part of the code cell in Section 10.9 with 3 changes:
#   (1) 5 effect sizes instead of 2.45 only, (2) 1,000 trials per cell instead of 300, (3) generator v2 + fast Cox
HR_GRID = [1.0, 1.5, 2.0, 2.45, 3.0]
N_GRID = [83, 120, 200, 300, 400, 600]
t0 = time.time()
power_rows = []
grid_rng = np.random.default_rng(SEED + 5)
for n_ in N_GRID:
    for h in HR_GRID:
        res = null83 if (h == 1.0 and n_ == 83) else run_trials(1000, n_, grid_rng, **{**WORLD, "hr_AxB": gen(h)})
        rr = rejection_rate(res["p"])
        power_rows.append({"patients": n_, "true interaction HR": h, "power %": rr["rate %"], "MC-SE %": rr["MC-SE %"],
                           "median observed HR": np.median(res["hr"])})
    print(f"n = {n_} done ({time.time() - t0:.0f} s)")
power_long = pd.DataFrame(power_rows)
power_table = power_long.pivot(index="patients", columns="true interaction HR", values="power %").round(1)
print("\nPOWER TABLE (% of trials with p < 0.05; column 1.0 = false alarms)")
print(power_table)'''),
    code(r'''# VERSION 2 - Task 5 (continued): hand check with a formula, patients needed for 80%, figure
# formula: SE of the log interaction falls like 1/sqrt(n); observed SE at 83 patients = 0.514 (Section 9.2)
SE83 = cph_int.summary.loc["A_x_B", "se(coef)"]
def approx_power(h, n_):
    return 100 * stats.norm.cdf(abs(np.log(h)) / (SE83 * np.sqrt(83 / n_)) - 1.96)
approx = pd.DataFrame({h: [approx_power(h, n_) for n_ in N_GRID] for h in HR_GRID[1:]}, index=N_GRID).round(1)
print("formula (no simulation):\n", approx)

def n_for_80(h):
    """Smallest n with 80% power, by linear interpolation in the simulated table."""
    col = power_table[h].values
    if col.max() < 80: return np.nan
    i = np.argmax(col >= 80)
    return N_GRID[0] if i == 0 else N_GRID[i - 1] + (80 - col[i - 1]) * (N_GRID[i] - N_GRID[i - 1]) / (col[i] - col[i - 1])
print("\npatients needed for 80% power:", {h: (round(n_for_80(h)) if not np.isnan(n_for_80(h)) else "> 600") for h in HR_GRID[1:]})

with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.4, 3.1))
    for c, h in zip(plt.cm.viridis(np.linspace(0, .9, len(HR_GRID))), HR_GRID):
        d = power_long[power_long["true interaction HR"] == h]
        ax.errorbar(d.patients, d["power %"], yerr=1.96 * d["MC-SE %"], marker="o", ms=3, color=c, capsize=2, label=f"true HR {h}")
    ax.axhline(80, ls="--", color="green"); ax.axhline(5, ls=":", color="red"); ax.axvline(83, ls=":", color="grey")
    ax.set(xlabel="patients in the trial", ylabel="power % (p < 0.05)", title="Power to detect sildenafil x bosentan", ylim=(0, 100))
    ax.legend(frameon=False, fontsize=6)
    v2_save(fig, "v2_t5_power_curves")'''),
    md(f"""{one("v2_t5_power_curves.png", "<b>Fig 5a</b> (Task 5): one line per true effect size; bars = 95% Monte-Carlo interval.", 380)}

**The power table** (code cell above; % of 1,000 virtual trials with p < 0.05):

| patients \\ true interaction HR | 1.0 (false alarms) | 1.5 | 2.0 | 2.45 | 3.0 |
|---|---|---|---|---|---|
| **83** (SEDUCE) | 8.2 | 20.1 | 37.7 | **54.1** | 67.4 |
| 120 (SEDUCE plan) | 7.6 | 20.9 | 48.7 | 68.5 | 80.8 |
| 200 | 6.1 | 32.2 | 67.8 | 86.4 | 94.2 |
| 300 | 5.6 | 41.9 | **83.5** | 96.4 | 99.4 |
| 400 | 4.7 | 55.8 | 92.4 | 98.5 | 100 |
| 600 | 6.3 | 69.8 | 97.9 | 100 | 100 |

**Patients needed for 80% power:** about **170** if the true interaction is 2.45, about **280** if it is 2.0, **more than 600** if it is 1.5.

**In simple words:**
- **At 83 patients the trial was badly underpowered for H:** 20% power if the truth is 1.5, 38% if 2.0, 54% if 2.45. Even if H were true with the size we saw, a trial like SEDUCE would miss it about half of the time. (Section 10.9 said 60% with 300 trials; with 1,000 trials it is 54%.)
- **2.45 is probably too optimistic** (winner's curse, [Task 9](#task-9)), so a realistic planning number is **about 300 patients**.
- The column 1.0 shows the false alarms of Task 4 again: 8.2% at 83, about 5-6% from 300 patients. So at small sizes part of the "power" is the test being too optimistic.

> **Hand check: the power of an interaction (no simulation)**
> ```
> SE(log interaction) at 83 patients = 0.51 (Section 9.2);  true HR 2.0 -> ln 2.0 = 0.69
> power at 83   = Phi(0.69 / 0.51 - 1.96) = Phi(-0.60) = 27 %
> for 80 % we need ln HR / SE >= 1.96 + 0.84 = 2.80  ->  SE <= 0.69 / 2.80 = 0.25
> SE falls like 1/sqrt(n):  n = 83 x (0.51 / 0.25)^2 = 83 x 4.2 = about 350 patients
> ```
> The formula (printed above) gives the same picture with slightly lower power. The simulation is more honest: it includes clustering, ties, dropouts and the slightly optimistic test. An interaction is expensive: its variance is the **sum** of the variances of two subgroup effects.""" + task_end(5)),
]

# ---------------- Part C: new Section 10.13 (after the web app section, cell 81)
INS[81] = [
    md(f"""<h2 style="color: red;">10.13 Use the generator to explore H (email Part C)</h2>

In Part B the generator became stronger (fast Cox, 2,000 trials, direct S4). Now I use it to ask **"what if" questions about H** that the real 83 patients cannot answer: what power do realistic scenarios give (Task 7), can confounding create a fake interaction (Task 8), is our 2.45 inflated (Task 9), which design is best (Task 10), and do the answers survive another generator (Task 11).

All tasks use the tools of [Version 2 tools](#v2-tools) and the calibrated world of Tool 3.""", box=False),
    md(task_head(7, "C", "Four-cell scenarios: define the healing % in each group (A/Placebo × B/no B) from plausible published values, and report the power each scenario gives.") + f"""**The question.** HRs are hard to imagine. A doctor thinks in **% of DUs healed at week 12** in four groups:

```
                  no bosentan     bosentan
 placebo             p00             p01
 sildenafil          p10             p11
```

H is about the **extra** gain of sildenafil in the bosentan column. For each scenario I write the 4 % from published values, convert them into the generator, and simulate the power.

**Where the numbers come from**

| Source | Value used |
|---|---|
| SEDUCE Figure 2 (Task 2, crop 2d, page 5) | placebo 66%, sildenafil 78% at W12 |
| SEDUCE bosentan subgroup (Task 2, crop 2c, page 4) | HR 1.75 for sildenafil in bosentan users |
| Korn 2004 (RAPIDS-1), quoted on page 5 (Task 3, crop 3a) | about 30% of DUs healed at 3 months on placebo; the SEDUCE plan assumed 30% -> 50% (crop 3f) |
| RAPIDS-2 (Matucci-Cerinic 2011), quoted on page 1 (Task 1, crop 1c) | bosentan alone does **not** speed up healing, so I keep placebo + bosentan = placebo without bosentan (except scenario 2) |
| My synthetic data (Tool 3) | 73 / 56 / 72 / 85 % |

| Scenario | p00 | p01 | p10 | p11 | Story |
|---|---|---|---|---|---|
| 0. no synergy | 66 | 66 | 78 | 78 | sildenafil helps everybody the same (the paper overall). H false |
| 1. paper's subgroup | 66 | 66 | 71 | 85 | HR about 1.15 without bosentan, 1.75 with (the paper's subgroup) |
| 2. like my data | 73 | 56 | 72 | 85 | bosentan users heal worse on placebo (sicker); sildenafil only works with bosentan |
| 3. old placebo rate | 30 | 30 | 30 | 50 | 30% placebo (Korn); the planned +20 points, only with bosentan |
| 4. high placebo rate | 66 | 66 | 66 | 86 | 66% placebo (SEDUCE); the same +20 points, only with bosentan |

> **From "% healed" to the generator, by hand**
>
> Without frailty, a constant hazard lambda gives P(healed by 12) = 1 - e^(-12 lambda), so **lambda = -ln(1 - p) / 12**.
> ```
> scenario 4:  p00 = 0.66 -> lambda = -ln(0.34)/12 = 0.0899      p11 = 0.86 -> lambda = -ln(0.14)/12 = 0.1638
>              p01 = p10 = 0.66 -> 0.0899
>              interaction HR = (lambda11 / lambda01) / (lambda10 / lambda00) = (0.1638 / 0.0899) / 1 = 1.82
> scenario 3:  p00 = 0.30 -> 0.0297    p11 = 0.50 -> 0.0578     interaction HR = 0.0578 / 0.0297 = 1.94
> ```
> The same +20 points give a **different HR**. With the frailty of the generator (strength Z with variance theta) the formula becomes P = 1 - (1 + theta x H12)^(-1/theta), so **H12 = ((1 - p)^(-theta) - 1) / theta**. The code uses this exact version, and checks it on 20,000 virtual patients."""),
    code(r'''# VERSION 2 - Task 7: four-cell scenarios -> generator -> power at 83, 200, 400 patients (1,000 trials each)
def H12_from_pct(p, theta=V2_FRAILTY):
    """Cumulative hazard at W12 (patient level) giving a share p of ulcers healed by W12 under gamma frailty."""
    return ((1 - p) ** (-theta) - 1) / theta if theta > 0 else -np.log(1 - p)

SCEN = {"0. no synergy": (66, 66, 78, 78), "1. paper's subgroup": (66, 66, 71, 85),
        "2. like my data": (73, 56, 72, 85), "3. old placebo rate": (30, 30, 30, 50),
        "4. high placebo rate": (66, 66, 66, 86)}

def scenario_world(p00, p01, p10, p11):
    H = {k: H12_from_pct(v / 100) for k, v in dict(p00=p00, p01=p01, p10=p10, p11=p11).items()}
    return dict(base_h=(H["p00"] / 12,) * 3, frailty=V2_FRAILTY, hr_A=H["p10"] / H["p00"], hr_B=H["p01"] / H["p00"],
                hr_AxB=H["p11"] * H["p00"] / (H["p10"] * H["p01"]))

def simple_int_hr(p00, p01, p10, p11):
    lam = lambda p: -np.log(1 - p / 100)
    return (lam(p11) / lam(p01)) / (lam(p10) / lam(p00))

t0 = time.time()
c7_rng = np.random.default_rng(SEED + 70)
c7_rows = []
for name, cells in SCEN.items():
    w = scenario_world(*cells)
    chk = to_frame(make_trial(20000, c7_rng, **w, dropout="model", q4=0, q8=0))     # everybody followed to W12
    got = (chk.groupby(["A", "B"]).event_healed.mean() * 100).round(0).astype(int).tolist()
    row = {"scenario": name, "cells p00/p01/p10/p11": "/".join(map(str, cells)), "virtual check": "/".join(map(str, got)),
           "interaction HR (by hand)": simple_int_hr(*cells)}
    for n_ in [83, 200, 400]:
        row[f"power n={n_} %"] = rejection_rate(run_trials(1000, n_, c7_rng, **w)["p"])["rate %"]
    c7_rows.append(row)
    print(name, f"({time.time() - t0:.0f} s)")
c7 = pd.DataFrame(c7_rows)
print(c7.round(2).to_string(index=False))

with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    x = np.arange(len(c7)); wbar = 0.26
    for i, (n_, c) in enumerate(zip([83, 200, 400], ["#b39ddb", "#7e57c2", "#4527a0"])):
        ax.bar(x + (i - 1) * wbar, c7[f"power n={n_} %"], wbar, color=c, label=f"{n_} patients")
    ax.axhline(80, ls="--", color="green"); ax.axhline(5, ls=":", color="red")
    ax.set_xticks(x); ax.set_xticklabels([s.split(". ")[0] for s in c7.scenario])
    ax.set(xlabel="scenario", ylabel="power %", title="Four-cell scenarios: power to detect H", ylim=(0, 100))
    ax.legend(frameon=False, fontsize=6)
    v2_save(fig, "v2_t7_scenarios")'''),
    md(f"""{one("v2_t7_scenarios.png", "<b>Fig 7a</b> (Task 7): power of each scenario at 83, 200, 400 patients (scenario numbers as in the table above).", 380)}

| Scenario | 4 cells (%) | virtual check | interaction HR | power 83 | power 200 | power 400 |
|---|---|---|---|---|---|---|
| 0. no synergy | 66/66/78/78 | 65/67/78/78 | 1.00 | 6.7 | 5.0 | 6.1 |
| 1. paper's subgroup | 66/66/71/85 | 66/66/72/84 | 1.53 | **20.4** | 35.3 | 57.0 |
| 2. like my data | 73/56/72/85 | 73/56/71/85 | 2.38 | 55.1 | 86.3 | 99.0 |
| 3. old placebo rate | 30/30/30/50 | 30/30/30/50 | 1.94 | 23.7 | 45.6 | 71.1 |
| 4. high placebo rate | 66/66/66/86 | 66/66/66/86 | 1.82 | 32.5 | 59.5 | 85.8 |

**In simple words:**
- **The generator reproduces every scenario** within 1-2 points (column "virtual check").
- **Scenario 0 (no synergy):** 5-7% "power" = only false alarms, as it should be.
- **Scenario 1 (the paper's own subgroup, interaction about 1.5):** only **20% power at 83 patients** and 57% at 400. If the paper's subgroup result were the truth, SEDUCE had about **1 chance in 5** to show H.
- **Scenario 2 (like my data, about 2.4):** 55% at 83, 86% at 200. Only a strong synergy plus sicker bosentan users gives a reasonable chance.
- **Scenarios 3 vs 4 (the same +20 points, only with bosentan):** with a 30% placebo rate the power is 24 / 46 / 71%; with 66% it is **higher**, 33 / 60 / 86%, although the HR is smaller (1.82 vs 1.94). Reason: with high healing there are many more healing **events**, and the precision of the Cox test depends on the number of events.
- **Lesson for the paper's explanation** (Task 3, limitation 1): "the placebo healed too well" is only half true. A high placebo rate does not by itself lower the power; what hurt SEDUCE is that the sildenafil gain was smaller than planned (66% -> 78%, HR 1.33, instead of the planned HR 1.74) and that there were fewer patients than planned.""" + task_end(7)),
    md(task_head(8, "C", "Confounding: make sicker patients more likely to take B, set the true interaction to 1, and report how often a \"significant\" interaction appears.") + """**The question.** Bosentan was **not** given by a coin toss. Doctors give it to patients with more severe ulcer disease (it is approved to prevent new DUs). If sicker patients take bosentan more, can the interaction test say "sildenafil works better with bosentan" **although there is no true interaction**? (confounding (a third thing, here severity, that is linked to both bosentan and healing))

**The world I build** (true interaction = 1, bosentan itself does nothing):

```
 severity S = 3 or more ulcers at entry (31% of patients)
 P(bosentan | severe) = 65%,  P(bosentan | not severe) = 20%      -> about 34% overall, like the trial
 severe patients heal slower (healing strength x 0.5)
 sildenafil: randomised 1:1 (as in the trial)
```

Four versions, 2,000 trials of 83 patients each (the same seed, so the same virtual patients):

| | World | Analysis |
|---|---|---|
| 8a | bosentan random (reference) | standard interaction test |
| 8b | bosentan given to sicker patients; sildenafil effect the **same** for all (HR 1.33) | standard |
| 8c | bosentan given to sicker patients; sildenafil works **better in severe patients** (HR 2.0 severe, 1.0 others), nothing to do with bosentan | standard |
| 8d | the same world as 8c | **adjusted** for severity (adds severity and sildenafil x severity) |

Then 8c and 8d again with 300 patients."""),
    code(r'''# VERSION 2 - Task 8: confounding by indication (true sildenafil x bosentan interaction = 1 in every world)
CONF = dict(base_h=BASE, frailty=V2_FRAILTY, hr_B=1.0, hr_AxB=1.0)
c8_specs = [
    ("8a bosentan random", dict(CONF, hr_A=gen(1.33)), False),
    ("8b confounded, same sildenafil effect", dict(CONF, hr_A=gen(1.33), b_mode="confounded"), False),
    ("8c confounded + sildenafil better if severe", dict(CONF, hr_A=gen(1.0), hr_A_severe=gen(2.0), b_mode="confounded"), False),
    ("8d = 8c, analysis adjusted for severity", dict(CONF, hr_A=gen(1.0), hr_A_severe=gen(2.0), b_mode="confounded"), True),
]
t0 = time.time()
c8_rows = []
for name, world, adj in c8_specs:
    res = run_trials(2000, 83, np.random.default_rng(SEED + 80), adjust=adj, **world)
    rr = rejection_rate(res["p"])
    c8_rows.append({"scenario": name, "false alarms %": rr["rate %"], "CI low %": rr["CI low %"], "CI high %": rr["CI high %"],
                    "median observed interaction HR": np.median(res["hr"])})
    print(name, f"({time.time() - t0:.0f} s)")
for name, world, adj in c8_specs[2:]:
    res = run_trials(1000, 300, np.random.default_rng(SEED + 81), adjust=adj, **world)
    rr = rejection_rate(res["p"])
    c8_rows.append({"scenario": name + " (300 patients)", "false alarms %": rr["rate %"], "CI low %": rr["CI low %"],
                    "CI high %": rr["CI high %"], "median observed interaction HR": np.median(res["hr"])})
c8 = pd.DataFrame(c8_rows)
tmp = make_trial(20000, np.random.default_rng(1), **c8_specs[1][1])
print(f"\ncheck of the world: bosentan {tmp['B'].mean():.0%} overall, {tmp['B'][tmp['S'] == 1].mean():.0%} if severe, "
      f"{tmp['B'][tmp['S'] == 0].mean():.0%} if not")
print(c8.round(2).to_string(index=False))'''),
    md(cont(8, "results") + """| World (83 patients unless said) | "Significant" interactions (true = 1) | 95% CI | Typical fake interaction HR |
|---|---|---|---|
| 8a bosentan random | 6.9% | 5.8 to 8.0 | 1.01 |
| 8b sicker patients take bosentan, sildenafil the same for all | **7.7%** | 6.6 to 9.0 | 1.00 |
| 8c ... and sildenafil works better in severe patients | **14.2%** | 12.7 to 15.8 | **1.38** |
| 8d = 8c, adjusted for severity | 9.1% | 7.9 to 10.4 | 0.99 |
| 8c with 300 patients | **26.6%** | 24.0 to 29.4 | 1.38 |
| 8d with 300 patients | **5.1%** | 3.9 to 6.6 | 1.00 |

**In simple words:**
- **8b: confounding alone does not create a fake interaction** (7.7%, close to the 6.9% reference). Sildenafil is still randomised inside bosentan users and non-users, so each subgroup comparison stays fair.
- **8c: if sildenafil works better in severe patients, a fake interaction appears 14% of the time** at 83 patients and **27% at 300 patients**. A bigger trial makes it **worse**: a bias does not go away with more patients, it becomes more "significant".
- **8d: adjusting for severity removes it** (5.1% at 300 patients).

> **Why: an A x B interaction can be an A x severity interaction in disguise**
> ```
>                       share severe    sildenafil HR in that group
>  bosentan users            60 %        0.6 x 2.0 + 0.4 x 1.0  ~ 1.6   (mostly severe -> big effect)
>  non-users                 20 %        0.2 x 2.0 + 0.8 x 1.0  ~ 1.2   (mostly mild   -> small effect)
>  ratio = 1.6 / 1.2 ~ 1.3   <- looks like "sildenafil works better with bosentan"
> ```
> (rough averages, only to see the mechanism). Bosentan only **marks** the severe patients.

**Link to the paper:** this is exactly what the paper saw (Task 2, crop 2c): the bosentan subgroup went from p = 0.08 to **p = 0.41** after adjusting for severity. So any future test of H must **adjust for severity**, or better, randomise sildenafil inside bosentan users **and** stratify by severity.""" + task_end(8)),
    md(task_head(9, "C", "Winner's curse: simulate trials with a smaller true effect and show how inflated the observed estimates are when p is near 0.05–0.10.") + """**The question.** Our interaction estimate was 2.45 with p = 0.08. If the **true** effect were smaller, would a trial like ours still often show a big estimate when p is close to significance?

**Analogy.** At an auction, the winner is usually the person who **overestimated** the object. In research, the trials that "win" (small p) are often the ones where chance **pushed the estimate up**.

**How.** True interaction HR = **1.5** (much smaller than 2.45), 83 patients, **5,000** virtual trials. I look at all trials, at the trials with p < 0.05, and at the trials with 0.05 <= p < 0.10 (like ours). I repeat with true HR 1.25 and 2.0 (3,000 trials each)."""),
    code(r'''# VERSION 2 - Task 9: winner's curse (83 patients, true interaction 1.25 / 1.5 / 2.0)
t0 = time.time()
wc_rows, wc_res = [], {}
for h, R in [(1.25, 3000), (1.5, 5000), (2.0, 3000)]:
    res = run_trials(R, 83, np.random.default_rng(SEED + 90), **{**WORLD, "hr_AxB": gen(h)})
    wc_res[h] = res
    sig, near = res["p"] < 0.05, (res["p"] >= 0.05) & (res["p"] < 0.10)
    wc_rows.append({"true HR": h, "trials": R, "power %": 100 * sig.mean(),
                    "median HR, all trials": np.median(res["hr"]),
                    "median HR, p<0.05": np.median(res["hr"][sig]),
                    "median HR, 0.05<=p<0.10": np.median(res["hr"][near]),
                    "exaggeration of log-HR (p<0.05)": np.median(np.abs(res["b"][sig])) / np.log(h),
                    "% of p<0.05 with HR<1 (wrong sign)": 100 * (res["hr"][sig] < 1).mean()})
    print(f"true HR {h} done ({time.time() - t0:.0f} s)")
wc = pd.DataFrame(wc_rows)
print(wc.round(2).T)

res = wc_res[1.5]
REAL_AXB = cph_int.summary.loc["A_x_B", "exp(coef)"]
with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.2, 3.1))
    col = np.where(res["p"] < 0.05, "crimson", np.where(res["p"] < 0.10, ORANGE, "#bdbdbd"))
    ax.scatter(res["hr"], res["p"], s=3, c=col, alpha=.5)
    ax.axhspan(0.05, 0.10, color=ORANGE, alpha=.12)
    ax.axvline(1.5, color="green", lw=2, label="true HR 1.5"); ax.axvline(REAL_AXB, color="black", ls="--", label="our 2.45")
    ax.set(xscale="log", yscale="log", xlabel="observed interaction HR", ylabel="p-value", title="5,000 trials, true interaction 1.5")
    ax.legend(frameon=False, fontsize=6, loc="lower left")
    v2_save(fig, "v2_t9_scatter")
    fig, ax = plt.subplots(figsize=(4.2, 3.1))
    bins = np.logspace(np.log10(0.2), np.log10(15), 40)
    ax.hist(res["hr"], bins=bins, color="#bdbdbd", label="all trials", density=True)
    ax.hist(res["hr"][(res["p"] >= .05) & (res["p"] < .10)], bins=bins, color=ORANGE, alpha=.7, label="0.05 <= p < 0.10", density=True)
    ax.hist(res["hr"][res["p"] < .05], bins=bins, color="crimson", alpha=.5, label="p < 0.05", density=True)
    ax.axvline(1.5, color="green", lw=2)
    ax.set(xscale="log", xlabel="observed interaction HR", ylabel="density", title="Selected trials overestimate")
    ax.legend(frameon=False, fontsize=6)
    v2_save(fig, "v2_t9_hist")'''),
    md(f"""{side(("v2_t9_scatter.png", "<b>Fig 9a</b> (Task 9): each dot is one virtual trial. Orange band = p between 0.05 and 0.10, like ours."),
                ("v2_t9_hist.png", "<b>Fig 9b</b> (Task 9): the estimates of all trials (grey) vs the selected trials (orange, red)."))}

| True interaction | Power | Median HR, all trials | Median HR, 0.05 <= p < 0.10 | Median HR, p < 0.05 | Exaggeration (log scale) | Wrong sign among p < 0.05 |
|---|---|---|---|---|---|---|
| 1.25 | 11% | 1.27 | 2.14 | 2.73 | 4.6 x | 11% |
| **1.5** | 19% | 1.54 | **2.17** | **2.84** | **2.6 x** | 2% |
| 2.0 | 39% | 2.06 | 2.21 | 3.07 | 1.6 x | 0.2% |

**In simple words:**
- **All trials together are fair:** with a true interaction of 1.5, the median observed HR is 1.54. The estimator is not biased.
- **The selected trials are not:** trials with p < 0.05 show a median of **2.84**; the log-effect is exaggerated **2.6 times** (type M error (M = magnitude)). Trials with p between 0.05 and 0.10, like ours, show about **2.2**.
- With a true HR of 1.25, **11% of the "significant" trials point the wrong way** (type S error (S = sign)).
- **What it means for us:** our 2.45 with p = 0.08 sits exactly where trials land when the truth is only 1.25 to 2.0. A trial of 83 patients **can only** show a "nearly significant" interaction if its estimate is large, whatever the truth.

> **Why "p between 0.05 and 0.10" fixes the size of the estimate, by hand**
> ```
> SE of the log interaction with 83 patients ~ 0.51
> p in [0.05, 0.10]  <=>  |z| in [1.645, 1.96]  <=>  |log HR| in [1.645 x 0.51, 1.96 x 0.51] = [0.84, 1.00]
>                    <=>  HR between e^0.84 = 2.3 and e^1.00 = 2.7
> ```
> So ANY trial of this size with p between 0.05 and 0.10 shows an HR of about 2.3 to 2.7. Our 2.45 is exactly there. The p-value range, not the truth, decides how big the estimate looks. **So 2.45 should not be used to plan the next trial; 1.5 to 2.0 is safer.**""" + task_end(9)),
    md(task_head(10, "C", "Design comparison: compare randomising A within B strata, enriching for B users, and using a patient-level endpoint (number of ulcers at week 12). Which reaches 80% power with the fewest patients?") + """**Planning value.** Because of the winner's curse (Task 9), I plan for a true interaction of **2.0** (as the Cox model sees it), not 2.45.

**The designs** (each changes one thing compared with SEDUCE):

| Design | What changes | Why it could help |
|---|---|---|
| D0 SEDUCE-like | coin toss 1:1, 34% bosentan, ulcer-level Cox | reference |
| D1 stratify | sildenafil randomised 1:1 **inside** each bosentan group | no chance imbalance of sildenafil inside the small bosentan group |
| D2 enrich | recruit **50%** bosentan users (+ stratified) | the interaction variance is about 1/events(bosentan) + 1/events(no bosentan): smallest when the two groups are equal |
| D3 count endpoint | **number of active ulcers at W12** per patient (Poisson regression (a model for counts) with robust SE, adjusted for log of ulcers at entry) | one number per patient: no clustering, no interval censoring; the paper proposes it (Task 3, crop 3d) |
| D4 enrich + count | D2 and D3 together | |

**Assumption for the count endpoint:** new ulcers appear as in the real data (about 0.5 per patient at the last visit) and do **not** depend on the drugs (a careful choice: if sildenafil also prevents new ulcers, the count endpoint does better).

First I check my count test against `statsmodels`, then I run 500 virtual trials per design and size (about 2 minutes)."""),
    code(r'''# VERSION 2 - Task 10: the patient-level count test, checked against statsmodels
new_mean = visits.loc[visits.visit_week == 12, "active_new_du"].mean()
print(f"new ulcers active at W12 in the real data: {new_mean:.2f} per patient")

def count_test(tr):
    """Patient-level test: Poisson regression of the active ulcers at the last visit, robust SE; returns interaction ratio, p."""
    A, B = tr["A"], tr["B"]
    X = np.column_stack([np.ones(tr["n"]), A, B, A * B, np.log(tr["n_ulc"])])
    y = tr["count_end"].astype(float)
    b = np.zeros(5); b[0] = np.log(y.mean() + 1e-3)
    for _ in range(50):                                        # Newton steps for Poisson
        mu = np.exp(X @ b); H = (X * mu[:, None]).T @ X
        step = np.linalg.solve(H, X.T @ (y - mu)); b += step
        if np.abs(step).max() < 1e-10: break
    mu = np.exp(X @ b); Hi = np.linalg.inv((X * mu[:, None]).T @ X)
    se = np.sqrt(np.diag(Hi @ ((X * ((y - mu) ** 2)[:, None]).T @ X) @ Hi))   # robust (sandwich) SE
    return np.exp(b[3]), 2 * stats.norm.sf(abs(b[3] / se[3]))

tr = make_trial(200, np.random.default_rng(3), **{**WORLD, "hr_AxB": gen(2.0)}, new_du_mean=new_mean)
dfc = pd.DataFrame({"y": tr["count_end"], "A": tr["A"], "B": tr["B"], "lb": np.log(tr["n_ulc"])})
sm_fit = smf.glm("y ~ A * B + lb", dfc, family=sm.families.Poisson()).fit(cov_type="HC0")
print("count_test:", np.round(count_test(tr), 4), "  statsmodels:", round(np.exp(sm_fit.params["A:B"]), 4), round(sm_fit.pvalues["A:B"], 4))'''),
    code(r'''# VERSION 2 - Task 10: 5 designs x 6 sizes, 500 virtual trials each, true interaction 2.0
H_PLAN = 2.0
DESIGNS = {
    "D0 SEDUCE-like":    (dict(), "cox"),
    "D1 stratify":       (dict(randomise="strat_B"), "cox"),
    "D2 enrich 50%":     (dict(randomise="strat_B", p_B=0.5), "cox"),
    "D3 count at W12":   (dict(new_du_mean=new_mean), "count"),
    "D4 enrich + count": (dict(randomise="strat_B", p_B=0.5, new_du_mean=new_mean), "count"),
}
N_DESIGN = [100, 150, 200, 300, 400, 500]
t0 = time.time()
d_rows = []
for dname, (extra, endpoint) in DESIGNS.items():
    d_rng = np.random.default_rng(SEED + 100)
    for n_ in N_DESIGN:
        world = {**WORLD, "hr_AxB": gen(H_PLAN), **extra}
        ps = []
        for _ in range(500):
            tr = make_trial(n_, d_rng, **world)
            ps.append(v2_interaction_test(tr)[1] if endpoint == "cox" else count_test(tr)[1])
        rr = rejection_rate(ps)
        d_rows.append({"design": dname, "patients": n_, "power %": rr["rate %"], "MC-SE %": rr["MC-SE %"]})
    print(dname, f"({time.time() - t0:.0f} s)")
design_long = pd.DataFrame(d_rows)
design_table = design_long.pivot(index="design", columns="patients", values="power %").round(1)

def n80(row):
    v = row.values
    if v.max() < 80: return np.nan
    i = np.argmax(v >= 80)
    return N_DESIGN[0] if i == 0 else N_DESIGN[i - 1] + (80 - v[i - 1]) * (N_DESIGN[i] - N_DESIGN[i - 1]) / (v[i] - v[i - 1])
design_table["patients for 80% (interpolated)"] = design_table.apply(n80, axis=1).round(0)
print(design_table)

with plt.rc_context(V2_RC):
    fig, ax = plt.subplots(figsize=(4.4, 3.1))
    for (dname, d), c in zip(design_long.groupby("design", sort=False), plt.cm.tab10.colors):
        ax.errorbar(d.patients, d["power %"], yerr=1.96 * d["MC-SE %"], marker="o", ms=3, capsize=2, color=c, label=dname)
    ax.axhline(80, ls="--", color="green")
    ax.set(xlabel="patients", ylabel="power %", ylim=(0, 100), title=f"Design comparison (true interaction {H_PLAN})")
    ax.legend(frameon=False, fontsize=6)
    v2_save(fig, "v2_t10_designs")'''),
    md(f"""{one("v2_t10_designs.png", "<b>Fig 10a</b> (Task 10): power of each design; bars = 95% Monte-Carlo interval.", 380)}

| Design | Patients for 80% power (true interaction 2.0) |
|---|---|
| D0 SEDUCE-like | about 275 |
| D1 stratify by bosentan | about 285 (no real gain) |
| **D2 enrich to 50% bosentan** | **about 250 (the fewest)** |
| D3 count of ulcers at W12 | about 465 |
| D4 enrich + count | about 420 |

(MC-SE about 2 points per cell, so differences under about 25 patients are within noise.)

**In simple words:**
- **Enrichment wins**, saving about 10% of the patients.
- **Stratifying by bosentan does not help at these sizes:** with 250+ patients, chance imbalance inside the bosentan group is already small. It is still worth doing for credibility (it costs nothing).
- **The count endpoint is clearly worse (about 465 patients)**, although the paper proposes it. Reasons: (1) one number at one visit throws away *when* each ulcer healed; (2) the counts vary much more than a Poisson model expects (over-dispersion: variance about 4 times the mean), and with a robust SE this costs a lot of precision; (3) new ulcers add noise. **Caveat:** I assumed the drugs do not change new ulcers. If the sildenafil x bosentan synergy also prevented new ulcers, the count endpoint would gain. So it is a good **secondary** endpoint, but under my assumptions it should not replace time to healing for testing H.

> **Why enrichment helps, by hand**
> ```
> variance of the log interaction ~ 4/d1 + 4/d0   (d1, d0 = healing events in bosentan users / non-users)
> 200 patients, about 1.6 healed ulcers per patient -> about 320 events
>   34% bosentan: d1 = 109, d0 = 211  ->  4/109 + 4/211 = 0.0367 + 0.0190 = 0.0557
>   50% bosentan: d1 = 160, d0 = 160  ->  4/160 + 4/160 = 0.0250 + 0.0250 = 0.0500
> variance 10% smaller -> like having about 11% more patients for free
> ```

**Recommended design:** time to healing of each ulcer (as SEDUCE), **about 50% bosentan users**, randomisation stratified by bosentan **and** severity, analysis adjusted for severity ([Task 8](#task-8)), robust SE with a small-sample / tie correction or a permutation test ([Task 4](#task-4)): **about 250-300 patients** if the true interaction is 2.0.""" + task_end(10)),
    md(task_head(11, "C", "Robustness: change the generator (non-constant hazard, treatment-related dropout, stronger frailty) and check whether your conclusions hold.") + """**The question.** Everything above uses one generator. What if the real world is different? I change the generator in 3 ways (6 variants) and check whether my 3 main conclusions survive:

1. the interaction test gives a few too many false alarms (about 8% instead of 5%);
2. a trial of 83 patients has low power for a realistic interaction (true HR 2.0);
3. about 300 patients are needed.

| Variant | What changes | Real-world reason |
|---|---|---|
| V0 calibrated | nothing (reference) | |
| V1 slow start | hazard (healing speed) low in weeks 0-4, high in weeks 8-12 (0.4 : 1 : 1.6) | wounds need time before they close |
| V2 fast start | high early, low late (1.6 : 1 : 0.4) | easy ulcers heal first |
| V3 drug-related dropout | sildenafil patients drop out 2.5 x more often | side effects 5 vs 3 in the paper (Task 2, crop 2g) |
| V4 informative dropout | patients with an open ulcer drop out 4 x more often | "patients had to withdraw in the event of DU worsening" (Task 1, crop 1b, last line) |
| V5 frailty x 2 | theta 1.0 instead of 0.5, same healing at W12 | stronger clustering |
| V6 frailty x 3 | theta 1.5 | even stronger clustering |

For each: false alarms (2,000 trials, 83 patients) and power for a true interaction of 2.0 at 83 and 300 patients (1,000 trials each). About 4 minutes."""),
    code(r'''# VERSION 2 - Task 11: robustness of the conclusions to 6 other generators
p12 = 1 - (1 + V2_FRAILTY * 12 * V2_SPEED) ** (-1 / V2_FRAILTY)     # placebo W12 healing in the calibrated world
def same_w12(theta):
    return (H12_from_pct(p12, theta) / 12,) * 3

VARIANTS = {
    "V0 calibrated": dict(),
    "V1 slow start": dict(base_h=tuple(V2_SPEED * np.array([0.4, 1.0, 1.6]))),
    "V2 fast start": dict(base_h=tuple(V2_SPEED * np.array([1.6, 1.0, 0.4]))),
    "V3 drug-related dropout": dict(dropout="model", drop_mult_A=2.5),
    "V4 informative dropout": dict(dropout="model", drop_mult_unhealed=4.0),
    "V5 frailty x 2": dict(frailty=2 * V2_FRAILTY, base_h=same_w12(2 * V2_FRAILTY)),
    "V6 frailty x 3": dict(frailty=3 * V2_FRAILTY, base_h=same_w12(3 * V2_FRAILTY)),
}
t0 = time.time()
rob_rows = []
for vname, change in VARIANTS.items():
    v_rng = np.random.default_rng(SEED + 110)
    w = {**WORLD, **change}
    null = run_trials(2000, 83, v_rng, **w)
    alt83 = run_trials(1000, 83, v_rng, **{**w, "hr_AxB": gen(2.0)})
    alt300 = run_trials(1000, 300, v_rng, **{**w, "hr_AxB": gen(2.0)})
    tr = make_trial(3000, v_rng, **w)
    rr = rejection_rate(null["p"])
    rob_rows.append({"variant": vname, "false alarms %": rr["rate %"], "CI": f"{rr['CI low %']:.1f}-{rr['CI high %']:.1f}",
                     "power 83 %": rejection_rate(alt83["p"])["rate %"], "power 300 %": rejection_rate(alt300["p"])["rate %"],
                     "median HR seen (true 2.0)": np.median(alt300["hr"]),
                     "% ulcers healed": 100 * tr["e"].mean(), "% patients leaving early": 100 * (tr["last"] < 12).mean()})
    print(vname, f"({time.time() - t0:.0f} s)")
robust_tab = pd.DataFrame(rob_rows)
print(robust_tab.round(1).to_string(index=False))

with plt.rc_context(V2_RC):
    y = np.arange(len(robust_tab))
    fig, ax = plt.subplots(figsize=(4.2, 3.1))
    ax.barh(y, robust_tab["false alarms %"], color=PURPLE); ax.axvline(5, color="red", ls="--")
    ax.set_yticks(y); ax.set_yticklabels(robust_tab.variant); ax.invert_yaxis()
    ax.set(xlabel="false alarms % (fair = 5)", title="Conclusion 1: too many false alarms?")
    v2_save(fig, "v2_t11_false_alarms")
    fig, ax = plt.subplots(figsize=(4.2, 3.1))
    ax.barh(y - .2, robust_tab["power 83 %"], .4, color="#b39ddb", label="83 patients")
    ax.barh(y + .2, robust_tab["power 300 %"], .4, color="#4527a0", label="300 patients")
    ax.axvline(80, color="green", ls="--"); ax.set_yticks(y); ax.set_yticklabels(robust_tab.variant); ax.invert_yaxis()
    ax.set(xlabel="power % (true interaction 2.0)", title="Conclusions 2 and 3: power")
    ax.legend(frameon=False, fontsize=6, loc="lower right")
    v2_save(fig, "v2_t11_power")'''),
    md(f"""{side(("v2_t11_false_alarms.png", "<b>Fig 11a</b> (Task 11): false alarms in each variant (2,000 trials, 83 patients)."),
                ("v2_t11_power.png", "<b>Fig 11b</b> (Task 11): power for a true interaction of 2.0 at 83 and 300 patients."))}

| Variant | False alarms | Power 83 | Power 300 | HR the Cox model sees (true 2.0) | Patients leaving early |
|---|---|---|---|---|---|
| V0 calibrated | 6.8% | 37.5% | 85.5% | 2.0 | 9% |
| V1 slow start | 7.6% | 39.2% | 86.0% | 2.1 | 9% |
| V2 fast start | 5.6% | 32.5% | 80.8% | 1.9 | 9% |
| V3 drug-related dropout | 7.8% | 35.7% | 83.5% | 2.0 | 17% |
| V4 informative dropout | 7.7% | 34.1% | 81.6% | 2.0 | 26% |
| V5 frailty x 2 | 7.2% | 21.7% | **55.5%** | 1.7 | 9% |
| V6 frailty x 3 | 7.0% | 16.9% | **37.7%** | 1.6 | 10% |

**In simple words:**
- **Conclusion 1 (a few too many false alarms) holds everywhere:** 5.6% to 7.8% in all 7 variants. (V0 gives 6.8% here vs 8.25% in Task 4 only because the random numbers differ; both intervals are above 5%.)
- **Conclusion 2 (83 patients are far too few) holds everywhere:** power at 83 patients is 17% to 39%.
- **Conclusion 3 (about 300 patients) holds for the hazard shape and the dropouts, but NOT for stronger clustering:**
  - **hazard shape (V1, V2):** power at 300 stays 81-86%. The Cox model does not care about the shape of the baseline hazard, as expected;
  - **dropout (V3, V4):** even with 2 or 3 times more patients leaving early, power at 300 stays 82-84% and the HR is not biased;
  - **stronger frailty (V5, V6):** power at 300 falls to **56%** and **38%**. Stronger clustering makes the HR the Cox model sees smaller (2.0 -> 1.7 -> 1.6, attenuation, Tool 3) and the SE bigger (fewer effective independent ulcers). If the real clustering is stronger than in my calibration, **300 patients would not be enough** and 500+ would be needed.

**So the conclusions are robust in direction; the sample size is the most fragile number.** How alike the ulcers of one patient are (the clustering) should be measured in real data before a new trial is planned.""" + task_end(11)),
    md(f"""<a id="v2-final"></a>

<h2 style="color: red;">Final answer of version 2: is H true, and how could we find out?</h2>

**The problem in 3 lines.** SEDUCE tested **sildenafil** vs placebo for healing finger ulcers in systemic sclerosis (83 patients, 192 ulcers). The main result was not significant (paper HR 1.33, p = 0.18). In the 28 patients already on **bosentan**, sildenafil looked better (paper HR 1.75, p = 0.08, gone after adjustment for severity, p = 0.41). My synthetic copy shows the same pattern (interaction 2.45, p = 0.08).

**What I found, in one table**

| Task | Finding |
|---|---|
| 1 A and B | A = sildenafil 20 mg three times a day, B = bosentan (stable for 1 month). All 12 numbers checked in the CSV files match the paper |
| 2 Paper vs me | design, counts, healing % and dropouts are **copied**; the HRs differ **by chance** (1.42 vs 1.33, well inside the bootstrap range 0.9 to 2.5); the **severity link of bosentan was not copied** (adjusted p 0.06 here vs 0.41 in the paper). Synthetic data carry no new evidence |
| 3 Paper's limitations | high placebo healing, visits every 4 weeks only, calcium channel blockers, low dose, 83 of 120 patients, sample size planned one-sided (two-sided power only 70%). Not said: no interaction test, baseline imbalance, two printing errors |
| 4 Is 8% real? | **yes:** 8.25% (7.1 to 9.5%) with 2,000 trials. Cause: small-sample sandwich SE + tied visit times |
| 5 Power | at 83 patients 20 to 54% for interactions 1.5 to 2.45. 80% needs about 170 (2.45), 280 (2.0), more than 600 (1.5) patients |
| 6 S4 | fixed: checks "no healing after the last visit" directly; passes on real, null and calibrated data, and **catches** a broken generator |
| 7 Four cells | the paper's own subgroup scenario gives only 20% power at 83 patients; a high placebo rate does not by itself reduce power |
| 8 Confounding | sicker patients taking bosentan alone: no fake interaction (7.7%). If sildenafil works better in severe patients: 14% (27% at 300). Adjusting for severity removes it |
| 9 Winner's curse | true 1.5 -> "nearly significant" trials show about 2.2, significant ones 2.8. Our 2.45 is probably inflated |
| 10 Designs | enrich to 50% bosentan: about 250 patients; SEDUCE-like 275; stratify alone: no gain; W12 count: about 465 |
| 11 Robustness | conclusions hold for hazard shape and dropout; with stronger clustering the sample size grows a lot |

**The answer**

1. **The SEDUCE data cannot tell whether H is true.** The interaction is very uncertain (CI 0.90 to 6.72), the test is too optimistic at this size (8% false alarms), and the trial had only 20-54% power.
2. **The signal is probably weaker than it looks.** A "nearly significant" result in a trial this small *must* show a big estimate (winner's curse), and part of it may be a **severity effect in disguise**: the paper's adjusted analysis (p 0.41) and my confounding simulation point the same way.
3. **H is still biologically plausible** (two different ways the vessels narrow) and worth testing, but only in a trial **designed for it**: about **250-300 patients, half on bosentan**, randomised within bosentan and severity groups, time to healing of each ulcer, a **pre-registered interaction test adjusted for severity**, with a corrected robust SE or a permutation test. More patients if ulcers of the same patient are more alike than in my model.
4. **The generator was used only for design and method questions**, never to "prove" H (Section 10.10 shows why that would be circular).

**How I would say it to a doctor**

> "In SEDUCE, about 66% of ulcers healed by week 12 on placebo and 78% on sildenafil. In patients on bosentan, sildenafil looked better, but that group had only 28 patients, bosentan users were sicker, and after taking severity into account the difference disappeared. With so few patients, a difference this large can easily appear by chance. To know whether bosentan really boosts sildenafil we would need a new trial of about 250-300 patients, half of them on bosentan."

**Limits of this work:** everything in Part B/C depends on the generator's assumptions (gamma frailty, proportional hazards, new ulcers independent of treatment, dropouts copied from 8 real patients); Task 11 tests some of them, not all. The generator was calibrated on synthetic data that are themselves a copy of the trial, so the numbers illustrate the method; they are not estimates for a real protocol."""),
]

# ---------------- Summary rows (cell 82) and references / AI (cell 83)
replace(82, "| Part 3: could this trial detect H? | 300 virtual trials per scenario | false alarms 8.0% (S3 fail); power 60% at 83 patients, 87% at 200 | trial too small to know |",
        "| Part 3: could this trial detect H? | 300 virtual trials per scenario | false alarms 8.0% (S3 fail); power 60% at 83 patients, 87% at 200 | trial too small to know |\n"
        f"| {RED('V2 Task 2: same as the paper?')} | {RED('side by side + bootstrap')} | {RED('counts and healing % copied; HRs differ by chance; severity link not copied')} | {RED('no clinical conclusions')} |\n"
        f"| {RED('V2 Task 4: is the test fair?')} | {RED('2,000 null virtual trials')} | {RED('8.25% false alarms (7.1-9.5%)')} | {RED('too optimistic, real')} |\n"
        f"| {RED('V2 Task 5: power grid')} | {RED('5 effects x 6 sizes')} | {RED('83 patients: 20-54%; 80% needs about 280 patients for HR 2.0')} | {RED('trial far too small')} |\n"
        f"| {RED('V2 Task 8: confounded?')} | {RED('confounding simulation')} | {RED('fake interaction 14-27% if severity changes the sildenafil effect; gone after adjustment')} | {RED('adjust for severity')} |\n"
        f"| {RED('V2 Task 9: is 2.45 believable?')} | {RED('winner')}{RED(chr(39) + 's curse')} | {RED('nearly significant trials show about 2.2 when the truth is 1.5')} | {RED('plan for 1.5-2.0')} |\n"
        f"| {RED('V2 Task 10: best design')} | {RED('5 designs x 6 sizes')} | {RED('enrich to 50% bosentan: about 250 patients')} | {RED('recommended')} |")

append(83, f"""<h2 style="color: red;">References added in version 2</h2>

- {RED("Hachulla E, Hatron P-Y, Carpentier P, et al. Efficacy of sildenafil on ischaemic digital ulcer healing in systemic sclerosis: the placebo-controlled SEDUCE study. <i>Ann Rheum Dis</i> 2015. doi:10.1136/annrheumdis-2014-207001 (Open Access, CC BY-NC 4.0; the crops in version 2 come from this article).")}
- {RED("Korn JH, et al. Digital ulcers in systemic sclerosis: prevention by treatment with bosentan (RAPIDS-1). <i>Arthritis Rheum</i> 2004;50:3985-93.")}
- {RED("Matucci-Cerinic M, et al. Bosentan treatment of digital ulcers related to systemic sclerosis: results from the RAPIDS-2 trial. <i>Ann Rheum Dis</i> 2011;70:32-8.")}
- {RED("Schoenfeld DA (1983). Sample-size formula for the proportional-hazards regression model. <i>Biometrics</i> 39:499-503.")}
- {RED("Brookes ST, et al. (2004). Subgroup analyses in randomized trials: power and sample size for the interaction test. <i>J Clin Epidemiol</i> 57:229-236.")}
- {RED("Gelman A, Carlin J (2014). Beyond power calculations: assessing type S (sign) and type M (magnitude) errors. <i>Perspect Psychol Sci</i> 9:641-651 (winner's curse).")}
- {RED("Mancl LA, DeRouen TA (2001). A covariance estimator for GEE with improved small-sample properties. <i>Biometrics</i> 57:126-134 (sandwich SE too small with few clusters).")}
- {RED("Lin DY (1994). Cox regression analysis of multivariate failure time data: the marginal approach. <i>Stat Med</i> 13:2233-47.")}
- {RED("Hougaard P (2000). <i>Analysis of Multivariate Survival Data.</i> Springer (frailty and attenuation).")}

<div style="border: 3px solid #2b8a3e; border-radius: 10px; padding: 14px;">

<h2 style="color: red;">AI use in version 2</h2>

For version 2 I again used an AI assistant (Claude, in the Claude Code desktop app, November-December 2026). I used it to **brainstorm**: to read the paper with me, to find new ideas and methods for the 11 tasks (for example the Monte-Carlo error, the winner's curse, the design comparison), to try other ways to solve the same problem, and to find references. It also helped me with code, as in version 1 (the fast Cox function, the generator switches, the small figures).

**I ran every code cell myself and checked every result and every comparison with the paper.** The fast Cox function is checked against lifelines (Version 2 tools) and the count test against statsmodels (Task 10). The seed is fixed (`SEED = 2026`), so a new run gives the same numbers. The explanations are written in my own words.

</div>""")

# ----------------------------------------------------------------------------------------------
# 3. assemble
# ----------------------------------------------------------------------------------------------
cells = []
for i, c in enumerate(old):
    cells.append(c)
    cells.extend(INS.get(i, []))
nb["cells"] = cells
json.dump(nb, open(DST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
n_new = sum("v2" in c.get("metadata", {}).get("tags", []) for c in cells)
print(f"written {DST}: {len(cells)} cells ({n_new} new, {len(old)} old)")
