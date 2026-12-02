# Build "Ubaid_DU_followup_answers.ipynb": only the answers to the 11 tasks of the email (Part A, B, C).
# The paper crops are stored INSIDE the notebook (base64), so it works alone in Google Colab.
# Run from the project folder:  python prepare_notebook/build_followup.py
import base64, json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FIG = os.path.join(ROOT, "followup_figures")
DST = os.path.join(ROOT, "Ubaid_DU_followup_answers.ipynb")
INFO = json.load(open(os.path.join(FIG, "crops.json"), encoding="utf-8"))
cells = []

BOX = '<div style="border: 3px solid #2b8a3e; border-radius: 10px; padding: 14px;">\n\n'
RED = lambda s: f'<font color="red">{s}</font>'   # Colab removes style="...", but keeps <font color>


def src(text):
    t = text.strip("\n").split("\n")
    return [l + "\n" for l in t[:-1]] + [t[-1]]


def md(text, box=True, head=None):
    """Markdown cell. head = a red markdown heading ABOVE the box (it shows in Colab's Table of contents)."""
    body = BOX + text.strip("\n") + "\n\n</div>" if box else text.strip("\n")
    if head:
        body = head + "\n\n" + body
    cells.append({"cell_type": "markdown", "metadata": {}, "source": src(body)})


def code(text, form=False):
    meta = {"cellView": "form"} if form else {}
    cells.append({"cell_type": "code", "metadata": meta, "execution_count": None, "outputs": [], "source": src(text)})


def task(n, part, short, sentence, body):
    md(f'<h3><font color="red">{sentence}</font></h3>\n\n<h2><font color="green">Comment{n} Start :</font></h2>\n\n' + body,
       head=f'## {RED(f"Task {n} (Part {part}): {short}")}')


def end(n):
    return f'\n\n<h2><font color="green">Comment{n} End :</font></h2>'


# ---------------------------------------------------------------- paper crops (embedded)
HEADING_FIX = {   # crops whose section heading is in the other column (the script finds no heading above them)
    "paper_t1_bosentan_alone": "Introduction (it starts in the left column)",
    "paper_t3_inaccurate_time": "The potential reasons for not reaching the primary end point (it starts in the left column)",
    "paper_t3_ccb": "The potential reasons for not reaching the primary end point (it starts in the left column)",
    "paper_t2_withdrawals": "Results → Patients",
}


def b64(name):
    return "data:image/png;base64," + base64.b64encode(open(os.path.join(FIG, name + ".png"), "rb").read()).decode()


def where(name):
    i = INFO[name]
    h = HEADING_FIX.get(name, i["heading"])
    parts = [f"page {i['page']}", i["column"]] + ([f"<i>{h}</i>"] if h else []) + ([i["lines"]] if i["lines"] else [])
    return ", ".join(parts)


def crop(name, label, says, width=420):
    return (f'<img src="{b64(name)}" width="{width}"><br>\n<b>Paper crop {label}</b>: {where(name)}.<br>\n'
            f'<b>It says:</b> {says}')


def side(*items, width=330):
    """2 or 3 crops side by side. items = (name, label, says)."""
    tds = "".join(f'<td width="{100 // len(items)}%" valign="top">{crop(n, l, s, width)}</td>' for n, l, s in items)
    return f"<table><tr>{tds}</tr></table>"


PAPER = ("Hachulla E, Hatron P-Y, Carpentier P, et al. <i>Efficacy of sildenafil on ischaemic digital ulcer healing in "
         "systemic sclerosis: the placebo-controlled SEDUCE study.</i> Ann Rheum Dis 2015;74:1009-1015. "
         "doi:10.1136/annrheumdis-2014-207001")

# =================================================================================================== START
md(f"""# {RED("Follow-up answers: sildenafil, bosentan and finger ulcers")}

**Ubaid**, answers to the 11 tasks of the review email, December 2026

This notebook answers **only the 11 tasks** of your email, in the same order (**Part A, Part B, Part C**). My first notebook (version 1, `Ubaid_DU_trail_analysis.ipynb`) is **not changed**; when something is already explained there, I only write one line: *"more in version 1, Section X"*.

**How to read this notebook**

| What you see | What it means |
|---|---|
| {RED("red title")} | one task of the email (Task 1 to 11). In Colab, use the **Table of contents** (left side bar) to jump to a task |
| red sentence at the top of a green box | the exact sentence of the email |
| green box with **Comment Start / End** | my answer |
| **Paper crop** | a small piece of the paper, with page, column, heading and line numbers, and what it says in simple words. You do not need to open the paper |

Every task has the same steps: **In simple words → what the paper says → what I did → what I found → So**

**The tasks**

| Part | Task | Question |
|---|---|---|
| **A. The real trial and the paper** | 1 | What are A and B? |
| | 2 | My results vs the paper |
| | 3 | What the paper says about its own limitations |
| **B. Can I trust my virtual trials?** | 4 | Is the 8% false-alarm rate real or noise? |
| | 5 | Power table (effect sizes x sample sizes) |
| | 6 | S4 fixed: "no healing after the last visit" |
| **C. What the virtual trials teach about H** | 7 | Four-cell scenarios from published healing rates |
| | 8 | Confounding: sicker patients take bosentan more |
| | 9 | Winner's curse |
| | 10 | Which design reaches 80% power with the fewest patients? |
| | 11 | Robustness: does the answer change with another generator? |
| | | **Final answer** |

**The paper:** {PAPER}. Open Access (CC BY-NC 4.0), so short crops with the source are allowed.

**Running it:** all results are already shown below, so you do not need to run anything. *Run all* takes about **RUNTIME minutes** (thousands of virtual trials). In Colab, the first cell asks for the 3 data files.""", box=False)

# =================================================================================================== SETUP
md(f"## {RED('Setup')}\n\nThe libraries are the same as in version 1. Each code cell has a `# Reference:` line for the library it uses.", box=False)
code(r'''# Colab only: install lifelines and upload the 3 data files (on my computer nothing happens here)
import os, sys
if "google.colab" in sys.modules:
    !pip install -q lifelines
    if not all(os.path.exists(f) for f in ["patients.csv", "ulcers.csv", "visits.csv"]):
        from google.colab import files
        files.upload()      # choose patients.csv, ulcers.csv and visits.csv''')
code(r'''# Libraries (the same as version 1)
%matplotlib inline
import time, warnings
import numpy as np                    # numbers and random numbers (the virtual trials)
import pandas as pd                   # tables
import matplotlib.pyplot as plt       # figures
from scipy import stats               # normal distribution: z -> p-value
from lifelines import CoxPHFitter     # Cox model, the main analysis of the paper
import statsmodels.api as sm          # Poisson regression for the ulcer count (Task 10)
from statsmodels.stats.proportion import proportion_confint, proportions_ztest   # CI of a rate, z-test of two %
warnings.filterwarnings("ignore")

SEED = 2026          # same seed as version 1, so every run gives the same numbers
plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.spines.top": False, "axes.spines.right": False})
GREY, PURPLE, ORANGE = "#9e9e9e", "#6a1b9a", "#ef6c00"''')
code(r'''# Load the 3 files and build the ulcer table (same steps as version 1, Sections 3, 7 and 9.2)
def load(path):
    df = pd.read_csv(path, skipinitialspace=True)
    df.columns = df.columns.str.strip()                 # the files have extra spaces in names and values
    for c in df.select_dtypes("object"):
        df[c] = df[c].str.strip()
    return df

patients, ulcers, visits = load("patients.csv"), load("ulcers.csv"), load("visits.csv")

# one row per ulcer + the patient columns I need
ulc = ulcers.merge(patients[["patient_id", "treatment", "background_therapy_B", "baseline_du_count",
                             "per_protocol", "last_assessed_week"]], on="patient_id", how="left", validate="many_to_one")
ulc["A"] = (ulc.treatment == "A").astype(int)     # 1 = sildenafil, 0 = placebo
ulc["B"] = ulc.background_therapy_B               # 1 = bosentan
ulc["A_x_B"] = ulc.A * ulc.B                      # 1 only if sildenafil AND bosentan: this is H

# interaction model of version 1, Section 9.2 (I use it later to check my fast Cox function)
# Reference: https://lifelines.readthedocs.io/en/latest/fitters/regression/CoxPHFitter.html
cph_int = CoxPHFitter().fit(ulc[["time_weeks", "event_healed", "A", "B", "A_x_B", "patient_id"]],
                            duration_col="time_weeks", event_col="event_healed",
                            cluster_col="patient_id")    # ulcers of one patient are linked -> robust SE
print(f"{len(patients)} patients, {len(ulc)} ulcers, {len(visits)} visit rows")
print(cph_int.summary[["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]].round(3))''')
md("""**Helper functions.** Part B and Part C need thousands of virtual trials. The next cell holds the tools (in Colab it is folded: click on it to see the code). In short:

| Function | What it does |
|---|---|
| `cox_fit` | the same Cox model as lifelines (robust SE by patient), written with numpy, about 15 times faster. Part B shows it gives the same numbers as lifelines |
| `make_trial` | makes one virtual trial (the generator of version 1, Section 10.6, plus a few switches used in Tasks 6, 8, 10, 11) |
| `interaction_test` | the test of H on one virtual trial: Cox with A, B and A x B (as in version 1, Section 9.2) |
| `run_trials`, `rejection_rate` | run many virtual trials and count how often p < 0.05, with its error |""", box=False)

code(r'''# @title Helper functions (click to open the code)

# cox_fit: input = time (4/8/12), healed (1/0), model columns, patient number -> output = log-HR, robust SE, p, naive SE
def cox_fit(t, e, X, cluster, max_iter=30):
    X = np.asarray(X, float)
    n, p = X.shape
    event_times = np.unique(t[e == 1])                        # only 3 times: W4, W8, W12
    at_risk = [t >= s for s in event_times]                   # ulcers still open just before this visit
    healed_now = [(t == s) & (e == 1) for s in event_times]   # ulcers healed at this visit
    beta = np.zeros(p)

    def score_and_information(b):
        r = np.exp(X @ b)                                     # "risk" of each ulcer = exp(b1 x A + b2 x B + ...)
        U, I = np.zeros(p), np.zeros((p, p))
        for R, D in zip(at_risk, healed_now):
            d = D.sum()
            S0r, S0d = r[R].sum(), r[D].sum()
            S1r, S1d = r[R] @ X[R], r[D] @ X[D]
            S2r, S2d = (X[R] * r[R, None]).T @ X[R], (X[D] * r[D, None]).T @ X[D]
            # Efron ties (many ulcers heal at the same visit). Example: 2 ulcers heal at W4,
            # risk of everybody open = 10, risk of the 2 healers = 3  ->  denominators 10 and 10 - 3/2 = 8.5
            f = np.arange(d) / d
            den = S0r - f * S0d
            m = (S1r[None, :] - f[:, None] * S1d[None, :]) / den[:, None]
            U += X[D].sum(0) - m.sum(0)                       # score: observed - expected
            I += S2r * (1 / den).sum() - S2d * (f / den).sum() - m.T @ m
        return U, I

    # Newton-Raphson: beta_new = beta + I^-1 x U, again and again until the step is tiny
    for _ in range(max_iter):
        U, I = score_and_information(beta)
        step = np.linalg.solve(I, U)
        if np.abs(step).max() > 2:                            # no huge jumps in the first steps
            step *= 2 / np.abs(step).max()
        beta = beta + step
        if np.abs(step).max() < 1e-9:
            break
    U, I = score_and_information(beta)
    V = np.linalg.inv(I)                                      # naive variance (as if all ulcers were independent)
    # robust SE = V x (sum over patients of score^2) x V, so the ulcers of one patient count as one block
    #   example, 1 coefficient: V = 0.04, patient scores 1.2, -0.5, 0.8 -> 1.44 + 0.25 + 0.64 = 2.33
    #   -> variance = 0.04 x 2.33 x 0.04 = 0.0037 -> SE = 0.061   (lifelines does the same with cluster_col)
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
    se = np.sqrt(np.diag(V @ (Ug.T @ Ug) @ V))
    return beta, se, 2 * stats.norm.sf(np.abs(beta / se)), np.sqrt(np.diag(V))


POOLS = dict(counts_B0=patients.loc[patients.background_therapy_B == 0, "baseline_du_count"].values,
             counts_B1=patients.loc[patients.background_therapy_B == 1, "baseline_du_count"].values,
             counts_all=patients.baseline_du_count.values,
             last_weeks=patients.last_assessed_week.values,
             p_B=patients.background_therapy_B.mean())
VISITS = np.array([4, 8, 12])


# make_trial: one virtual trial of n patients -> one row per ulcer (pid, t, e, last visit) + one value per patient
def make_trial(n, rng, *, base_h=(0.15, 0.15, 0.15), frailty=0.5, hr_A=1.0, hr_B=1.0, hr_AxB=1.0,
               p_B=None, randomise="simple", b_mode="random", pB_severe=0.65, pB_mild=0.20, severe_slow=0.5,
               hr_A_severe=None, dropout="real", q4=3/83, q8=5/80, drop_mult_A=1.0, drop_mult_unhealed=1.0,
               new_du_mean=0.0, bug_ignore_last=False):
    p_B = POOLS["p_B"] if p_B is None else p_B
    # 1-2. bosentan yes/no, and number of ulcers copied from real patients with the same bosentan status
    if b_mode == "random":
        B = rng.binomial(1, p_B, n)
        n_ulc = np.where(B == 1, rng.choice(POOLS["counts_B1"], n), rng.choice(POOLS["counts_B0"], n))
    else:                                                    # Task 8: severity first, then bosentan
        n_ulc = rng.choice(POOLS["counts_all"], n)
    S = (n_ulc >= 3).astype(int)                             # severe = 3 or more ulcers
    if b_mode == "confounded":
        B = rng.binomial(1, np.where(S == 1, pB_severe, pB_mild))
    # 3. frailty: one healing strength per patient, mean 1 (with variance 0.5 some patients get 2, others 0.3)
    Z = rng.gamma(1 / frailty, frailty, n) if frailty > 0 else np.ones(n)
    if b_mode == "confounded":
        Z = Z * np.where(S == 1, severe_slow, 1.0)
    # 4. sildenafil (A) vs placebo, 1:1
    A = np.zeros(n, int)
    if randomise == "simple":
        A = rng.permutation(np.arange(n) % 2)
    else:                                                    # Task 10: 1:1 inside each bosentan group
        for b in (0, 1):
            idx = np.flatnonzero(B == b)
            A[idx] = rng.permutation(np.arange(len(idx)) % 2)
    # 5. healing speed of each patient = strength x HR of each drug x HR of the interaction
    effA = np.full(n, hr_A, float)
    if hr_A_severe is not None:
        effA[S == 1] = hr_A_severe                           # Task 8: sildenafil works better if severe
    mult = Z * effA ** A * hr_B ** B * hr_AxB ** (A * B)
    # 6. true healing visit of each ulcer
    #   example: speed 0.15 per week -> hazard reached at W4, W8, W12 = 0.6, 1.2, 1.8
    #   an ulcer that "needs" 0.9 -> first value above 0.9 is 1.2 -> healed at W8;  needs 2.5 -> not healed (inf)
    pid = np.repeat(np.arange(n), n_ulc)                     # patient number of each ulcer
    need = rng.exponential(1.0, pid.size) / mult[pid]        # a faster patient needs less
    H = np.cumsum(np.asarray(base_h) * 4)
    k = np.searchsorted(H, need)
    true_visit = np.where(k < 3, VISITS[np.minimum(k, 2)], np.inf)
    # 7. last visit of each patient
    if dropout == "real":
        last = rng.choice(POOLS["last_weeks"], n)            # copied from real patients
    else:                                                    # Task 11: some patients leave after W4 or W8
        open4 = np.zeros(n, bool); np.logical_or.at(open4, pid, true_visit > 4)      # patient still has an open ulcer
        open8 = np.zeros(n, bool); np.logical_or.at(open8, pid, true_visit > 8)
        mA = np.where(A == 1, drop_mult_A, 1.0)
        d4 = rng.random(n) < np.minimum(q4 * mA * np.where(open4, drop_mult_unhealed, 1.0), 1)
        d8 = rng.random(n) < np.minimum(q8 * mA * np.where(open8, drop_mult_unhealed, 1.0), 1)
        last = np.where(d4, 4, np.where(d8, 8, 12))
    last_u = last[pid]
    # 8. what the doctor sees: healed only if it healed by the patient's last visit, else censored at the last visit
    #    (bug_ignore_last = a broken version on purpose, only to test S4 in Task 6)
    e = (true_visit <= 12).astype(int) if bug_ignore_last else (true_visit <= last_u).astype(int)
    t = np.where(e == 1, true_visit, last_u).astype(float)
    still_open = np.bincount(pid, weights=(true_visit > last_u), minlength=n)
    new = rng.poisson(new_du_mean, n) if new_du_mean > 0 else np.zeros(n)   # new ulcers (Task 10)
    return dict(n=n, pid=pid, A=A, B=B, S=S, n_ulc=n_ulc, last=last, last_u=last_u, t=t, e=e, count_end=still_open + new)


# interaction_test: Cox with A, B, A x B on one virtual trial -> interaction HR and its p
# (adjust=True also puts severity and A x severity in the model, Task 8)
def interaction_test(tr, adjust=False):
    pid = tr["pid"]
    A, B, S = tr["A"][pid], tr["B"][pid], tr["S"][pid]
    cols = [A, B, A * B] + ([S, A * S] if adjust else [])
    b, se, p, se_naive = cox_fit(tr["t"], tr["e"], np.column_stack(cols), pid)
    return np.exp(b[2]), p[2], b[2], se[2], se_naive[2]


def to_frame(tr):
    pid = tr["pid"]
    return pd.DataFrame({"patient_id": pid, "A": tr["A"][pid], "B": tr["B"][pid], "time_weeks": tr["t"],
                         "event_healed": tr["e"], "last_visit": tr["last_u"]})


# run_trials: R virtual trials of n patients, each one tested -> arrays of interaction HR and p
def run_trials(R, n, rng, adjust=False, **world):
    out = np.array([interaction_test(make_trial(n, rng, **world), adjust=adjust) for _ in range(R)])
    return dict(hr=out[:, 0], p=out[:, 1], b=out[:, 2], se=out[:, 3], se_naive=out[:, 4])


# rejection_rate: % of trials with p < 0.05, its Monte-Carlo error and 95% CI (explained in Task 4)
# Reference: https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html
def rejection_rate(pvals, alpha=0.05):
    k, R = int((np.asarray(pvals) < alpha).sum()), len(pvals)
    lo, hi = proportion_confint(k, R, method="wilson")
    return {"rate %": 100 * k / R, "MC-SE %": 100 * np.sqrt(k / R * (1 - k / R) / R),
            "CI low %": 100 * lo, "CI high %": 100 * hi, "trials": R}


# H12_from_pct: % healed at W12 -> hazard the generator needs (with frailty theta), used in Tasks 7 and 11
#   example: 66% healed, theta 0.5 -> ((1 - 0.66)^-0.5 - 1) / 0.5 = (1.715 - 1) / 0.5 = 1.43
def H12_from_pct(p, theta):
    return ((1 - p) ** (-theta) - 1) / theta if theta > 0 else -np.log(1 - p)

print("helper functions ready")''', form=True)

# =================================================================================================== PART A
md(f"""# {RED("Part A: the real trial and the paper")}

The data dictionary hides the drug names. Part A puts the paper next to my data: **what the drugs are** (Task 1), **do my numbers match the paper** (Task 2), and **what the authors themselves say went wrong** (Task 3).""", box=False)

# ---------------- Task 1
task(1, "A", "what are A and B?",
     "State what A and B are in the paper, check them against the data dictionary, and update the wording and interpretation throughout your notebook accordingly.",
     f"""**In simple words:** the data dictionary only says "Treatment A" and "Background therapy B". What are they really?

**What the paper says**

{side(("paper_t1_abstract_drug", "1a", "the study gave <b>sildenafil 20 mg</b> or placebo, three times a day, for 12 weeks."),
      ("paper_t1_bosentan_rule", "1b", "patients already taking <b>bosentan</b> could join if the dose was stable for at least 1 month."))}

| In the data dictionary | In the paper | What it is |
|---|---|---|
| "Treatment A", oral, fixed dose, three times daily | **sildenafil 20 mg three times a day** (crop 1a) | a PDE-5 inhibitor (the same molecule as Viagra). It relaxes the muscle of small vessels, so more blood reaches the fingers |
| "Background therapy B", stable dose for >= 1 month | **bosentan** taken at entry (crop 1b) | an endothelin receptor antagonist. It blocks endothelin, a strong vessel-narrowing hormone. It is approved to **prevent new** ulcers |
| "chronic systemic autoimmune vasculopathy" | **systemic sclerosis** | the disease |

The bosentan rule in the paper is word for word the rule in the dictionary ("stable for at least 1 month").

**What I did:** I do not trust only the names. The code below puts **12 numbers** of the paper next to the same numbers in our CSV files.""")
code(r'''# Task 1: 12 numbers of the paper vs our CSV files
pA, pP = patients[patients.treatment == "A"], patients[patients.treatment == "Placebo"]
pB = patients[patients.background_therapy_B == 1]
facts = [
    ("Patients sildenafil / placebo", "42 / 41", f"{len(pA)} / {len(pP)}"),
    ("Ulcers at entry, total (sildenafil / placebo)", "192 (89 / 103)", f"{len(ulc)} ({ulc.A.sum()} / {(ulc.A == 0).sum()})"),
    ("Centres", "25", f"{patients.centre_id.nunique()}"),
    ("Bosentan patients (sildenafil / placebo)", "28 (15 / 13)", f"{len(pB)} ({(pB.treatment == 'A').sum()} / {(pB.treatment == 'Placebo').sum()})"),
    ("Ulcers in bosentan patients", "80", f"{ulc.B.sum()}"),
    ("Mean ulcers per patient (sildenafil / placebo)", "2.1 / 2.5", f"{pA.baseline_du_count.mean():.1f} / {pP.baseline_du_count.mean():.1f}"),
    ("Per-protocol patients (sildenafil / placebo)", "35 / 38", f"{pA.per_protocol.sum()} / {pP.per_protocol.sum()}"),
    ("Women, %", "78.3", f"{(patients.sex == 'Female').mean() * 100:.1f}"),
    ("Years since first non-Raynaud symptom (S / P)", "9.6 / 4.1",
     f"{pA.years_since_first_non_vasospasm_symptom.mean():.1f} / {pP.years_since_first_non_vasospasm_symptom.mean():.1f}"),
    ("Bosentan, % (sildenafil / placebo)", "35.7 / 31.7", f"{pA.background_therapy_B.mean() * 100:.1f} / {pP.background_therapy_B.mean() * 100:.1f}"),
    ("Randomisation strata", "<3 / >=3 ulcers", "column stratum_du_ge3"),
    ("Visits", "W0, W4, W8, W12", str(sorted(visits.visit_week.unique()))),
]
print(pd.DataFrame(facts, columns=["fact", "paper", "our CSV files"]).to_string(index=False))''')
md(f"""**What I found:** **all 12 numbers match the paper**, even the strange difference in disease duration (9.6 vs 4.1 years). So the synthetic data were made **from the SEDUCE trial**, and A = sildenafil, B = bosentan is safe.

**One more thing the paper says about bosentan** (important to read H correctly):

{crop("paper_t1_bosentan_alone", "1c", "in two big trials bosentan prevented <b>new</b> ulcers but did <b>not</b> make existing ulcers heal faster.", 380)}

**So:**
- bosentan alone is not expected to heal ulcers. H says something else: bosentan may make **sildenafil** work better. The two drugs open the small vessels in two different ways, so H is plausible, but it is a **hypothesis**, not a known fact.
- **H in the paper's words:** *the effect of sildenafil on ulcer healing is larger in patients who already take bosentan.*
- **Wording:** in this notebook I write sildenafil and bosentan. In the code the labels stay `A` and `B`, because these are the values in the CSV files. In version 1 every "A" means sildenafil and every "B" means bosentan.{end(1)}""")

# ---------------- Task 2
task(2, "A", "my results vs the paper",
     "Add a short section comparing your results with the paper: primary HR, B-subgroup result, placebo healing rates and dropouts. Explain why your numbers differ and why the synthetic data cannot be used to draw clinical conclusions.",
     f"""**In simple words:** the data were made from the SEDUCE trial. Do my results give the same numbers as the paper? Where they differ, why?

**How I compare each number:** paper crop → my number → same or different?

**Step 2.1: the main result (primary HR).** The paper gives 4 Cox models: all patients (ITT (intention to treat: everybody as randomised)) and only the patients who took the drug well (per protocol), each without and with adjustment for the number of ulcers at entry. Version 1 (Section 7.2) fitted only the first one, so here I fit all 4.

{side(("paper_t2_primary_hr", "2a", "the main result (all patients): not significant, without and with adjustment."),
      ("paper_t2_per_protocol", "2b", "the same for the per-protocol patients: not significant."))}""")
code(r'''# Task 2, Step 2.1: the 4 Cox models of the paper (version 1, Section 7.2 had only the first one)
# cox_row: one Cox model -> HR, CI and p of the first column (sildenafil)
def cox_row(data, cols, label):
    m = CoxPHFitter().fit(data[["time_weeks", "event_healed", "patient_id"] + cols],
                          duration_col="time_weeks", event_col="event_healed", cluster_col="patient_id")
    r = m.summary.loc[cols[0]]
    return {"model": label, "HR": r["exp(coef)"], "CI low": r["exp(coef) lower 95%"], "CI high": r["exp(coef) upper 95%"], "p": r["p"]}

pp = ulc[ulc.per_protocol == 1]           # only the patients who took the drug well
primary = pd.DataFrame([cox_row(ulc, ["A"], "ITT, unadjusted"),
                        cox_row(ulc, ["A", "baseline_du_count"], "ITT, adjusted for ulcer count"),
                        cox_row(pp, ["A"], "per protocol, unadjusted"),
                        cox_row(pp, ["A", "baseline_du_count"], "per protocol, adjusted")])
primary["paper"] = ["1.33 (0.88-2.00) p=0.18", "1.27 (0.85-1.89) p=0.25", "1.49 (0.98-2.28) p=0.06", "1.43 (0.93-2.19) p=0.10"]
print(primary.round(2).to_string(index=False))''')
md(f"""| Model | Paper | My result | Same? |
|---|---|---|---|
| ITT, unadjusted | 1.33 (0.88 to 2.00), p = 0.18 | **1.42** (0.85 to 2.36), p = 0.18 | same p, HR a bit higher |
| ITT, adjusted for ulcer count | 1.27 (0.85 to 1.89), p = 0.25 | **1.34** (0.82 to 2.19), p = 0.25 | same p, HR a bit higher |
| Per protocol, unadjusted | 1.49 (0.98 to 2.28), p = 0.06 | **1.64** (0.94 to 2.87), p = 0.08 | close |
| Per protocol, adjusted | 1.43 (0.93 to 2.19), p = 0.10 | **1.55** (0.93 to 2.59), p = 0.10 | close |

**So:** the same story as the paper. All HRs are above 1 (in favour of sildenafil) and none is significant. My HRs are about 0.1 higher; Step 2.5 explains why.

**Step 2.2: the bosentan subgroup.** The paper compares sildenafil vs placebo **only in the 28 bosentan patients**, first without adjustment, then adjusted for severity (the number of ulcers at entry).

{crop("paper_t2_bosentan_subgroup", "2c", "in bosentan patients sildenafil looked better: HR 1.75 (p = 0.08). After adjusting for severity, p = 0.41, so the difference <b>disappears</b>.", 400)}""")
code(r'''# Task 2, Step 2.2: sildenafil vs placebo inside each bosentan group, then the same adjusted for severity
# (version 1, Section 9.1 did only the first model)
rows = []
for b_value, label in [(0, "no bosentan"), (1, "bosentan")]:
    sub = ulc[ulc.B == b_value]
    r, r_adj = cox_row(sub, ["A"], label), cox_row(sub, ["A", "baseline_du_count"], label)
    rows.append({"subgroup": label, "patients": sub.patient_id.nunique(), "ulcers": len(sub), "HR": r["HR"],
                 "CI low": r["CI low"], "CI high": r["CI high"], "p": r["p"], "p adjusted for severity": r_adj["p"]})
print(pd.DataFrame(rows).round(2).to_string(index=False))
print("\npaper, bosentan subgroup: HR 1.75 (0.94-3.26), p = 0.08; adjusted for severity p = 0.41")''')
md(f"""| Bosentan subgroup (28 patients, 80 ulcers) | Paper | My result | Same? |
|---|---|---|---|
| HR of sildenafil, unadjusted | 1.75 (0.94 to 3.26), p = 0.08 | **2.24** (0.96 to 5.22), p = 0.06 | same direction, bigger HR |
| p adjusted for severity | **0.41** | **0.06** | **different** |
| Interaction test (sildenafil x bosentan) | not done in the paper | 2.45 (0.90 to 6.72), p = 0.08 (version 1, Section 9.2) | the paper has no such test |

**So:** in the paper, the bosentan result **disappears** when severity is taken into account: bosentan users were sicker patients, and the "better effect" was partly a severity effect. In our synthetic data it does **not** disappear. So whoever made the synthetic data **did not copy the link between bosentan and severity**. I study this in Task 8.

**Step 2.3: the placebo healing rates.** The paper shows the % of ulcers healed at each visit in its Figure 2.""")
code(r'''# Task 2, Step 2.3: % of ulcers healed at W4, W8, W12 (all 192 ulcers), and a simple test at each visit
heal_pct = ulc.groupby("A")[["healed_by_w4", "healed_by_w8", "healed_by_w12"]].mean() * 100
heal_pct.index = ["placebo", "sildenafil"]
print("% of ulcers healed (my data):\n", heal_pct.round(1))
print("paper Figure 2: placebo 29 / 51 / 66, sildenafil 34 / 65 / 78, p = 0.35 / 0.01 / 0.03\n")

# z-test of two %: healed / all ulcers in each group (every ulcer counted as independent)
# Reference: https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportions_ztest.html
for w in ["healed_by_w4", "healed_by_w8", "healed_by_w12"]:
    k, n_ = ulc.groupby("A")[w].sum().values[::-1], ulc.groupby("A")[w].count().values[::-1]
    print(f"{w}: p = {proportions_ztest(k, n_)[1]:.3f}")

# the same bars as the paper's Figure 2
fig, ax = plt.subplots(figsize=(4.2, 2.8))
x = np.arange(3)
for shift, group, colour in [(-0.2, "placebo", GREY), (0.2, "sildenafil", "black")]:
    ax.bar(x + shift, heal_pct.loc[group], 0.4, color=colour, label=group)
    for xi, v in zip(x, heal_pct.loc[group]):
        ax.text(xi + shift, v + 1.5, f"{v:.0f}%", ha="center", fontsize=7)
ax.set(xticks=x, xticklabels=["W4", "W8", "W12"], ylim=(0, 95), ylabel="% of ulcers healed", title="My data (like the paper's Figure 2)")
ax.legend(frameon=False, fontsize=7)
plt.show()''')
md(f"""{crop("paper_t2_figure2_healing", "2d", "% of ulcers healed at each visit (hatched = placebo, black = sildenafil).", 520)}

| % of ulcers healed | W4 | W8 | W12 |
|---|---|---|---|
| Placebo, paper | 29 | 51 | 66 |
| Placebo, my data | **29** | **51** | **66** |
| Sildenafil, paper | 34 | 65 | 78 |
| Sildenafil, my data | **34** | **65** | **78** |

**So:** the same, exactly. The healing % were copied on purpose when the synthetic data were made. The placebo healing is **high** (66% at W12; the paper expected about 30%, see Task 3).

The paper's Figure 2 also prints p-values at each visit (0.35 / 0.01 / 0.03) but does not say which test made them. A simple z-test on my data gives **0.50 / 0.06 / 0.08**, so I **cannot reproduce** them; they must come from another test. Both ignore that the ulcers of one patient are linked. The paper's main analysis (Cox with patients as clusters) gives p = 0.18, the same as mine.

**Step 2.4: the dropouts** (patients who left the study early).""")
code(r'''# Task 2, Step 2.4: who stopped the drug, who was not seen at week 12, why
drop = patients.groupby("treatment").agg(randomised=("patient_id", "size"),
                                         stopped_drug=("discontinued_treatment", "sum"),
                                         not_seen_at_W12=("assessed_w12", lambda s: int((s == 0).sum())),
                                         per_protocol=("per_protocol", "sum"))
# reasons that start with "AE" = adverse event (side effect)
drop["stopped for a side effect"] =patients.discontinuation_reason.fillna("").str.startswith("AE").groupby(patients.treatment).sum()
drop.index = ["sildenafil", "placebo"]
print(drop.T)''')
md(f"""{side(("paper_t2_withdrawals", "2e", "84 patients entered, 83 were analysed (one placebo patient was never evaluated)."),
      ("paper_t2_safety", "2f", "side effects stopped the drug in 5 sildenafil and 3 placebo patients."),
      ("paper_t2_figure1_trial_profile", "2g", "trial profile: 8 sildenafil and 6 placebo patients withdrew; 35 and 38 per protocol."), width=270)}

| Dropouts | Paper | My data | Same? |
|---|---|---|---|
| Randomised / analysed | 84 / 83 (crop 2e) | 83 (42 / 41) | same (the never-evaluated patient is not in the data) |
| Stopped the drug (sildenafil / placebo) | 8 / 6 (crop 2g) | **8 / 5** | close (the missing placebo patient) |
| Stopped for a side effect | 5 / 3 (crop 2f) | **5 / 3** | **same** |
| Per protocol | 35 / 38 (crop 2g) | 35 / 38 | same |

**So:** the dropouts are copied too, even the side effects.

**Step 2.5: why do my numbers differ?** First: how much can the HR move **by chance alone** in a trial of 83 patients? I redraw the 83 patients 200 times (bootstrap (sampling the patients again, with replacement)) and refit the Cox model each time.""")
code(r'''# Task 2, Step 2.5: bootstrap of the primary HR (the same Cox model, refitted on 200 redrawn trials)
# redraw the 83 patients WITH replacement, all ulcers of a patient go together
#   example with 4 patients: [P1, P2, P3, P4] -> [P2, P2, P4, P1]   (P2 twice, P3 missing)
boot_rng = np.random.default_rng(SEED)
ids = patients.patient_id.values
groups = {pid: d for pid, d in ulc[["patient_id", "time_weeks", "event_healed", "A"]].groupby("patient_id")}
boot_hr = []
for b in range(200):
    pick = boot_rng.choice(ids, len(ids))
    # a patient drawn twice gets 2 new ids (P2_0, P2_1), so the robust SE sees 2 patients
    d = pd.concat([groups[p].assign(patient_id=f"{p}_{k}") for k, p in enumerate(pick)])
    boot_hr.append(CoxPHFitter().fit(d, "time_weeks", "event_healed", cluster_col="patient_id").hazard_ratios_["A"])
boot_hr = np.array(boot_hr)
print(f"bootstrap HR: median {np.median(boot_hr):.2f}, 95% range {np.percentile(boot_hr, 2.5):.2f} to {np.percentile(boot_hr, 97.5):.2f}")

fig, ax = plt.subplots(figsize=(4.2, 2.8))
ax.hist(boot_hr, bins=25, color=PURPLE, alpha=.7, edgecolor="white")
ax.axvline(1.33, color="red", lw=2, label="paper 1.33")
ax.axvline(primary.HR[0], color="black", lw=2, ls="--", label=f"my data {primary.HR[0]:.2f}")
ax.set(xlabel="primary HR in a redrawn trial of 83 patients", ylabel="count", title="How much can the HR move by chance?")
ax.legend(frameon=False, fontsize=7)
plt.show()''')
md(f"""**What I found:** just by redrawing the same 83 patients, the HR moves between about **0.9 and 2.5**. The gap between the paper (1.33) and my data (1.42) is tiny compared with this. So the difference is **normal chance**, not a discovery.

**The reasons:**
1. **The data are a copy, not the real patients.** The summary numbers were kept (counts, % healed per visit), but each ulcer got a **new random healing time**. The HR depends on these details, so it moves.
2. **The same totals do not give the same HR.** The HR depends on *who* heals *when* and on how many ulcers each patient has.
3. **Different software.** The paper used SAS; I use lifelines. With only 3 visit times, the way tied times are handled (Breslow or Efron) can move the HR a little.
4. **The severity link was not copied** (Step 2.2).
5. **A small trial gives unstable numbers.** The 95% CI of the primary HR goes from 0.85 to 2.36; 1.33 vs 1.42 is well inside it.

**Step 2.6: why the synthetic data cannot give clinical conclusions**

```
 83 real patients --(a model)--> generator --(random draws)--> our 83 synthetic patients
        ^                                                              |
        |____ any "finding" here comes from the real patients or from the dice
```

- **No new patients.** A signal in the synthetic data is either **copied from the paper** (not new evidence) or **noise of the generator** (not true).
- **We do not know the generator.** Step 2.2 shows that at least one real link (severity) was lost.
- **A clinical claim needs real patients**, ethics approval and a plan written before seeing the data.
- **What synthetic data are good for:** testing code, methods and trial designs. This is what I do in Part B and Part C.{end(2)}""")

# ---------------- Task 3
task(3, "A", "the paper's own limitations", "Note what the paper says about its own limitations.",
     f"""**In simple words:** what do the authors themselves say went wrong, or could be better?

**What the paper says** (the Discussion, pages 5 and 6; one crop per limitation)

{side(("paper_t3_high_placebo", "3a", "the placebo ulcers healed much more than expected (66% at W12, against about 30% in an older trial)."),
      ("paper_t3_inaccurate_time", "3b", "ulcers were checked only every 4 weeks, so the exact healing time is not known."))}

{side(("paper_t3_ccb", "3c", "more placebo patients took calcium channel blockers (another vessel-opening drug), which may have helped them."),
      ("paper_t3_endpoint", "3d", "time to healing is hard to measure; future trials might use the number of ulcers at each visit."))}

{side(("paper_t3_dose_recruitment", "3e", "the dose may be too low, the compliance cut-off was low, and only 83 of 120 patients were recruited (money ran out), so the study is underpowered."),
      ("paper_t3_sample_size_plan", "3f", "the plan: 144 ulcers / 81 healing events for 80% power to see HR 1.74, with a <b>one-sided</b> 5% test."))}

**The limitations**

| # | What the authors say | What it means | Where I look at it |
|---|---|---|---|
| 1 | **Placebo healed too well** (crop 3a) | very good wound care in expert centres; less "room" for sildenafil | placebo 66% in my data too (Task 2); Task 7 shows what it does to power |
| 2 | **Healing time not exact**: visits only at W4, W8, W12 (crop 3b) | an ulcer healed at W8 + 5 days and one at W8 + 25 days both count as "healed at W12" (interval censoring (we only know the healing happened between two visits)) | Task 4: these tied times make the test a bit too optimistic |
| 3 | **Calcium channel blockers** more often in placebo patients (crop 3c) | another drug may have helped the placebo ulcers | |
| 4 | **Endpoint hard to measure**; maybe count ulcers instead (crop 3d) | the authors propose another main endpoint | I test this idea in Task 10 |
| 5 | **Dose may be too low** (20 mg three times a day) (crop 3e) | a real effect may be hidden by a low dose | |
| 6 | **Low compliance cut-off** for per protocol (crop 3e) | the per-protocol group still has patients who took little drug | |
| 7 | **Not enough patients**: 83 instead of 120 (crop 3e) | less power | Task 5 |
| 8 | **Planned one-sided, tested two-sided** (crops 3e, 3f) | even by its own plan the trial was too small | worked out below |

**What the paper does NOT say** (my own reading)
- **No interaction test.** The bosentan finding is a subgroup p-value (0.08) that disappears after adjustment (0.41), but the conclusion still calls it "promising" (crop 3g).
- **The bosentan subgroup was not randomised** (doctors chose who took bosentan), and there was no correction for looking at many subgroups.
- **A chance imbalance at the start:** disease duration 9.6 vs 4.1 years, not discussed.

{crop("paper_t3_conclusion", "3g", "the results are <i>promising</i> in the subgroup of patients taking bosentan.", 380)}

**Limitation 8 by hand.** The paper plans 81 healing events for 80% power to see HR = 1.737 (crop 3f). The Schoenfeld formula (a standard formula for the number of events a Cox test needs) gives:

```
d = 4 x (z_alpha + z_power)^2 / (ln HR)^2        ln(1.737) = 0.552,  (ln HR)^2 = 0.305

one-sided 5% : z = 1.645  ->  d = 4 x (1.645 + 0.842)^2 / 0.305 = 81     <- the paper's 81
two-sided 5% : z = 1.960  ->  d = 4 x (1.960 + 0.842)^2 / 0.305 = 103

power of 81 events with a two-sided test = Phi( sqrt(81 x 0.305 / 4) - 1.96 ) = Phi(0.525) = 70 %, not 80 %
```""")
code(r'''# Task 3: the Schoenfeld formula above for every number of events from 20 to 200 (HR 1.737, as planned)
# Reference: Schoenfeld DA (1983). Biometrics 39:499-503
d_events = np.arange(20, 201)
lnhr = np.log(1.737)
power_one = stats.norm.cdf(np.sqrt(d_events * lnhr**2 / 4) - 1.645)
power_two = stats.norm.cdf(np.sqrt(d_events * lnhr**2 / 4) - 1.960)
print(f"81 events: power one-sided {stats.norm.cdf(np.sqrt(81 * lnhr**2 / 4) - 1.645):.2f}, "
      f"two-sided {stats.norm.cdf(np.sqrt(81 * lnhr**2 / 4) - 1.96):.2f}")

fig, ax = plt.subplots(figsize=(4.2, 2.8))
ax.plot(d_events, power_one * 100, color=ORANGE, label="one-sided (the plan)")
ax.plot(d_events, power_two * 100, color=PURPLE, label="two-sided (what was done)")
ax.axhline(80, ls="--", color="grey"); ax.axvline(81, ls=":", color="black")
ax.set(xlabel="number of healing events", ylabel="power %", title="81 events give 80% only one-sided")
ax.legend(frameon=False, fontsize=7)
plt.show()''')
md(f"""**So:** the "81 events" came from a **one-sided** test. With the two-sided test the authors actually used, the same 81 events give only **70% power**, and this is before counting that ulcers of the same patient are linked. The paper is right that the study was underpowered (crop 3e), and the reason is already in its own plan.{end(3)}""")

# =================================================================================================== PART B
md(f"""# {RED("Part B: can I trust my virtual trials?")}

In version 1 (Section 10) I built a **generator** that makes virtual trials that look like SEDUCE. Part B checks it: are its false alarms real (Task 4), how much power does a trial have (Task 5), and does S4 really check the censoring (Task 6)?

**Before Part B: the generator in one picture** (the helper functions in Setup)

```
 n patients ->  bosentan yes/no (34%)  ->  1 to 8 ulcers each (copied from real patients)
            ->  "healing strength" per patient (frailty: ulcers of one patient heal alike)
            ->  sildenafil or placebo (coin toss)
            ->  healing visit of each ulcer (W4, W8, W12 or not healed)
            ->  last visit of the patient (copied from real patients)
            ->  what the doctor sees: healed only if healed by the last visit
            ->  test of H: Cox with sildenafil, bosentan and sildenafil x bosentan
```

Two checks first: (1) my fast Cox function gives **the same numbers as lifelines**, (2) the **calibration**: the generator must make the Cox model *see* the real effects (version 1, Section 10.7 explains why the generator effect must be bigger).""", box=False)
code(r'''# Before Part B, check 1: my fast Cox function vs lifelines (real data, then 20 random virtual trials)
cl = pd.factorize(ulc.patient_id)[0]          # patient id -> number 0, 1, 2 ...
b, se, p, _ = cox_fit(ulc.time_weeks.values, ulc.event_healed.values, ulc[["A", "B", "A_x_B"]].values, cl)
print("real data, HR of A, B, AxB  fast     :", np.round(np.exp(b), 4), " p:", np.round(p, 4))
print("                            lifelines:", cph_int.summary["exp(coef)"].values.round(4), " p:", cph_int.summary["p"].values.round(4))

# 20 virtual trials of random size and effect: both functions on the same trial, keep the biggest difference
chk_rng = np.random.default_rng(1)
diffs = []
for i in range(20):
    tr = make_trial(int(chk_rng.integers(60, 300)), chk_rng, hr_AxB=float(chk_rng.uniform(0.7, 3)), dropout="model", drop_mult_unhealed=3)
    hr, p_fast, *_ = interaction_test(tr)
    m = CoxPHFitter().fit(to_frame(tr).assign(A_x_B=lambda d: d.A * d.B).drop(columns="last_visit"),
                          "time_weeks", "event_healed", cluster_col="patient_id")
    diffs.append([abs(m.summary.loc["A_x_B", "exp(coef)"] - hr), abs(m.summary.loc["A_x_B", "p"] - p_fast)])
print("20 virtual trials, largest difference: HR %.1e, p %.1e" % tuple(np.max(diffs, axis=0)))''')
code(r'''# Before Part B, check 2: calibration (version 1, Section 10.7, with the fast Cox and a finer search)
SPEED, FRAILTY = 0.15, 0.5                         # healing speed per week and frailty, from version 1, Section 10.7
REAL_HR = {"A": 1.01, "B": 0.80, "AxB": 2.45}      # the HRs of the real data (version 1, Section 9.2)
BASE = (SPEED,) * 3                                 # the same speed at W4, W8 and W12

# for each factor: make the generator effects bigger (log HR x factor), then see what Cox finds in 5 big trials
calib = []
for factor in np.arange(1.20, 1.61, 0.05):
    hr = {k: np.exp(np.log(v) * factor) for k, v in REAL_HR.items()}
    seen = [interaction_test(make_trial(4000, np.random.default_rng(SEED + s), base_h=BASE, frailty=FRAILTY,
                                        hr_A=hr["A"], hr_B=hr["B"], hr_AxB=hr["AxB"]))[0] for s in range(5)]
    calib.append({"factor": round(factor, 2), "generator AxB": hr["AxB"], "Cox sees": np.exp(np.mean(np.log(seen)))})
calib = pd.DataFrame(calib)
# the factor where Cox sees exactly 2.45 (straight line between the 2 closest rows)
#   example: factor 1.35 -> Cox sees 2.436, factor 1.40 -> 2.502, so 2.45 is at about 1.36
FACTOR = float(np.interp(np.log(2.45), np.log(calib["Cox sees"]), calib["factor"]))

def gen(hr_seen):                                   # HR the Cox model should see -> HR inside the generator
    return float(np.exp(FACTOR * np.log(hr_seen)))

GEN = {k: gen(v) for k, v in REAL_HR.items()}
WORLD = dict(base_h=BASE, frailty=FRAILTY, hr_A=GEN["A"], hr_B=GEN["B"])    # the calibrated world, H false
print(calib.round(3).to_string(index=False))
print(f"\nfactor = {FACTOR:.3f}; to make Cox see 2.45, the generator uses an interaction of {GEN['AxB']:.2f}")''')
md("""**What I found:**
- **Check 1:** the fast function and lifelines give the same HRs and p-values (to 4 decimals on the real data; about 0.0001 apart on 20 random virtual trials). So all the virtual trials below are analysed exactly as in version 1, only faster.
- **Check 2:** the factor is **1.36**: to make the Cox model *see* an interaction of 2.45, the generator must put **3.38** inside each patient. (Why: the fast healers in the sildenafil group heal first, so at later visits the open ulcers are mostly slow healers and the drug "looks" weaker. This is called attenuation.)

`WORLD` = the calibrated world **without** the interaction (H false). Every task below starts from it and changes one thing.""", box=False)

# ---------------- Task 4
task(4, "B", "is the 8% false-alarm rate real or noise?",
     "Rerun S3 with at least 2,000 trials, so we know whether the 8% false-alarm rate is real or noise.",
     """**In simple words:** in version 1 (Section 10.9), 300 virtual trials **without** any interaction gave p < 0.05 in **8.0%** (24 of 300). A fair test gives 5%. Is 8% a real problem, or bad luck with only 300 trials?

**The idea.** A simulated rate has its own noise: the **Monte-Carlo standard error** (MC-SE: how much the rate moves if we repeat the whole simulation).

```
MC-SE = sqrt( rate x (1 - rate) / R )

version 1:  24 of R = 300  -> rate 0.080,  MC-SE = sqrt(0.08 x 0.92 / 300) = 0.0157
            95% CI = 8.0 +/- 1.96 x 1.57 = 4.9% to 11.1%    <- CONTAINS 5%: with 300 trials, 8% could be noise

R = 2,000:  a fair test would land in 5.0 +/- 1.96 x sqrt(0.05 x 0.95 / 2000) = 4.0% to 6.0%
            so a rate above about 6% would now be a REAL problem
```

**What I did:** 2,000 virtual trials of 83 patients **without** interaction (true interaction = 1), each analysed with the same interaction test.""")
code(r'''# Task 4: S3 again with 2,000 trials (version 1, Section 10.9 had 300)
t0 = time.time()
null83 = run_trials(2000, 83, np.random.default_rng(SEED), **WORLD)
S3_res = rejection_rate(null83["p"])
print(f"2,000 trials without interaction ({time.time() - t0:.0f} s):", {k: round(v, 2) for k, v in S3_res.items()})

R_axis = np.arange(1, 2001)
running = np.cumsum(null83["p"] < 0.05) / R_axis * 100      # % of false alarms after 1, 2, ..., 2000 trials
band = 1.96 * np.sqrt(0.05 * 0.95 / R_axis) * 100           # where a fair 5% test would be (5 +/- 1.96 x MC-SE)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 2.9))
ax1.plot(R_axis, running, color=PURPLE, label="false-alarm rate so far")
ax1.fill_between(R_axis, 5 - band, 5 + band, color="green", alpha=.15, label="a fair 5% test")
ax1.axvline(300, ls=":", color="black"); ax1.text(330, 13.5, "version 1\n(300 trials)", fontsize=7)
ax1.set(ylim=(0, 16), xlabel="number of virtual trials", ylabel="% with p < 0.05", title="(a) Does the rate settle at 5%?")
ax1.legend(frameon=False, fontsize=6, loc="lower right")
ax2.hist(null83["p"], bins=20, color=PURPLE, alpha=.7, edgecolor="white")
ax2.axhline(100, color="red", ls="--", label="flat = fair test")
ax2.set(xlabel="p-value of the interaction test", ylabel="trials", title="(b) p-values when H is false")
ax2.legend(frameon=False, fontsize=7)
plt.tight_layout(); plt.show()''')
md("""**What I found:** with **2,000** trials the false-alarm rate is **8.25%**, **95% CI 7.1% to 9.5%**.

| | Version 1 | Task 4 |
|---|---|---|
| trials | 300 | **2,000** |
| false alarms | 8.0% | **8.25%** |
| 95% CI | 4.9% to 11.1% (contains 5%) | **7.1% to 9.5%** (does not contain 5%) |
| S3 (3% to 7%) | FAIL, but not proven | **FAIL, proven** |

- Figure (a): after 300 trials the rate still jumps up and down; it settles after about 1,000 trials, **above** the green "fair" band.
- Figure (b): the p-values are flat in the middle, but the first bar (p < 0.05) is too tall.

**Why?** A known reason: the robust SE (the SE that allows for ulcers of one patient being linked) is a bit **too small when there are few patients** (Mancl and DeRouen 2001), and the interaction is estimated mostly from the small placebo + bosentan group (13 patients in SEDUCE). The tied visit times (Task 3, limitation 2) add a little. If this is the reason, the problem should **shrink with more patients**:""")
code(r'''# Task 4: the same world with 200 and 400 patients (1,000 trials each)
persist = [{"patients": 83, **S3_res}]
for n_ in [200, 400]:
    persist.append({"patients": n_, **rejection_rate(run_trials(1000, n_, np.random.default_rng(SEED + n_), **WORLD)["p"])})
print(pd.DataFrame(persist).round(2).to_string(index=False))''')
md(f"""**What I found:** **8.3%** at 83 patients, **7.2%** at 200, **6.8%** at 400. The excess **shrinks** as the trial grows, so it is the known small-sample problem.

**So:**
- the 8% was **real**, not noise. The test is a bit "too optimistic": about 1 false alarm in 12 instead of 1 in 20.
- in a trial of SEDUCE size, a "p = 0.05" from this test is really closer to p = 0.08, and our observed p = 0.08 is really closer to p = 0.12.
- **Simple fixes for a future analysis:** a small-sample correction of the robust SE, or a **permutation test** (shuffle the sildenafil labels inside the bosentan groups many times and see how often a result as big as ours appears).{end(4)}""")

# ---------------- Task 5
task(5, "B", "power table",
     "Replace the single 2.45 scenario with a grid of effect sizes and sample sizes, and give a power table.",
     """**In simple words:** version 1 (Section 10.9) tested only one effect size (2.45, the value we observed). But the true effect is unknown (CI 0.90 to 6.72). How much **power** (the chance to find the effect if it is real) does a trial have for **each** effect and **each** trial size?

**What I did:**
- effect sizes (interaction HR as the Cox model sees it): **1.0** (= false alarms), **1.5, 2.0, 2.45, 3.0**
- trial sizes: **83** (SEDUCE), **120** (SEDUCE plan), **200, 300, 400, 600** patients
- 1,000 virtual trials per cell (the cell 1.0 / 83 reuses the 2,000 of Task 4). About 5 minutes.""")
code(r'''# Task 5: power grid, 5 effect sizes x 6 trial sizes
HR_GRID = [1.0, 1.5, 2.0, 2.45, 3.0]
N_GRID = [83, 120, 200, 300, 400, 600]
t0 = time.time()
rows = []
grid_rng = np.random.default_rng(SEED + 5)
for n_ in N_GRID:
    for h in HR_GRID:
        # 1,000 trials per cell; the cell 1.0 / 83 patients is the 2,000 trials of Task 4
        res = null83 if (h == 1.0 and n_ == 83) else run_trials(1000, n_, grid_rng, **{**WORLD, "hr_AxB": gen(h)})
        rr = rejection_rate(res["p"])
        rows.append({"patients": n_, "true interaction HR": h, "power %": rr["rate %"], "MC-SE %": rr["MC-SE %"]})
    print(f"n = {n_} done ({time.time() - t0:.0f} s)")
power_long = pd.DataFrame(rows)
power_table = power_long.pivot(index="patients", columns="true interaction HR", values="power %").round(1)
print("\nPOWER TABLE (% of trials with p < 0.05; column 1.0 = false alarms)\n", power_table)

# patients for 80% power: straight line between the 2 sizes around 80%
#   example HR 2.0: 200 patients 67.8%, 300 patients 83.5% -> 200 + (80 - 67.8) / (83.5 - 67.8) x 100 = 278
def n_for_80(h):
    col = power_table[h].values
    if col.max() < 80:
        return "more than 600"
    i = np.argmax(col >= 80)
    return round(N_GRID[i - 1] + (80 - col[i - 1]) * (N_GRID[i] - N_GRID[i - 1]) / (col[i] - col[i - 1]))
print("\npatients needed for 80% power:", {h: n_for_80(h) for h in HR_GRID[1:]})

fig, ax = plt.subplots(figsize=(4.6, 3))
for c, h in zip(plt.cm.viridis(np.linspace(0, .9, len(HR_GRID))), HR_GRID):
    d = power_long[power_long["true interaction HR"] == h]
    ax.errorbar(d.patients, d["power %"], yerr=1.96 * d["MC-SE %"], marker="o", ms=3, color=c, capsize=2, label=f"true HR {h}")
ax.axhline(80, ls="--", color="green"); ax.axhline(5, ls=":", color="red"); ax.axvline(83, ls=":", color="grey")
ax.set(xlabel="patients in the trial", ylabel="power %", title="Power to detect sildenafil x bosentan", ylim=(0, 100))
ax.legend(frameon=False, fontsize=6)
plt.show()''')
md(f"""**What I found** (% of 1,000 virtual trials with p < 0.05):

| patients \\ true interaction HR | 1.0 (false alarms) | 1.5 | 2.0 | 2.45 | 3.0 |
|---|---|---|---|---|---|
| **83** (SEDUCE) | 8.2 | 20.1 | 37.7 | **54.1** | 67.4 |
| 120 (SEDUCE plan) | 7.6 | 20.9 | 48.7 | 68.5 | 80.8 |
| 200 | 6.1 | 32.2 | 67.8 | 86.4 | 94.2 |
| 300 | 5.6 | 41.9 | **83.5** | 96.4 | 99.4 |
| 400 | 4.7 | 55.8 | 92.4 | 98.5 | 100 |
| 600 | 6.3 | 69.8 | 97.9 | 100 | 100 |

**Patients needed for 80% power:** about **171** if the true interaction is 2.45, about **278** if it is 2.0, **more than 600** if it is 1.5.

**So:**
- **At 83 patients the trial was badly underpowered for H:** 20% power if the truth is 1.5, 38% if 2.0, 54% if 2.45. Even if H were true with the size we saw, a trial like SEDUCE would miss it about half of the time.
- **2.45 is probably too optimistic** (winner's curse, Task 9), so a realistic planning number is **about 300 patients**.
- The column 1.0 repeats Task 4: 8.2% false alarms at 83 patients, about 5-6% from 300 patients.

> **Hand check without simulation**
> ```
> SE of the log interaction at 83 patients = 0.51 (version 1, Section 9.2);  true HR 2.0 -> ln 2.0 = 0.69
> for 80% power we need ln HR / SE >= 1.96 + 0.84 = 2.80  ->  SE <= 0.69 / 2.80 = 0.25
> SE falls like 1/sqrt(n):  n = 83 x (0.51 / 0.25)^2 = about 350 patients
> ```
> The same order as the simulation (278). An interaction is expensive: its variance is the **sum** of the variances of two subgroup effects.{end(5)}""")

# ---------------- Task 6
task(6, "B", "S4 fixed",
     "Fix S4 so that it checks \"no healing after the last visit\" directly, and explain the results, including the calibrated ones.",
     """**In simple words:** in version 1 (Section 10.8), S4 checked "times are only 4, 8, 12" and "healed times are 12 or less". Both are true **because the code forces them**, so S4 **could never fail**. A check that cannot fail tells us nothing.

**The fix:** the generator now keeps the last visit of every patient, so S4 checks ulcer by ulcer:

```
1. healed ulcer    ->  healing visit <= last visit of its patient   (no healing seen after the patient left)
2. censored ulcer  ->  time == last visit                            (censored exactly when we stopped watching)
3. times only 4, 8, 12        4. 1 to 8 ulcers per patient
```

**What I did:** I run S4 on (a) the **real data**, (b) the generator **without** interaction, (c) the **calibrated** generator (interaction 2.45), and (d) a generator **broken on purpose** (it lets ulcers heal after the patient left), to prove that the check **can** fail.""")
code(r'''# Task 6: S4 checked directly (replaces S4 of version 1, Section 10.8)
# the 4 checks of S4 on one dataset (t = time, e = healed, last_u = last visit of the patient of each ulcer)
def S4_check(t, e, last_u, pid):
    t, e, last_u = np.asarray(t, float), np.asarray(e), np.asarray(last_u, float)
    return {"healed -> visit <= last visit": bool((t[e == 1] <= last_u[e == 1]).all()),
            "censored -> time == last visit": bool((t[e == 0] == last_u[e == 0]).all()),
            "times only 4/8/12": bool(np.isin(t, [4, 8, 12]).all()),
            "1 to 8 ulcers per patient": bool(pd.Series(pid).value_counts().between(1, 8).all()),
            "ulcers healed after last visit (count)": int((t[e == 1] > last_u[e == 1]).sum())}

# 3 big virtual trials: no interaction, calibrated, and broken on purpose (healing allowed after the last visit)
s4_rng = np.random.default_rng(SEED + 7)
null_tr = make_trial(5000, s4_rng, **WORLD)
cal_tr = make_trial(5000, s4_rng, **{**WORLD, "hr_AxB": GEN["AxB"]})
bug_tr = make_trial(5000, s4_rng, **{**WORLD, "hr_AxB": GEN["AxB"]}, bug_ignore_last=True)
s4 = pd.DataFrame({
    "real data": S4_check(ulc.time_weeks, ulc.event_healed, ulc.last_assessed_week, ulc.patient_id),
    "no interaction": S4_check(null_tr["t"], null_tr["e"], null_tr["last_u"], null_tr["pid"]),
    "calibrated (2.45)": S4_check(cal_tr["t"], cal_tr["e"], cal_tr["last_u"], cal_tr["pid"]),
    "BROKEN on purpose": S4_check(bug_tr["t"], bug_tr["e"], bug_tr["last_u"], bug_tr["pid"])})
print(s4.to_string())''')
md(f"""**What I found:**

| Dataset | No healing after the last visit | Censored exactly at the last visit | Ulcers healed after the last visit |
|---|---|---|---|
| Real data | True | True | 0 |
| Generator, no interaction (5,000 patients) | True | True | 0 |
| Generator, calibrated (5,000 patients) | True | True | 0 |
| **Generator broken on purpose** | **False** | True | **213** |

**So:**
- **Real data:** consistent. No ulcer healed after its patient's last visit.
- **Both generators (no interaction and calibrated): S4 PASS**, now with a check that means something.
- **The broken generator is caught** (213 ulcers "healed" after the patient left). So the new S4 **can** fail.
- **But:** the generators pass because the last step of the generator enforces the rule. So S4 checks that **the code does what it says**; it does not prove that the virtual patients are realistic. That is the job of S1 and S2 (version 1, Section 10.8).{end(6)}""")

# =================================================================================================== PART C
md(f"""# {RED("Part C: what the virtual trials teach about H")}

Now that the generator is checked, I use it for **"what if" questions** that the real 83 patients cannot answer: realistic scenarios (Task 7), can confounding create a fake interaction (Task 8), is our 2.45 inflated (Task 9), which design is best (Task 10), and do the answers survive another generator (Task 11).""", box=False)

# ---------------- Task 7
task(7, "C", "four-cell scenarios",
     "Four-cell scenarios: define the healing % in each group (A/Placebo × B/no B) from plausible published values, and report the power each scenario gives.",
     """**In simple words:** HRs are hard to imagine. A doctor thinks in **% of ulcers healed at week 12** in four groups:

```
                  no bosentan     bosentan
 placebo             p00             p01
 sildenafil          p10             p11
```

H is about the **extra** gain of sildenafil in the bosentan column.

**Where the numbers come from**

| Source | Value used |
|---|---|
| SEDUCE Figure 2 (Task 2, crop 2d) | placebo 66%, sildenafil 78% at W12 |
| SEDUCE bosentan subgroup (Task 2, crop 2c) | HR 1.75 for sildenafil in bosentan users |
| Older bosentan trial, quoted by the paper (Task 3, crops 3a and 3f) | about 30% healed on placebo; the SEDUCE plan expected 30% -> 50% |
| Bosentan alone does not speed up healing (Task 1, crop 1c) | placebo + bosentan = placebo without bosentan (except scenario 2) |
| My synthetic data | 73 / 56 / 72 / 85 % |

| Scenario | p00 | p01 | p10 | p11 | Story |
|---|---|---|---|---|---|
| 0. no synergy | 66 | 66 | 78 | 78 | sildenafil helps everybody the same. H false |
| 1. paper's subgroup | 66 | 66 | 71 | 85 | small effect without bosentan, HR about 1.75 with it |
| 2. like my data | 73 | 56 | 72 | 85 | bosentan users heal worse on placebo (sicker); sildenafil works only with bosentan |
| 3. old placebo rate | 30 | 30 | 30 | 50 | 30% placebo; +20 points only with bosentan |
| 4. high placebo rate | 66 | 66 | 66 | 86 | 66% placebo; the same +20 points only with bosentan |

> **From "% healed" to the generator, by hand**
> A constant speed lambda gives P(healed by W12) = 1 - e^(-12 lambda), so **lambda = -ln(1 - p) / 12**.
> ```
> scenario 4:  p00 = p01 = p10 = 0.66 -> lambda = -ln(0.34)/12 = 0.0899     p11 = 0.86 -> -ln(0.14)/12 = 0.1638
>              interaction HR = 0.1638 / 0.0899 = 1.82
> scenario 3:  0.30 -> 0.0297,  0.50 -> 0.0578                               interaction HR = 1.94
> ```
> The same +20 points give a **different HR**. The code uses the same idea with the frailty of the generator, and checks every scenario on 20,000 virtual patients (column "virtual check").""")
code(r'''# Task 7: four-cell scenarios -> generator -> power at 83, 200, 400 patients (1,000 trials each)
SCEN = {"0. no synergy": (66, 66, 78, 78), "1. paper's subgroup": (66, 66, 71, 85),
        "2. like my data": (73, 56, 72, 85), "3. old placebo rate": (30, 30, 30, 50),
        "4. high placebo rate": (66, 66, 66, 86)}

# 4 % -> generator: speed from placebo without bosentan, then the 3 HRs as ratios of hazards (by hand above)
def scenario_world(p00, p01, p10, p11):
    H = {k: H12_from_pct(v / 100, FRAILTY) for k, v in dict(p00=p00, p01=p01, p10=p10, p11=p11).items()}
    return dict(base_h=(H["p00"] / 12,) * 3, frailty=FRAILTY, hr_A=H["p10"] / H["p00"], hr_B=H["p01"] / H["p00"],
                hr_AxB=H["p11"] * H["p00"] / (H["p10"] * H["p01"]))

def simple_int_hr(p00, p01, p10, p11):          # the hand formula above (no frailty), only for the table
    lam = lambda p: -np.log(1 - p / 100)
    return (lam(p11) / lam(p01)) / (lam(p10) / lam(p00))

t0 = time.time()
c7_rng = np.random.default_rng(SEED + 70)
rows = []
for name, cells in SCEN.items():
    w = scenario_world(*cells)
    # check: 20,000 patients all followed to W12 must give back the 4 % of the scenario
    chk = to_frame(make_trial(20000, c7_rng, **w, dropout="model", q4=0, q8=0))
    got = (chk.groupby(["A", "B"]).event_healed.mean() * 100).round(0).astype(int).tolist()
    row = {"scenario": name, "cells %": "/".join(map(str, cells)), "virtual check": "/".join(map(str, got)),
           "interaction HR (by hand)": simple_int_hr(*cells)}
    for n_ in [83, 200, 400]:
        row[f"power n={n_} %"] = rejection_rate(run_trials(1000, n_, c7_rng, **w)["p"])["rate %"]
    rows.append(row)
    print(name, f"({time.time() - t0:.0f} s)")
c7 = pd.DataFrame(rows)
print(c7.round(2).to_string(index=False))

fig, ax = plt.subplots(figsize=(4.6, 2.9))
x = np.arange(len(c7))
for i, (n_, c) in enumerate(zip([83, 200, 400], ["#b39ddb", "#7e57c2", "#4527a0"])):
    ax.bar(x + (i - 1) * 0.26, c7[f"power n={n_} %"], 0.26, color=c, label=f"{n_} patients")
ax.axhline(80, ls="--", color="green"); ax.axhline(5, ls=":", color="red")
ax.set_xticks(x); ax.set_xticklabels([s.split(". ")[0] for s in c7.scenario])
ax.set(xlabel="scenario", ylabel="power %", title="Four-cell scenarios: power to detect H", ylim=(0, 100))
ax.legend(frameon=False, fontsize=6)
plt.show()''')
md(f"""**What I found:**

| Scenario | 4 cells (%) | virtual check | interaction HR | power 83 | power 200 | power 400 |
|---|---|---|---|---|---|---|
| 0. no synergy | 66/66/78/78 | 65/67/78/78 | 1.00 | 6.7 | 5.0 | 6.1 |
| 1. paper's subgroup | 66/66/71/85 | 66/66/72/84 | 1.53 | **20.4** | 35.3 | 57.0 |
| 2. like my data | 73/56/72/85 | 73/56/71/85 | 2.38 | 55.1 | 86.3 | 99.0 |
| 3. old placebo rate | 30/30/30/50 | 30/30/30/50 | 1.94 | 23.7 | 45.6 | 71.1 |
| 4. high placebo rate | 66/66/66/86 | 66/66/66/86 | 1.82 | 32.5 | 59.5 | 85.8 |

**So:**
- **The generator reproduces every scenario** within 1-2 points.
- **Scenario 0:** 5-7% "power" = only false alarms, as it should be.
- **Scenario 1 (the paper's own subgroup):** only **20% power at 83 patients**. If the paper's subgroup result were the truth, SEDUCE had about **1 chance in 5** to show H.
- **Scenario 2 (like my data):** 55% at 83, 86% at 200. Only a strong synergy gives a reasonable chance.
- **Scenarios 3 vs 4:** the same +20 points give **more** power with a 66% placebo rate than with 30% (33 / 60 / 86% vs 24 / 46 / 71%), because more healings = more events, and the Cox test's precision depends on the number of events.
- **Lesson for Task 3, limitation 1:** "the placebo healed too well" is only half of the story. A high placebo rate does not by itself lower the power; what hurt SEDUCE is that the sildenafil gain was smaller than planned (HR 1.33 instead of 1.74) and there were fewer patients.{end(7)}""")

# ---------------- Task 8
task(8, "C", "confounding",
     "Confounding: make sicker patients more likely to take B, set the true interaction to 1, and report how often a \"significant\" interaction appears.",
     """**In simple words:** bosentan was **not** given by a coin toss. Doctors give it to patients with more severe ulcer disease. If sicker patients take bosentan more, can the test say "sildenafil works better with bosentan" **although it is not true**? (confounding (a third thing, here severity, linked to both bosentan and healing))

**The world I build** (true interaction = 1, bosentan itself does nothing):

```
 severe = 3 or more ulcers at entry
 P(bosentan | severe) = 65%,  P(bosentan | not severe) = 20%      -> about 34% overall, like the trial
 severe patients heal slower;  sildenafil still randomised 1:1
```

| | World | Analysis |
|---|---|---|
| 8a | bosentan random (reference) | standard test |
| 8b | sicker patients take bosentan; sildenafil effect the **same** for all | standard test |
| 8c | sicker patients take bosentan; sildenafil works **better in severe patients**, nothing to do with bosentan | standard test |
| 8d | the same world as 8c | test **adjusted** for severity |

2,000 trials of 83 patients each, then 8c and 8d again with 300 patients.""")
code(r'''# Task 8: confounding (the true sildenafil x bosentan interaction is 1 in every world)
CONF = dict(base_h=BASE, frailty=FRAILTY, hr_B=1.0, hr_AxB=1.0)     # bosentan does nothing, no interaction
# (name, world, adjusted?)  "confounded" = severity decides who takes bosentan
specs = [("8a bosentan random", dict(CONF, hr_A=gen(1.33)), False),
         ("8b sicker take bosentan", dict(CONF, hr_A=gen(1.33), b_mode="confounded"), False),
         ("8c + sildenafil better if severe", dict(CONF, hr_A=gen(1.0), hr_A_severe=gen(2.0), b_mode="confounded"), False),
         ("8d = 8c, adjusted for severity", dict(CONF, hr_A=gen(1.0), hr_A_severe=gen(2.0), b_mode="confounded"), True)]
t0 = time.time()
rows = []
# the 4 worlds with 83 patients (2,000 trials), then 8c and 8d with 300 patients (1,000 trials)
for (name, world, adj), (R, n_, seed) in [(s, (2000, 83, SEED + 80)) for s in specs] + [(s, (1000, 300, SEED + 81)) for s in specs[2:]]:
    res = run_trials(R, n_, np.random.default_rng(seed), adjust=adj, **world)
    rr = rejection_rate(res["p"])
    rows.append({"world": name, "patients": n_, "false alarms %": rr["rate %"], "CI low %": rr["CI low %"],
                 "CI high %": rr["CI high %"], "median fake interaction HR": np.median(res["hr"])})
    print(name, n_, f"({time.time() - t0:.0f} s)")
c8 = pd.DataFrame(rows)
tmp = make_trial(20000, np.random.default_rng(1), **specs[1][1])     # check that the world is built as planned
print(f"\ncheck: bosentan {tmp['B'].mean():.0%} overall, {tmp['B'][tmp['S'] == 1].mean():.0%} if severe, {tmp['B'][tmp['S'] == 0].mean():.0%} if not")
print(c8.round(2).to_string(index=False))''')
md(f"""**What I found:**

| World | Patients | "Significant" interactions (true = 1) | 95% CI | Typical fake interaction HR |
|---|---|---|---|---|
| 8a bosentan random | 83 | 6.9% | 5.8 to 8.0 | 1.01 |
| 8b sicker take bosentan | 83 | **7.7%** | 6.6 to 9.0 | 1.00 |
| 8c + sildenafil better if severe | 83 | **14.2%** | 12.7 to 15.8 | **1.38** |
| 8d = 8c, adjusted for severity | 83 | 9.1% | 7.9 to 10.4 | 0.99 |
| 8c | 300 | **26.6%** | 24.0 to 29.4 | 1.38 |
| 8d | 300 | **5.1%** | 3.9 to 6.6 | 1.00 |

**So:**
- **8b: confounding alone does not create a fake interaction** (7.7%, close to 6.9%). Sildenafil is still randomised inside each bosentan group, so each comparison stays fair.
- **8c: if sildenafil works better in severe patients, a fake interaction appears 14% of the time**, and **27% at 300 patients**. A bigger trial makes it **worse**: a bias does not go away with more patients, it becomes more "significant".
- **8d: adjusting for severity removes it** (5.1% at 300 patients).

> **Why: a sildenafil x bosentan interaction can be a sildenafil x severity interaction in disguise** (rough numbers)
> ```
>                    share severe    sildenafil HR in that group
>  bosentan users        60 %        0.6 x 2.0 + 0.4 x 1.0 ~ 1.6
>  non-users             20 %        0.2 x 2.0 + 0.8 x 1.0 ~ 1.2
>  ratio = 1.6 / 1.2 ~ 1.3   <- looks like "sildenafil works better with bosentan"
> ```
> Bosentan only **marks** the severe patients.

**Link to the paper:** this is what the paper saw (crop 2c): the bosentan subgroup went from p = 0.08 to **p = 0.41** after adjusting for severity. So a future test of H must **adjust for severity**.{end(8)}""")

# ---------------- Task 9
task(9, "C", "winner's curse",
     "Winner's curse: simulate trials with a smaller true effect and show how inflated the observed estimates are when p is near 0.05–0.10.",
     """**In simple words:** our interaction estimate was 2.45 with p = 0.08. If the **true** effect were smaller, would a trial like ours still often show a big estimate when p is close to significance?

**What I did:** true interaction HR = **1.5**, 83 patients, **5,000** virtual trials. I compare all trials, the trials with p < 0.05, and the trials with 0.05 <= p < 0.10 (like ours). Then again with true HR 1.25 and 2.0 (3,000 trials each).""")
code(r'''# Task 9: winner's curse (83 patients, true interaction 1.25 / 1.5 / 2.0)
t0 = time.time()
rows, wc_res = [], {}
for h, R in [(1.25, 3000), (1.5, 5000), (2.0, 3000)]:
    res = run_trials(R, 83, np.random.default_rng(SEED + 90), **{**WORLD, "hr_AxB": gen(h)})
    wc_res[h] = res
    sig, near = res["p"] < 0.05, (res["p"] >= 0.05) & (res["p"] < 0.10)     # "significant" and "nearly", like ours
    # exaggeration = selected log-HR / true log-HR
    #   example: true 1.5 -> log 0.405; significant trials median |log HR| 1.05 -> 1.05 / 0.405 = 2.6 times
    rows.append({"true HR": h, "trials": R, "power %": 100 * sig.mean(),
                 "median HR, all trials": np.median(res["hr"]),
                 "median HR, 0.05<=p<0.10": np.median(res["hr"][near]),
                 "median HR, p<0.05": np.median(res["hr"][sig]),
                 "exaggeration (log scale)": np.median(np.abs(res["b"][sig])) / np.log(h),
                 "% of p<0.05 with HR<1 (wrong sign)": 100 * (res["hr"][sig] < 1).mean()})
    print(f"true HR {h} done ({time.time() - t0:.0f} s)")
print(pd.DataFrame(rows).round(2).T)

res = wc_res[1.5]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3))
# red = p < 0.05, orange = 0.05 to 0.10, grey = the rest
colour =np.where(res["p"] < 0.05, "crimson", np.where(res["p"] < 0.10, ORANGE, "#bdbdbd"))
ax1.scatter(res["hr"], res["p"], s=3, c=colour, alpha=.5)
ax1.axhspan(0.05, 0.10, color=ORANGE, alpha=.12)
ax1.axvline(1.5, color="green", lw=2, label="true HR 1.5")
ax1.axvline(cph_int.summary.loc["A_x_B", "exp(coef)"], color="black", ls="--", label="our 2.45")
ax1.set(xscale="log", yscale="log", xlabel="observed interaction HR", ylabel="p-value", title="(a) 5,000 trials, true interaction 1.5")
ax1.legend(frameon=False, fontsize=6, loc="lower left")
bins = np.logspace(np.log10(0.2), np.log10(15), 40)
ax2.hist(res["hr"], bins=bins, color="#bdbdbd", label="all trials", density=True)
ax2.hist(res["hr"][(res["p"] >= .05) & (res["p"] < .10)], bins=bins, color=ORANGE, alpha=.7, label="0.05 <= p < 0.10", density=True)
ax2.hist(res["hr"][res["p"] < .05], bins=bins, color="crimson", alpha=.5, label="p < 0.05", density=True)
ax2.axvline(1.5, color="green", lw=2)
ax2.set(xscale="log", xlabel="observed interaction HR", ylabel="density", title="(b) Selected trials overestimate")
ax2.legend(frameon=False, fontsize=6)
plt.tight_layout(); plt.show()''')
md(f"""**What I found:**

| True interaction | Power | Median HR, all trials | Median HR, 0.05 <= p < 0.10 | Median HR, p < 0.05 | Exaggeration (log scale) | Wrong sign among p < 0.05 |
|---|---|---|---|---|---|---|
| 1.25 | 11% | 1.27 | 2.14 | 2.73 | 4.6 x | 11% |
| **1.5** | 19% | 1.54 | **2.17** | **2.84** | **2.6 x** | 2% |
| 2.0 | 39% | 2.06 | 2.21 | 3.07 | 1.6 x | 0.2% |

**So:**
- **All trials together are fair:** with a true interaction of 1.5, the median observed HR is 1.54.
- **The selected trials are not:** trials with p < 0.05 show **2.84** (the effect on the log scale is exaggerated **2.6 times**: type M error (M = magnitude)). Trials with p between 0.05 and 0.10, like ours, show about **2.2**.
- With a true HR of 1.25, **11% of the "significant" trials point the wrong way** (type S error (S = sign)).
- **For us:** our 2.45 with p = 0.08 sits exactly where trials land when the truth is only 1.25 to 2.0.

> **Why p between 0.05 and 0.10 fixes the size of the estimate, by hand**
> ```
> SE of the log interaction with 83 patients ~ 0.51
> p in [0.05, 0.10]  <=>  |z| in [1.645, 1.96]  <=>  |log HR| in [0.84, 1.00]  <=>  HR between 2.3 and 2.7
> ```
> So **any** trial of this size with p between 0.05 and 0.10 shows an HR of about 2.3 to 2.7. Our 2.45 is exactly there. **So 2.45 should not be used to plan the next trial; 1.5 to 2.0 is safer.**{end(9)}""")

# ---------------- Task 10
task(10, "C", "which design is best?",
     "Design comparison: compare randomising A within B strata, enriching for B users, and using a patient-level endpoint (number of ulcers at week 12). Which reaches 80% power with the fewest patients?",
     """**In simple words:** if we run a new trial to test H, how should we design it to need the fewest patients?

**Planning value:** because of the winner's curse (Task 9) I plan for a true interaction of **2.0**, not 2.45.

| Design | What changes | Why it could help |
|---|---|---|
| D0 SEDUCE-like | coin toss, 34% bosentan, Cox on each ulcer | reference |
| D1 stratify | sildenafil randomised 1:1 **inside** each bosentan group | no chance imbalance inside the small bosentan group |
| D2 enrich | recruit **50%** bosentan users (+ stratified) | the interaction is most precise when the two groups are equal |
| D3 count | **number of active ulcers at W12** per patient (Poisson regression (a model for counts) with robust SE) | one number per patient, simpler; the paper proposes it (crop 3d) |
| D4 enrich + count | D2 and D3 together | |

**Assumption for the count:** new ulcers appear as in the real data and do **not** depend on the drugs.

500 virtual trials per design and size (about 3 minutes).""")
code(r'''# Task 10: 5 designs x 6 trial sizes, 500 virtual trials each, true interaction 2.0
new_mean = visits.loc[visits.visit_week == 12, "active_new_du"].mean()     # new ulcers per patient at W12 (real data)
print(f"new ulcers active at W12 in the real data: {new_mean:.2f} per patient")

# count endpoint: Poisson regression, open ulcers at the end ~ sildenafil + bosentan + interaction + log(ulcers at entry)
# robust SE (HC0) because the counts vary more than Poisson expects
# Reference: https://www.statsmodels.org/stable/generated/statsmodels.genmod.generalized_linear_model.GLM.html
def count_test(tr):
    X = np.column_stack([np.ones(tr["n"]), tr["A"], tr["B"], tr["A"] * tr["B"], np.log(tr["n_ulc"])])
    fit = sm.GLM(tr["count_end"], X, family=sm.families.Poisson()).fit(cov_type="HC0")
    return np.exp(fit.params[3]), fit.pvalues[3]

H_PLAN = 2.0                                   # winner's curse (Task 9): plan with 2.0, not 2.45
# design name: (what changes in the generator, which test)
DESIGNS = {"D0 SEDUCE-like": (dict(), "cox"),
           "D1 stratify": (dict(randomise="strat_B"), "cox"),
           "D2 enrich 50%": (dict(randomise="strat_B", p_B=0.5), "cox"),
           "D3 count at W12": (dict(new_du_mean=new_mean), "count"),
           "D4 enrich + count": (dict(randomise="strat_B", p_B=0.5, new_du_mean=new_mean), "count")}
N_DESIGN = [100, 150, 200, 300, 400, 500]
t0 = time.time()
rows = []
for dname, (extra, endpoint) in DESIGNS.items():
    d_rng = np.random.default_rng(SEED + 100)
    for n_ in N_DESIGN:
        world = {**WORLD, "hr_AxB": gen(H_PLAN), **extra}
        ps = [interaction_test(tr)[1] if endpoint == "cox" else count_test(tr)[1]
              for tr in (make_trial(n_, d_rng, **world) for _ in range(500))]
        rr = rejection_rate(ps)
        rows.append({"design": dname, "patients": n_, "power %": rr["rate %"], "MC-SE %": rr["MC-SE %"]})
    print(dname, f"({time.time() - t0:.0f} s)")
design_long = pd.DataFrame(rows)
design_table = design_long.pivot(index="design", columns="patients", values="power %").round(1)

def n80(row):                                  # the same straight-line rule as in Task 5
    v = row.values
    if v.max() < 80:
        return np.nan
    i = np.argmax(v >= 80)
    return N_DESIGN[0] if i == 0 else N_DESIGN[i - 1] + (80 - v[i - 1]) * (N_DESIGN[i] - N_DESIGN[i - 1]) / (v[i] - v[i - 1])
design_table["patients for 80%"] = design_table.apply(n80, axis=1).round(0)
print(design_table)

fig, ax = plt.subplots(figsize=(4.6, 3))
for (dname, d), c in zip(design_long.groupby("design", sort=False), plt.cm.tab10.colors):
    ax.errorbar(d.patients, d["power %"], yerr=1.96 * d["MC-SE %"], marker="o", ms=3, capsize=2, color=c, label=dname)
ax.axhline(80, ls="--", color="green")
ax.set(xlabel="patients", ylabel="power %", ylim=(0, 100), title=f"Design comparison (true interaction {H_PLAN})")
ax.legend(frameon=False, fontsize=6)
plt.show()''')
md(f"""**What I found:**

| Design | Patients for 80% power (true interaction 2.0) |
|---|---|
| D0 SEDUCE-like | about 275 |
| D1 stratify by bosentan | about 285 (no real gain) |
| **D2 enrich to 50% bosentan** | **about 250 (the fewest)** |
| D3 count of ulcers at W12 | about 465 |
| D4 enrich + count | about 420 |

(MC-SE about 2 points per cell, so differences under about 25 patients are within noise.)

**So:**
- **Enrichment wins**, saving about 10% of the patients.
- **Stratifying alone does not help at these sizes** (with 250+ patients the bosentan group is already balanced by chance), but it costs nothing and makes the trial more credible.
- **The count endpoint is clearly worse** although the paper proposes it: one number at one visit throws away *when* each ulcer healed, the counts vary much more than a Poisson model expects, and new ulcers add noise. It is a good **secondary** endpoint, not a replacement. (If sildenafil + bosentan also prevented new ulcers, the count would do better.)

> **Why enrichment helps, by hand**
> ```
> variance of the log interaction ~ 4/d1 + 4/d0     (d1, d0 = healing events in bosentan users / non-users)
> 200 patients, about 320 events:
>   34% bosentan: d1 = 109, d0 = 211  ->  4/109 + 4/211 = 0.0557
>   50% bosentan: d1 = 160, d0 = 160  ->  4/160 + 4/160 = 0.0500     (10% smaller variance, like 11% more patients)
> ```

**Recommended design:** time to healing of each ulcer (as SEDUCE), **about 50% bosentan users**, randomisation stratified by bosentan **and** severity, analysis adjusted for severity (Task 8), corrected robust SE or a permutation test (Task 4): **about 250-300 patients** if the true interaction is 2.0.{end(10)}""")

# ---------------- Task 11
task(11, "C", "robustness",
     "Robustness: change the generator (non-constant hazard, treatment-related dropout, stronger frailty) and check whether your conclusions hold.",
     """**In simple words:** everything above uses one generator. What if the real world is different? I change the generator in 6 ways and check my 3 main conclusions:

1. the test gives a few too many false alarms (about 8% instead of 5%);
2. a trial of 83 patients has low power for a realistic interaction (2.0);
3. about 300 patients are needed.

| Variant | What changes | Real-world reason |
|---|---|---|
| V0 calibrated | nothing (reference) | |
| V1 slow start | healing speed low in weeks 0-4, high in weeks 8-12 | wounds need time before they close |
| V2 fast start | high early, low late | easy ulcers heal first |
| V3 drug-related dropout | sildenafil patients leave 2.5 x more often | more side effects with sildenafil (crop 2f) |
| V4 informative dropout | patients with an open ulcer leave 4 x more often | patients had to withdraw if an ulcer got worse (crop 1b) |
| V5 frailty x 2 | ulcers of one patient more alike, same healing at W12 | stronger clustering |
| V6 frailty x 3 | even more alike | |

For each: false alarms (2,000 trials, 83 patients) and power for a true interaction of 2.0 at 83 and 300 patients (1,000 trials each). About 4 minutes.""")
code(r'''# Task 11: the same conclusions with 6 other generators?
p12 = 1 - (1 + FRAILTY * 12 * SPEED) ** (-1 / FRAILTY)      # placebo healing at W12 in the calibrated world
def same_w12(theta):          # stronger frailty but the same placebo healing at W12, so only the clustering changes
    return (H12_from_pct(p12, theta) / 12,) * 3

# variant name: what changes compared with the calibrated world
VARIANTS = {"V0 calibrated": dict(),
            "V1 slow start": dict(base_h=tuple(SPEED * np.array([0.4, 1.0, 1.6]))),
            "V2 fast start": dict(base_h=tuple(SPEED * np.array([1.6, 1.0, 0.4]))),
            "V3 drug-related dropout": dict(dropout="model", drop_mult_A=2.5),
            "V4 informative dropout": dict(dropout="model", drop_mult_unhealed=4.0),
            "V5 frailty x 2": dict(frailty=2 * FRAILTY, base_h=same_w12(2 * FRAILTY)),
            "V6 frailty x 3": dict(frailty=3 * FRAILTY, base_h=same_w12(3 * FRAILTY))}
t0 = time.time()
rows = []
for vname, change in VARIANTS.items():
    v_rng = np.random.default_rng(SEED + 110)
    w = {**WORLD, **change}
    # false alarms (no interaction), then power for a true interaction of 2.0 with 83 and 300 patients
    null = run_trials(2000, 83, v_rng, **w)
    alt83 = run_trials(1000, 83, v_rng, **{**w, "hr_AxB": gen(2.0)})
    alt300 = run_trials(1000, 300, v_rng, **{**w, "hr_AxB": gen(2.0)})
    tr = make_trial(3000, v_rng, **w)
    rows.append({"variant": vname, "false alarms %": rejection_rate(null["p"])["rate %"],
                 "power 83 %": rejection_rate(alt83["p"])["rate %"], "power 300 %": rejection_rate(alt300["p"])["rate %"],
                 "HR Cox sees (true 2.0)": np.median(alt300["hr"]), "% patients leaving early": 100 * (tr["last"] < 12).mean()})
    print(vname, f"({time.time() - t0:.0f} s)")
robust_tab = pd.DataFrame(rows)
print(robust_tab.round(1).to_string(index=False))

y = np.arange(len(robust_tab))
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3), sharey=True)
ax1.barh(y, robust_tab["false alarms %"], color=PURPLE); ax1.axvline(5, color="red", ls="--")
ax1.set_yticks(y); ax1.set_yticklabels(robust_tab.variant); ax1.invert_yaxis()
ax1.set(xlabel="false alarms % (fair = 5)", title="(a) Conclusion 1: too many false alarms?")
ax2.barh(y - .2, robust_tab["power 83 %"], .4, color="#b39ddb", label="83 patients")
ax2.barh(y + .2, robust_tab["power 300 %"], .4, color="#4527a0", label="300 patients")
ax2.axvline(80, color="green", ls="--")
ax2.set(xlabel="power % (true interaction 2.0)", title="(b) Conclusions 2 and 3: power")
ax2.legend(frameon=False, fontsize=6, loc="lower right")
plt.tight_layout(); plt.show()''')
md(f"""**What I found:**

| Variant | False alarms | Power 83 | Power 300 | HR Cox sees (true 2.0) | Patients leaving early |
|---|---|---|---|---|---|
| V0 calibrated | 6.8% | 37.5% | 85.5% | 2.0 | 9% |
| V1 slow start | 7.6% | 39.2% | 86.0% | 2.1 | 9% |
| V2 fast start | 5.6% | 32.5% | 80.8% | 1.9 | 9% |
| V3 drug-related dropout | 7.8% | 35.7% | 83.5% | 2.0 | 17% |
| V4 informative dropout | 7.7% | 34.1% | 81.6% | 2.0 | 26% |
| V5 frailty x 2 | 7.2% | 21.7% | **55.5%** | 1.7 | 9% |
| V6 frailty x 3 | 7.0% | 16.9% | **37.7%** | 1.6 | 10% |

**So:**
- **Conclusion 1 holds everywhere:** 5.6% to 7.8% false alarms. (V0 gives 6.8% here and 8.25% in Task 4 only because the random numbers differ.)
- **Conclusion 2 holds everywhere:** power at 83 patients is 17% to 39%.
- **Conclusion 3 holds for the hazard shape and the dropouts, but NOT for stronger clustering:**
  - hazard shape (V1, V2) and dropouts (V3, V4): power at 300 stays 81-86%;
  - stronger frailty (V5, V6): power at 300 falls to **56%** and **38%**. When ulcers of one patient are more alike, the Cox model sees a smaller effect and is less precise. Then **500+ patients** would be needed.

**So the direction of my conclusions does not change; the number of patients is the weakest number.** How alike the ulcers of one patient are should be measured in real data before planning a new trial.{end(11)}""")

# =================================================================================================== FINAL
md(f"""## {RED("Final answer: is H true, and how could we find out?")}

**The problem in 3 lines.** SEDUCE tested **sildenafil** vs placebo for healing finger ulcers in systemic sclerosis (83 patients, 192 ulcers). The main result was not significant (HR 1.33, p = 0.18). In the 28 patients already on **bosentan**, sildenafil looked better (HR 1.75, p = 0.08), but this disappeared after adjustment for severity (p = 0.41). My synthetic copy shows the same pattern (interaction 2.45, p = 0.08).

| Task | Finding |
|---|---|
| 1 A and B | A = sildenafil 20 mg three times a day, B = bosentan. All 12 numbers checked match the paper |
| 2 Paper vs me | counts, healing % and dropouts are **copied**; HRs differ **by chance**; the severity link of bosentan was **not copied**. Synthetic data carry no new evidence |
| 3 Limitations | high placebo healing, visits only every 4 weeks, calcium channel blockers, low dose, 83 of 120 patients, sample size planned one-sided (two-sided power only 70%) |
| 4 Is 8% real? | **yes:** 8.25% (7.1 to 9.5%) with 2,000 trials; it shrinks with more patients |
| 5 Power | 83 patients: 20 to 54% power; 80% needs about 171 (2.45), 278 (2.0), more than 600 (1.5) patients |
| 6 S4 | now checks "no healing after the last visit" directly, and catches a broken generator |
| 7 Four cells | the paper's own subgroup scenario gives only 20% power at 83 patients |
| 8 Confounding | a fake interaction appears (14%, 27% at 300) if sildenafil works better in severe patients; adjusting for severity removes it |
| 9 Winner's curse | true 1.5 -> "nearly significant" trials show about 2.2. Our 2.45 is probably inflated |
| 10 Designs | enrich to 50% bosentan: about 250 patients; the count endpoint needs about 465 |
| 11 Robustness | conclusions hold; the sample size grows a lot if ulcers of one patient are more alike |

**The answer**
1. **The SEDUCE data cannot tell whether H is true.** The interaction is very uncertain (CI 0.90 to 6.72), the test is too optimistic at this size, and the trial had only 20-54% power.
2. **The signal is probably weaker than it looks:** a "nearly significant" result in a small trial *must* show a big estimate (winner's curse), and part of it may be a **severity effect in disguise** (the paper's p = 0.41 after adjustment, and Task 8).
3. **H is still plausible** and worth testing, but only in a trial **designed for it**: about **250-300 patients, half on bosentan**, randomised within bosentan and severity groups, an interaction test **adjusted for severity** and planned before the data are seen.
4. **The virtual trials were used only for design and method questions**, never to "prove" H.

**How I would say it to a doctor**

> "In SEDUCE, about 66% of ulcers healed by week 12 on placebo and 78% on sildenafil. In patients on bosentan, sildenafil looked better, but that group had only 28 patients, they were sicker, and after taking severity into account the difference disappeared. With so few patients, a difference this large can easily appear by chance. To know whether bosentan really boosts sildenafil we would need a new trial of about 250-300 patients, half of them on bosentan."

**Limits of this work:** Part B and Part C depend on the generator's assumptions (frailty, proportional hazards, new ulcers not changed by the drugs, dropouts copied from real patients). Task 11 tests some of them, not all.""", box=False)

md(f"""## {RED("References")}

**The paper**
- {PAPER}

**Libraries:** pandas, numpy, matplotlib, SciPy, lifelines (Cox model) and statsmodels (z-test, CI of a rate, Poisson regression). The links are in the code cells where they are used.

**Methods**
- Efron B (1977). The efficiency of Cox's likelihood function for censored data. *JASA* 72:557-565 (tied times).
- Lin DY, Wei LJ (1989). The robust inference for the Cox proportional hazards model. *JASA* 84:1074-1078 (robust SE by patient).
- Schoenfeld DA (1983). Sample-size formula for the proportional-hazards regression model. *Biometrics* 39:499-503 (Task 3).
- Mancl LA, DeRouen TA (2001). A covariance estimator for GEE with improved small-sample properties. *Biometrics* 57:126-134 (Task 4).
- Brookes ST, et al. (2004). Subgroup analyses in randomized trials: power and sample size for the interaction test. *J Clin Epidemiol* 57:229-236 (Tasks 5, 10).
- Gelman A, Carlin J (2014). Beyond power calculations: assessing type S and type M errors. *Perspect Psychol Sci* 9:641-651 (Task 9).
- Hougaard P (2000). *Analysis of Multivariate Survival Data.* Springer (frailty, Tasks 7, 11).

**Note on AI use.** To make this notebook easy to read, I used AI to turn my rough comments into a clean, readable format. I ran every code cell and checked every result myself.""", box=False)

# ---------------------------------------------------------------- write
nb = {"cells": cells,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"}, "colab": {"provenance": [], "toc_visible": True}},
      "nbformat": 4, "nbformat_minor": 5}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"cell-{i:02d}"
json.dump(nb, open(DST, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"written {DST}: {len(cells)} cells ({sum(c['cell_type'] == 'code' for c in cells)} code)")
