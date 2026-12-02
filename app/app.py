"""Virtual Trial Lab: a live demo of the generative model from the notebook (Part 3).

Run locally:   streamlit run app/app.py
"""
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from scipy import stats

from du_generator import interaction_test, km_table, load_params, make_design, simulate

st.set_page_config(page_title="Virtual Trial Lab", page_icon="🧪", layout="wide")
HERE = os.path.dirname(os.path.abspath(__file__))


@st.cache_data
def get_params():
    return load_params()


@st.cache_data
def get_real_data():
    """Real trial data, if the CSV files are shipped next to the app (only needed for the circularity tab)."""
    for folder in (HERE, os.path.dirname(HERE)):
        p, u = os.path.join(folder, "patients.csv"), os.path.join(folder, "ulcers.csv")
        if os.path.exists(p) and os.path.exists(u):
            def load(f):
                df = pd.read_csv(f, skipinitialspace=True)
                df.columns = df.columns.str.strip()
                for c in df.select_dtypes("object"):
                    df[c] = df[c].str.strip()
                return df
            pat, ulc = load(p), load(u)
            d = ulc.merge(pat, on="patient_id")
            d["trt"] = (d.treatment == "A").astype(int)
            d["B"] = d.background_therapy_B
            d["trtB"] = d.trt * d.B
            return d
    return None


@st.cache_data(show_spinner="Adding virtual patients and re-testing ...")
def circularity_pvalues(seed):
    real = get_real_data()
    g = get_params()
    rng = np.random.default_rng(seed + 900)
    cols = ["time_weeks", "event_healed", "trt", "B", "trtB", "stratum_du_ge3", "patient_id"]
    ps = []
    for kk in [0, 50, 100, 200, 400, 800]:
        data = real[cols] if kk == 0 else pd.concat(
            [real[cols], simulate(g["fitted"], make_design(g["profiles"], kk, rng), rng)[cols]])
        ps.append(interaction_test(data)[2])
    return ps


G = get_params()
PN = G["param_names"]
i_trt, i_int, i_th = PN.index("beta_trt"), PN.index("beta_trtB"), PN.index("log theta")
fitted = G["fitted"]

# ------------------------------------------------------------------ sidebar
st.sidebar.header("Design the virtual world")
world = st.sidebar.radio("Which world do the virtual patients come from?",
                         ["As fitted to the real trial", "No combination effect (null world)", "Custom what-if"],
                         help="The fitted world uses the 8 parameters estimated from the 83 real patients.")
par = G["null_world"].copy() if world.startswith("No") else fitted.copy()
if world == "Custom what-if":
    hr_int = st.sidebar.slider("Combination effect: extra HR when sildenafil is given with bosentan", 1.0, 5.0,
                               float(round(np.exp(fitted[i_int]), 2)), 0.05,
                               help="1 = no combination effect. Fitted value from the real trial is shown as default.")
    hr_a = st.sidebar.slider("Effect of sildenafil without bosentan (HR)", 0.5, 2.0, float(round(np.exp(fitted[i_trt]), 2)), 0.05)
    theta = st.sidebar.slider("How different patients are (frailty variance)", 0.05, 2.0,
                              float(round(np.exp(fitted[i_th]), 2)), 0.05,
                              help="Large = ulcers of one patient heal together strongly.")
    par[i_int], par[i_trt], par[i_th] = np.log(hr_int), np.log(hr_a), np.log(theta)

st.sidebar.header("Design the virtual trial")
n = st.sidebar.slider("Patients per trial", 40, 800, 83, 1)
b_share = st.sidebar.slider("% of patients on bosentan", 10, 80, 34, 1) / 100
dropout = st.sidebar.slider("% of patients leaving early", 0, 30, 10, 1) / 100
seed = st.sidebar.number_input("Random seed", 0, 10**6, 2026)

# ------------------------------------------------------------------ header
st.title("🧪 Virtual Trial Lab")
st.markdown(
    "**Sildenafil vs placebo for digital ulcers (the SEDUCE trial): does sildenafil work better in patients "
    "who already take bosentan?** In the data files sildenafil is *treatment A* and bosentan is *background therapy B* "
    "(not randomised: patients already took it)."
    "  \n"
    "This app runs the *generative model* from the notebook live. It invents realistic virtual patients "
    "(each with several ulcers that tend to heal together, checked only at weeks 4, 8 and 12) and runs "
    "virtual randomised trials with them.")
st.info("**Honest use:** virtual trials answer *design* questions (\"how often would a trial like this detect the "
        "effect?\"). They **cannot** show that the combination effect is real, because the virtual patients are built from the same "
        "83 real patients (see tab 3).", icon="⚖️")

t1, t2, t3, t4 = st.tabs(["1 · One virtual trial", "2 · Many trials → power", "3 · The circularity trap", "4 · About the model"])


def bell(ax, z):
    x = np.linspace(-4.2, 4.2, 400)
    y = stats.norm.pdf(x)
    ax.plot(x, y, "k")
    ax.fill_between(x, y, where=abs(x) >= 1.96, color="#d62728", alpha=.4)
    ax.fill_between(x, y, where=abs(x) < 1.96, color="#2ca02c", alpha=.15)
    zz = float(np.clip(z, -4.1, 4.1))
    ax.axvline(zz, color="C0", lw=2)
    ax.text(zz, .42, f" z = {z:.2f}", color="C0")
    ax.set_yticks([])
    ax.set_xlabel("z (red = reject H0: no combination effect)")


# ------------------------------------------------------------------ tab 1
with t1:
    st.subheader("Generate one virtual trial")
    if st.button("🎲 Generate a trial", type="primary") or "trial" not in st.session_state:
        rng = np.random.default_rng(int(seed))
        des = make_design(G["profiles"], n, rng, b_share=b_share, dropout_share=dropout)
        st.session_state.trial = simulate(par, des, rng)
    df = st.session_state.trial
    c = st.columns(4)
    c[0].metric("Virtual patients", df.patient_id.nunique())
    c[1].metric("Ulcers", len(df))
    c[2].metric("On bosentan", f"{df.groupby('patient_id').B.first().mean():.0%}")
    c[3].metric("Ulcers healed by wk 12", f"{df.event_healed.mean():.0%}")

    left, right = st.columns([3, 2])
    with left:
        km = km_table(df)
        fig, axs = plt.subplots(1, 2, figsize=(9, 3.4), sharey=True)
        for ax, b in zip(axs, ["no bosentan", "with bosentan"]):
            for _, r in km[km.B == b].iterrows():
                ax.step([0, 4, 8, 12], [r.loc[t] for t in (0, 4, 8, 12)], where="post", lw=2.5,
                        color="#1f77b4" if r.arm == "sildenafil" else "#ff7f0e", label=r.arm)
            ax.set_title(b)
            ax.set_xticks([0, 4, 8, 12])
            ax.set_xlabel("week")
            ax.legend()
        axs[0].set_ylabel("ulcers still open")
        fig.tight_layout()
        st.pyplot(fig)
    with right:
        coef, se, p = interaction_test(df)
        st.markdown(f"**Test of the combination effect** (Cox, robust SE):  \n"
                    f"HR ratio = **{np.exp(coef):.2f}** (95% CI {np.exp(coef - 1.96 * se):.2f} to {np.exp(coef + 1.96 * se):.2f}), "
                    f"**p = {p:.3f}** → {'reject H0' if p < 0.05 else 'cannot reject H0'}")
        fig, ax = plt.subplots(figsize=(5, 2.6))
        bell(ax, coef / se)
        st.pyplot(fig)
    with st.expander("Look at the virtual patients (first 20 ulcers)"):
        show = df[["patient_id", "trt", "B", "n_du", "frailty", "last_assessed_week", "event_healed", "time_weeks"]].head(20)
        st.dataframe(show.rename(columns={"trt": "sildenafil (A)?", "B": "bosentan (B)?", "frailty": "hidden healing propensity"}), hide_index=True)
    st.caption("Press the button again for a new trial: watch how much the result jumps around between "
               "trials with *identical* truth. That variation is why one small trial can mislead.")

# ------------------------------------------------------------------ tab 2
with t2:
    st.subheader("Run many virtual trials: how often is the combination effect detected?")
    n_sim = st.slider("Number of virtual trials", 20, 400, 100, 10)
    st.caption(f"Roughly {n_sim * 0.4 * max(1, n / 83) ** 0.5:.0f} s. Each trial is analysed with the same Cox interaction test as the notebook.")
    if st.button("▶️ Run the trials", type="primary"):
        rng = np.random.default_rng(int(seed) + 1)
        bar = st.progress(0.0)
        out = []
        for k in range(n_sim):
            des = make_design(G["profiles"], n, rng, b_share=b_share, dropout_share=dropout)
            out.append(interaction_test(simulate(par, des, rng)))
            bar.progress((k + 1) / n_sim)
        st.session_state.sims = (pd.DataFrame(out, columns=["coef", "se", "p"]), world, n)
    if "sims" in st.session_state:
        res, w_used, n_used = st.session_state.sims
        rate = (res.p < 0.05).mean()
        mcse = np.sqrt(rate * (1 - rate) / len(res))
        label = "False-alarm rate (type I error)" if w_used.startswith("No") else "Power (chance to detect it)"
        c = st.columns(3)
        c[0].metric(label, f"{rate:.0%}", help=f"± {1.96 * mcse:.0%} simulation uncertainty")
        c[1].metric("Virtual trials", len(res))
        c[2].metric("Patients per trial", n_used)
        if w_used.startswith("No"):
            st.markdown("In a world **without** any combination effect, a well-behaved test should say \"significant\" about **5%** of the time. "
                        "The notebook found about 8% at n = 83: robust standard errors are a little too optimistic with few patients.")
        else:
            st.markdown(f"If this world were true, a trial of **{n_used} patients** would detect the combination effect in **{rate:.0%}** of cases. "
                        "Researchers usually want **≥ 80%** before running a trial. Try increasing the number of patients.")
        fig, axs = plt.subplots(1, 2, figsize=(10, 3.2))
        axs[0].hist(np.exp(res.coef), bins=np.geomspace(0.1, 50, 40), color="C0", alpha=.7)
        axs[0].set_xscale("log")
        axs[0].axvline(1, color="k", ls="--")
        axs[0].set_title("Estimated HR ratio in each virtual trial")
        axs[1].hist(res.p, bins=20, range=(0, 1), color="C1", alpha=.7)
        axs[1].axvline(0.05, color="#d62728")
        axs[1].set_title("p-values (left of red line = 'significant')")
        fig.tight_layout()
        st.pyplot(fig)

# ------------------------------------------------------------------ tab 3
with t3:
    st.subheader("Why adding virtual patients to the real data is NOT evidence")
    st.markdown("Fit the generator on the 83 real patients, create extra virtual patients **from that fit**, add them to the real data "
                "and re-test. The p-value collapses, but nothing new was learned: it is like asking the same witness 400 times "
                "and calling it 400 witnesses.")
    real = get_real_data()
    if real is None:
        rr = G["real_results"]
        st.warning("The real trial data are not shipped with this app. Here are the notebook's numbers instead: "
                   f"real data p = {rr['interaction_p']:.3f}; real + 400 virtual patients p ≈ 0.002.")
    else:
        k = st.select_slider("Virtual patients added", [0, 50, 100, 200, 400, 800], 400)
        if st.button("🔁 Run the circularity demo", type="primary"):
            st.session_state.circ = True
        if st.session_state.get("circ"):
            ps = circularity_pvalues(int(seed))
            fig, ax = plt.subplots(figsize=(7, 3))
            ax.plot([0, 50, 100, 200, 400, 800], ps, "o-")
            ax.axhline(0.05, color="#d62728", ls="--")
            ax.set_yscale("log")
            ax.set_xlabel("virtual patients added to the 83 real ones")
            ax.set_ylabel("p-value for H")
            ax.axvline(k, color="grey")
            st.pyplot(fig)
            st.error(f"With {k} virtual patients: p = {ps[[0, 50, 100, 200, 400, 800].index(k)]:.4f}. "
                     "This is **false certainty**: the true amount of evidence is still that of 83 patients.")

# ------------------------------------------------------------------ tab 4
with t4:
    rr = G["real_results"]
    st.markdown(f"""
**The generator** (fitted in the notebook by exact maximum likelihood):
* every patient gets a hidden *healing propensity* *w* ~ Gamma(mean 1, variance θ), shared by all their ulcers (clustering);
* ulcer healing hazard = baseline over (0,4], (4,8], (8,12] × *w* × exp(β_A·A + β_B·B + γ·A×B + β_S·stratum), with A = 1 for sildenafil and B = 1 for bosentan;
* healing is only observed at visits (interval-censored), and patients may leave early (censoring);
* covariate profiles (bosentan, number of ulcers, DU stratum) are **re-sampled from real patients**, so every virtual patient is plausible.

**Pre-registered checks (notebook, Part 3):** healing % per arm × bosentan × week: PASS · within-patient clustering: FAIL (slightly too strong) ·
false-alarm rate 5%: FAIL ({rr['type1_error']:.1%}) · plausibility: PASS.

**Key result:** in the real trial, HR ratio = {rr['interaction_HR_ratio']:.2f}, p = {rr['interaction_p']:.3f}. The power to detect an effect of that size
with 83 patients was only about {rr['power_n83']:.0%}, so the trial could neither confirm nor rule out the combination effect.

**Limits:** parameters are treated as known (no posterior uncertainty); bosentan was not randomised (confounding is copied, not removed);
the data are synthetic. Only new real data (a larger trial, or randomising sildenafil within bosentan users) can test the hypothesis.
""")
