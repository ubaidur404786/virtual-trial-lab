"""Virtual-patient generator for the digital-ulcer (DU) trial.

Same model as in the notebook (Part 3): a shared gamma-frailty, interval-censored proportional-hazards
model with a piecewise-constant baseline hazard over (0,4], (4,8], (8,12] weeks.
"""
import json
import os
import warnings

import numpy as np
import pandas as pd
from lifelines import CoxPHFitter

warnings.filterwarnings("ignore")
GRID = np.array([0, 4, 8, 12])
XVARS = ["trt", "B", "trtB", "stratum_du_ge3"]


def load_params(path=None):
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "generator_params.json")
    with open(path) as f:
        g = json.load(f)
    g["profiles"] = pd.DataFrame(g["profiles"])
    for k in ("fitted", "null_world", "no_frailty"):
        g[k] = np.array(g[k], dtype=float)
    return g


def make_design(profiles, n, rng, b_share=None, dropout_share=None):
    """Virtual patients: covariate profiles re-sampled from REAL patients, then randomised 1:1 within DU stratum.

    b_share       optionally re-weights the sampling so that this share of patients takes therapy B.
    dropout_share optionally sets the share of patients who leave early (at week 4 or 8).
    """
    prof = profiles.copy()
    w = np.ones(len(prof))
    if b_share is not None:
        nb = prof.B.sum()
        w = np.where(prof.B == 1, b_share / nb, (1 - b_share) / (len(prof) - nb))
    des = prof.sample(n=n, replace=True, weights=w, random_state=int(rng.integers(1e9))).reset_index(drop=True)
    if dropout_share is not None:
        leave = rng.random(n) < dropout_share
        des["last_assessed_week"] = np.where(leave, rng.choice([4, 8], size=n), 12)
    des["trt"] = 0
    for _, idx in des.groupby("stratum_du_ge3").groups.items():
        idx = rng.permutation(np.array(idx))
        lab = np.resize([0, 1], len(idx))
        rng.shuffle(lab)
        des.loc[idx, "trt"] = lab
    des["patient_id"] = [f"V{i:04d}" for i in range(n)]
    return des


def simulate(par, des, rng, frailty=True):
    """Generate the ulcers of every virtual patient and their (visit-grouped, censored) healing times."""
    H = np.concatenate([[0.0], np.cumsum(np.exp(par[:3]))])
    beta = dict(zip(XVARS, par[3:3 + len(XVARS)]))
    th = np.exp(par[-1])
    rep = des.loc[des.index.repeat(des.n_du)].reset_index(drop=True)
    w_pat = rng.gamma(1 / th, th, size=len(des)) if frailty else np.ones(len(des))
    w = np.repeat(w_pat, des.n_du.values)
    eta = (beta["trt"] * rep.trt + beta["B"] * rep.B + beta["trtB"] * rep.trt * rep.B
           + beta["stratum_du_ge3"] * rep.stratum_du_ge3).values
    E = rng.exponential(size=len(rep))
    healed_by = (w * np.exp(eta))[:, None] * H[None, 1:] >= E[:, None]
    first = np.where(healed_by.any(1), GRID[1:][healed_by.argmax(1)], 99)
    rep["event_healed"] = (first <= rep.last_assessed_week).astype(int)
    rep["time_weeks"] = np.where(rep.event_healed == 1, first, rep.last_assessed_week)
    rep["trtB"] = rep.trt * rep.B
    rep["frailty"] = w
    return rep


def interaction_test(df):
    """Cox model with treatment x B, cluster-robust SE by patient (same test as the notebook, Part 2)."""
    m = CoxPHFitter().fit(df[["time_weeks", "event_healed", "trt", "B", "trtB", "stratum_du_ge3", "patient_id"]],
                          "time_weeks", "event_healed", cluster_col="patient_id", robust=True)
    s = m.summary.loc["trtB"]
    return float(s["coef"]), float(s["se(coef)"]), float(s["p"])


def km_table(df):
    """Share of ulcers still open at weeks 0/4/8/12 (Kaplan-Meier on the visit grid) by arm and B."""
    rows = []
    for (trt, b), g in df.groupby(["trt", "B"]):
        s, out = 1.0, [1.0]
        for t in (4, 8, 12):
            at_risk = (g.time_weeks >= t).sum()
            ev = ((g.time_weeks == t) & (g.event_healed == 1)).sum()
            s *= 1 - ev / at_risk if at_risk else 1
            out.append(s)
        rows.append({"arm": "sildenafil" if trt else "placebo", "B": "with bosentan" if b else "no bosentan", **dict(zip([0, 4, 8, 12], out))})
    return pd.DataFrame(rows)
