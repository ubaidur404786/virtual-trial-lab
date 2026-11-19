"""Generates the concept diagrams as .excalidraw files.

Open one at https://excalidraw.com: menu -> Open (or drag the file onto the canvas).
Run:  python diagrams/make_diagrams.py
"""
import json, math, os, random

random.seed(7)
OUT = os.path.dirname(os.path.abspath(__file__))

YELLOW, BLUE, GREEN, RED, ORANGE, GREY, PURPLE = "#fff3bf", "#d0ebff", "#d3f9d8", "#ffc9c9", "#ffe8cc", "#e9ecef", "#e5dbff"
INK, RED_INK, GREEN_INK, BLUE_INK = "#1e1e1e", "#e03131", "#2f9e44", "#1971c2"


class Drawing:
    def __init__(self):
        self.els = []

    def _base(self, typ, x, y, w, h, **kw):
        el = {
            "id": f"{typ[:3]}{len(self.els)}_{random.randint(10**6, 10**7)}", "type": typ,
            "x": x, "y": y, "width": w, "height": h, "angle": 0,
            "strokeColor": kw.get("stroke", INK), "backgroundColor": kw.get("bg", "transparent"),
            "fillStyle": kw.get("fill", "solid"), "strokeWidth": kw.get("sw", 2), "strokeStyle": kw.get("style", "solid"),
            "roughness": kw.get("rough", 1), "opacity": 100, "groupIds": [], "frameId": None,
            "roundness": kw.get("roundness"), "seed": random.randint(1, 2**31 - 1), "version": 1,
            "versionNonce": random.randint(1, 2**31 - 1), "isDeleted": False, "boundElements": [],
            "updated": 1731900000000, "link": None, "locked": False,
        }
        self.els.append(el)
        return el

    @staticmethod
    def _size(text, fs, font=1):
        lines = text.split("\n")
        k = 0.7 if (font != 1 and text.isupper()) else 0.55   # capitals are wider in the normal font
        return max(len(l) for l in lines) * fs * k + 4, len(lines) * fs * 1.25

    def text(self, x, y, text, fs=20, color=INK, align="left", container=None, font=1):
        w, h = self._size(text, fs, font)
        el = self._base("text", x, y, w, h, stroke=color)
        el.update({"text": text, "originalText": text, "fontSize": fs, "fontFamily": font, "textAlign": align,
                   "verticalAlign": "middle" if container else "top", "containerId": container,
                   "lineHeight": 1.25, "autoResize": True, "baseline": int(fs)})
        return el

    def box(self, x, y, w, h, text="", bg=YELLOW, fs=20, color=INK, shape="rectangle", style="solid", font=1, rough=1,
            align="center", sw=2):
        r = self._base(shape, x, y, w, h, bg=bg, roundness={"type": 3} if shape == "rectangle" else {"type": 2}, style=style,
                       rough=rough, sw=sw)
        if text:
            tw, th = self._size(text, fs)
            tx = x + (w - tw) / 2 if align == "center" else x + 14
            t = self.text(tx, y + (h - th) / 2, text, fs, color, align=align, container=r["id"], font=font)
            r["boundElements"].append({"type": "text", "id": t["id"]})
        return r

    def arrow(self, x1, y1, x2, y2, color=INK, label=None, fs=16, style="solid", rough=1, sw=2, start=None):
        a = self._base("arrow", x1, y1, abs(x2 - x1), abs(y2 - y1), stroke=color, roundness={"type": 2}, style=style,
                       rough=rough, sw=sw)
        a.update({"points": [[0, 0], [x2 - x1, y2 - y1]], "lastCommittedPoint": None, "startBinding": None,
                  "endBinding": None, "startArrowhead": start, "endArrowhead": "arrow", "elbowed": False})
        if label:
            self.text((x1 + x2) / 2 + 8, (y1 + y2) / 2 - fs, label, fs, color)
        return a

    def line(self, pts, color=INK, bg="transparent", sw=2, style="solid"):
        x0, y0 = pts[0]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        l = self._base("line", x0, y0, max(xs) - min(xs), max(ys) - min(ys), stroke=color, bg=bg, sw=sw, style=style,
                       fill="hachure" if bg != "transparent" else "solid")
        l.update({"points": [[px - x0, py - y0] for px, py in pts], "lastCommittedPoint": None, "startBinding": None,
                  "endBinding": None, "startArrowhead": None, "endArrowhead": None, "polygon": pts[0] == pts[-1]})
        return l

    def save(self, name):
        doc = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com", "elements": self.els,
               "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None}, "files": {}}
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=1)
        print("wrote", name, len(self.els), "elements")


# ---------------------------------------------------------------- 01: the 8 steps
d = Drawing()
d.text(40, 10, "Hypothesis testing = a recipe with 8 steps", 32)
steps = ["1. Write H0 and H1", "2. Choose alpha\n(usually 0.05)", "3. Check assumptions\n(normal? independent?\nsigma known?)",
         "4. Pick the test\n(z, t, chi-square,\nCox ...)", "5. Compute the\ntest statistic\n(z or t)", "6. Get the p-value\n(or critical value)",
         "7. Reject / do not\nreject H0", "8. Explain in\nplain words"]
W, H = 230, 120
slots = [(40, 80), (330, 80), (620, 80), (910, 80), (910, 290), (620, 290), (330, 290), (40, 290)]
for i, (s, (x, y)) in enumerate(zip(steps, slots)):
    d.box(x, y, W, H, s, BLUE if i < 4 else ORANGE, fs=18)
for i in range(7):
    (x1, y1), (x2, y2) = slots[i], slots[i + 1]
    if y1 == y2 and x2 > x1: d.arrow(x1 + W + 5, y1 + H / 2, x2 - 5, y2 + H / 2)
    elif y1 == y2:           d.arrow(x1 - 5, y1 + H / 2, x2 + W + 5, y2 + H / 2)
    else:                    d.arrow(x1 + W / 2, y1 + H + 5, x2 + W / 2, y2 - 5)
d.box(40, 470, 1100, 250,
      "Example from the notes (training programme)\n"
      "1) H0: mu = 50    H1: mu > 50 (one-sided)       2) alpha = 0.05\n"
      "3) data normal, population sigma = 5 is KNOWN  ->  4) z-test\n"
      "5) z = (53 - 50) / (5 / sqrt(30)) = 3.29         6) p = 0.0005  (critical value 1.645)\n"
      "7) 3.29 > 1.645 and p < 0.05  ->  REJECT H0      8) the programme increased productivity",
      GREY, fs=18)
d.box(40, 750, 1100, 120,
      "In our trial: H0 = 'Treatment A does not change the healing rate' (HR = 1)\n"
      "H1 = 'it changes it' (HR not 1), two-sided, alpha = 0.05  ->  Cox model  ->  z = 1.37, p = 0.17  ->  do NOT reject",
      GREEN, fs=18)
d.save("01_hypothesis_testing_8_steps.excalidraw")

# ---------------------------------------------------------------- 02: court case + error types
d = Drawing()
d.text(40, 10, "A hypothesis test is like a court case", 32)
d.box(40, 70, 480, 110, "H0 = 'not guilty'\n= nothing new is happening\n= the drug does nothing", BLUE, 20)
d.box(580, 70, 480, 110, "H1 = 'guilty'\n= the claim we want evidence for\n= the drug helps", ORANGE, 20)
d.text(40, 200, "We assume H0 until the evidence is 'beyond reasonable doubt' (p < alpha).\n"
                "'Not guilty' is NOT the same as 'innocent':  failing to reject H0 does not prove H0.", 20, RED_INK)
d.box(330, 290, 360, 60, "TRUTH: H0 true", GREY, 20); d.box(700, 290, 360, 60, "TRUTH: H0 false", GREY, 20)
d.box(40, 360, 280, 120, "DECISION:\nreject H0", GREY, 20); d.box(40, 490, 280, 120, "DECISION:\ndo not reject H0", GREY, 20)
d.box(330, 360, 360, 120, "TYPE I ERROR (false alarm)\nprobability = alpha (5%)\n'say the drug works, but it doesn't'", RED, 18)
d.box(700, 360, 360, 120, "Correct!\nprobability = POWER = 1 - beta", GREEN, 18)
d.box(330, 490, 360, 120, "Correct!\nprobability = 1 - alpha", GREEN, 18)
d.box(700, 490, 360, 120, "TYPE II ERROR (missed effect)\nprobability = beta\n'the drug works, but we miss it'", RED, 18)
d.box(40, 650, 1020, 150,
      "In our trial (Part 3 simulation):\n"
      "- the robust interaction test gave false alarms in about 8% of 'no-effect' virtual trials (should be 5%)\n"
      "- even if the A x B effect is real and as big as observed, power is only about 29%\n"
      "  -> a Type II error (missing it) happens about 7 times out of 10",
      YELLOW, 18)
d.save("02_court_case_and_error_types.excalidraw")

# ---------------------------------------------------------------- 03: which test? z vs t vs Cox
d = Drawing()
d.text(40, 10, "Which test? Why NOT a z-test here", 32)
d.box(430, 70, 340, 70, "What is the outcome?", BLUE, 22)
d.box(40, 210, 300, 90, "a MEAN\n(e.g. pain score)", YELLOW, 20)
d.box(450, 210, 300, 90, "a PROPORTION\n(e.g. % fully healed)", YELLOW, 20)
d.box(860, 210, 340, 90, "a TIME until an event\n(weeks until healing)", YELLOW, 20)
d.arrow(520, 140, 200, 205); d.arrow(600, 140, 600, 205); d.arrow(680, 140, 1020, 205)
d.box(20, 380, 170, 120, "population\nsigma KNOWN?\n-> z-test", RED, 18)
d.box(210, 380, 170, 120, "sigma\nunknown\n-> t-test\n(Welch)", GREEN, 18)
d.arrow(150, 300, 105, 375); d.arrow(230, 300, 295, 375)
d.text(20, 510, "never in a real trial:\nnobody knows sigma\nfor all patients", 16, RED_INK)
d.text(210, 510, "used for PAIN\n(after checking normality,\nequal variances)", 16, GREEN_INK)
d.box(430, 380, 340, 120, "two-proportion z-test\nOK here! For a proportion\nsigma = sqrt(p(1-p))", GREEN, 18)
d.arrow(600, 300, 600, 375)
d.text(430, 510, "used for 'all ulcers healed at W12'", 16, GREEN_INK)
d.box(860, 380, 340, 120, "problems:\n1) not independent (clusters)\n2) censored ('> 12 wk')\n3) only wk 4/8/12 (ties)", ORANGE, 17)
d.arrow(1030, 300, 1030, 375)
d.box(840, 600, 380, 130, "Cox model + cluster-robust SE\n(+ interval-censored models)\nWald z = estimate / SE", GREEN, 19)
d.arrow(1030, 500, 1030, 595, label="yes, all 3 (our case)")
d.box(430, 620, 300, 90, "t-test on ulcer times\n= WRONG here", RED, 19)
d.arrow(860, 470, 735, 640, color=RED_INK, label="if we ignore them")
d.box(40, 770, 1180, 90,
      "Good news: the Cox model ALSO gives a z-score  (z = log(HR) / SE), so we can still use the bell-curve picture:\n"
      "primary result  z = 0.344 / 0.252 = 1.37  ->  inside -1.96 ... +1.96  ->  do not reject H0", GREY, 18)
d.save("03_which_test_z_t_or_cox.excalidraw")

# ---------------------------------------------------------------- 04: bell curve, rejection regions, p-value
d = Drawing()
d.text(40, 10, "Where does my z land? (two-sided, alpha = 0.05)", 32)
X0, Y0, SX, SY = 640, 520, 130, 900
pdf = lambda z: math.exp(-z * z / 2) / math.sqrt(2 * math.pi)
P = lambda z: (X0 + z * SX, Y0 - pdf(z) * SY)
zc = 1.96
# shaded tails (closed polygons) and middle
for lo, hi, col in [(-4, -zc, RED), (zc, 4, RED), (-zc, zc, GREEN)]:
    zs = [lo + (hi - lo) * i / 30 for i in range(31)]
    d.line([P(z) for z in zs] + [(X0 + hi * SX, Y0), (X0 + lo * SX, Y0), P(lo)], color="transparent" if col == GREEN else RED_INK,
           bg=col, sw=1)
d.line([P(-4 + 8 * i / 80) for i in range(81)], sw=3)
d.line([(X0 - 4 * SX - 20, Y0), (X0 + 4 * SX + 20, Y0)], sw=2)
for z in (-zc, zc):
    d.line([(X0 + z * SX, Y0 + 10), (X0 + z * SX, Y0 - 160)], color=RED_INK, style="dashed")
    d.text(X0 + z * SX - 30, Y0 + 15, f"{z:+.2f}", 20, RED_INK)
d.text(X0 - 10, Y0 + 15, "0", 20)
d.text(X0 - 150, Y0 - 180, "FAIL TO REJECT H0\n('not enough evidence')\n95% of the area", 20, GREEN_INK, "center")
d.text(X0 - 4 * SX - 20, Y0 - 120, "REJECT H0\n2.5% area", 20, RED_INK)
d.text(X0 + 2.6 * SX, Y0 - 120, "REJECT H0\n2.5% area", 20, RED_INK)
markers = [(-1.58, "crisps example\n(notes) z = -1.58", BLUE_INK, 0), (1.37, "our PRIMARY result\nz = 1.37 (p = 0.17)", GREEN_INK, 1),
           (1.99, "if we IGNORE clustering\nz = 1.99 (p = 0.047)", RED_INK, 2), (3.29, "training example\n(notes) z = 3.29", BLUE_INK, 3)]
for z, lab, col, k in markers:
    x = X0 + z * SX
    ytxt = Y0 + 70 + 55 * (k % 2)
    d.arrow(x, ytxt - 5, x, Y0 + 3, color=col)
    d.text(x - 95, ytxt, lab, 16, col, "center")
d.box(40, 760, 1200, 150,
      "p-value = the area BEYOND your z (both tails for a two-sided test).\n"
      "It answers: 'if H0 were true, how often would I see a result at least this extreme?'\n"
      "Coin example from the notes: 53 heads in 100 tosses is very common for a fair coin (large p), so do not reject 'fair coin'.\n"
      "Rule: p < alpha  <=>  z in a red tail  ->  reject H0.   Small p = strong evidence;  large p = weak evidence (NOT proof of H0).",
      YELLOW, 18)
d.save("04_bell_curve_rejection_region_p_value.excalidraw")

# ---------------------------------------------------------------- 05: design + interval censoring
d = Drawing()
d.text(40, 10, "The trial design, and what we really observe", 32)
d.box(40, 90, 220, 120, "83 patients\nwith >= 1 finger\nulcer (DU)", BLUE, 20)
d.box(320, 90, 260, 120, "RANDOMISE\n(stratified by centre\nand DU count <3 / >=3)", YELLOW, 18)
d.arrow(265, 150, 315, 150)
d.box(660, 40, 360, 80, "Treatment A  (42 pts, 89 DUs)", BLUE, 20)
d.box(660, 180, 360, 80, "Placebo  (41 pts, 103 DUs)", ORANGE, 20)
d.arrow(585, 130, 655, 85); d.arrow(585, 170, 655, 215)
d.text(1040, 120, "double-blind\nvisits: wk 0, 4, 8, 12", 20)
TX, TY, S = 140, 380, 70
d.line([(TX, TY + 300), (TX + 12 * S + 40, TY + 300)])
for w in (0, 4, 8, 12):
    d.line([(TX + w * S, TY - 20), (TX + w * S, TY + 305)], color="#adb5bd", style="dashed")
    d.text(TX + w * S - 20, TY + 310, f"wk {w}", 18)
d.line([(TX, TY + 30), (TX + 8 * S, TY + 30)], color=BLUE_INK, sw=6)
d.box(TX + 4 * S, TY + 10, 4 * S, 40, "", "#ffec99")
d.text(TX + 8 * S + 20, TY + 15, "Ulcer 1: seen HEALED at wk 8 -> it healed somewhere in (4, 8]\n= INTERVAL-CENSORED, recorded as '8'", 18)
d.line([(TX, TY + 130), (TX + 12 * S, TY + 130)], color=BLUE_INK, sw=6)
d.text(TX + 12 * S + 20, TY + 110, "Ulcer 2: still open at wk 12\n= RIGHT-CENSORED ('> 12')", 18)
d.line([(TX, TY + 230), (TX + 4 * S, TY + 230)], color=BLUE_INK, sw=6)
d.text(TX + 4 * S + 20, TY + 210, "Ulcer 3: patient left after wk 4 -> CENSORED ('> 4')\n(unknown, NOT 'not healed')", 18, RED_INK)
d.box(40, 760, 1200, 110,
      "Consequences: times can only be 4, 8 or 12 (many TIES); 29% of ulcers have only a 'more than' time (CENSORED).\n"
      "A t-test on times cannot handle this. Survival analysis (Kaplan-Meier, Cox) can.",
      GREY, 18)
d.save("05_trial_design_and_censoring.excalidraw")

# ---------------------------------------------------------------- 06: clustering / independence
d = Drawing()
d.text(40, 10, "Why 192 ulcers are NOT 192 independent observations", 32)
pts = [("Patient P001 (A)", 3), ("Patient P041 (Placebo)", 8), ("Patient P004 (Placebo)", 1)]
x = 40
for name, n in pts:
    w = max(260, 60 * min(n, 8) + 40)
    d.box(x, 80, w, 200, "", PURPLE)
    d.text(x + 15, 90, name, 18)
    for k in range(n):
        d.box(x + 20 + (k % 4) * 60, 140 + (k // 4) * 65, 45, 45, "DU", RED, 14, shape="ellipse")
    x += w + 40
d.text(40, 300, "Ulcers of the same patient share the same blood flow, drug, habits ... so they heal (or not) TOGETHER.\n"
                "Like asking 3 people from the same family: that is not 3 independent opinions.", 20)
d.box(40, 400, 560, 200,
      "NAIVE (wrong): treat 192 ulcers\nas independent\nSE = 0.17   z = 1.99   p = 0.047\n-> looks 'significant'", RED, 20)
d.box(660, 400, 560, 200,
      "CORRECT: cluster-robust SE by patient\n(Cox 'sandwich' variance)\nSE = 0.25   z = 1.37   p = 0.17\n-> not significant", GREEN, 20)
d.arrow(605, 500, 655, 500)
d.box(40, 640, 1180, 110,
      "Independence is assumption no. 1 in the t-test checklist (notes).  Breaking it makes us OVER-CONFIDENT:\n"
      "same estimate (HR = 1.41), but the uncertainty was hidden.   Fixes: robust SE, frailty (shared patient effect), GEE.",
      YELLOW, 18)
d.save("06_clustering_independence.excalidraw")

# ---------------------------------------------------------------- 07: interaction H
d = Drawing()
d.text(40, 10, "Hypothesis H: does A work BETTER together with therapy B?  (= an INTERACTION)", 30)
d.box(40, 80, 520, 180, "Patients WITHOUT B  (55 pts, 112 DUs)\nA vs placebo:  HR = 0.99\n(0.57 to 1.70)\n-> no difference", BLUE, 20)
d.box(660, 80, 520, 180, "Patients WITH B  (28 pts, 80 DUs)\nA vs placebo:  HR = 2.23\n(0.96 to 5.20)\n-> A looks better", ORANGE, 20)
d.box(300, 320, 640, 150,
      "INTERACTION = ratio of the two effects\n2.23 / 0.99  =  about 2.5\nH0: ratio = 1 (same effect in both groups)   H1: ratio not 1",
      YELLOW, 20)
d.arrow(300, 265, 450, 315); d.arrow(920, 265, 790, 315)
d.box(40, 520, 1140, 110,
      "Test of interaction:  Cox robust p = 0.066  |  interval GEE p = 0.16  |  frailty model p = 0.17\n"
      "All z-scores inside -1.96 ... +1.96  ->  CANNOT reject H0.   95% CI for the ratio: 0.94 to 6.7 (includes 1)",
      GREEN, 18)
d.box(40, 670, 1140, 200,
      "Why we must be careful:\n"
      "1) B was NOT randomised: B users have more ulcers (median 3 vs 1) -> other differences may explain it\n"
      "2) small subgroup (28 pts): removing ONE patient moves p between 0.026 and 0.19\n"
      "3) exploratory: with 20 subgroups, 64% chance that at least one looks 'significant' by luck\n"
      "Verdict: an interesting SIGNAL, not EVIDENCE.",
      RED, 18)
d.save("07_interaction_hypothesis_H.excalidraw")

# ---------------------------------------------------------------- 08: Part 3 generative pipeline
d = Drawing()
d.text(40, 10, "Part 3: virtual patients and in-silico trials (what it CAN and CANNOT do)", 30)
boxes = [("REAL trial\n83 pts, 192 DUs", BLUE), ("FIT generator\nshared-frailty,\ninterval-censored\nPH model (8 params)", YELLOW),
         ("CHECK vs real data\n(criteria set BEFORE)", ORANGE), ("GENERATE virtual\npatients & trials\n(n = 83 ... 664)", GREEN),
         ("ANALYSE each with\nthe SAME Cox test", YELLOW)]
for i, (t, c) in enumerate(boxes):
    d.box(40 + i * 250, 80, 210, 150, t, c, 17)
    if i < 4: d.arrow(40 + i * 250 + 215, 155, 40 + (i + 1) * 250 - 5, 155)
d.box(40, 270, 560, 200,
      "Pre-set checks:\nS1 healing % per group ......... PASS (12/12)\nS2 clustering ........................ FAIL (too much)\n"
      "S3 false alarms 5%? ............. FAIL (8.4%)\nS4 plausible patients ........... PASS", GREY, 18)
d.box(660, 270, 560, 200,
      "Answers (DESIGN questions):\n- our test gives ~8% false alarms, not 5%\n- power for H at n = 83: ~29%\n"
      "- ~400 to 660 patients needed for 80% power\n-> the 'not significant' in Part 2 is UNINFORMATIVE", GREEN, 18)
d.box(40, 520, 1180, 170,
      "NOT ALLOWED (circular!): add 400 virtual patients to the 83 real ones and re-test H\n"
      "p drops from 0.066 to 0.002 ... but the virtual patients were built FROM the same 83 patients.\n"
      "= asking the same witness 400 times and calling it 400 witnesses.  No new information!",
      RED, 19)
d.box(40, 730, 1180, 110,
      "The generator CANNOT tell us whether H is true, or whether B causes the benefit.\n"
      "Only NEW real data can: a bigger trial, randomising A within B users, or pooled data from other DU trials.",
      YELLOW, 19)
d.save("08_generative_virtual_trials.excalidraw")

# ---------------------------------------------------------------- 09: how the 3 tables link (data map)
# Clean style for other readers: normal font (2 = Helvetica), straight lines, one row per column.
d = Drawing()
F, CODE = 2, 3
CARD_W, TAG_W, NAME_W, HEAD_H, COLHEAD_H, ROW_H = 620, 58, 262, 66, 30, 34
PK_BG, FK_BG = "#fff3bf", "#e7f5ff"


def card(x, y, title, subtitle, rows, head_bg):
    """Draw one table as a card. rows = [(tag, column_name, meaning)]. Returns the y-centre of each row."""
    d.box(x, y, CARD_W, HEAD_H, f"{title}\n{subtitle}", head_bg, 18, font=F, rough=0)
    hy = y + HEAD_H
    d.box(x, hy, CARD_W, COLHEAD_H, "", GREY, rough=0, sw=1)
    d.text(x + TAG_W + 4, hy + 7, "COLUMN", 13, "#495057", font=F)
    d.text(x + TAG_W + NAME_W + 14, hy + 7, "WHAT IT MEANS", 13, "#495057", font=F)
    centres = []
    for i, (tag, name, meaning) in enumerate(rows):
        ry = hy + COLHEAD_H + i * ROW_H
        bg = PK_BG if "PK" in tag else FK_BG if "FK" in tag else "#ffffff"
        d.box(x, ry, CARD_W, ROW_H, "", bg, rough=0, sw=1)
        if tag:
            d.text(x + 8, ry + 10, tag, 12, RED_INK if "PK" in tag else BLUE_INK, font=F)
        d.text(x + TAG_W + 4, ry + 8, name, 15, INK, font=F)
        d.text(x + TAG_W + NAME_W + 14, ry + 8, meaning, 15, "#343a40", font=F)
        centres.append(ry + ROW_H / 2)
    d.line([(x + TAG_W + NAME_W + 6, hy), (x + TAG_W + NAME_W + 6, hy + COLHEAD_H + len(rows) * ROW_H)],
           color="#adb5bd", sw=1)
    return centres


d.text(40, 10, "Data map: how the 3 trial tables are linked", 30, font=F)
d.text(40, 55, "Every table shares the column patient_id. It works like a student number that connects "
               "the student register, the homework sheets and the report cards.", 17, "#495057", font=F)
d.box(40, 92, 120, 32, "PK", PK_BG, 14, RED_INK, font=F, rough=0, sw=1)
d.text(170, 98, "primary key: unique in its table, one per row", 15, font=F)
d.box(560, 92, 120, 32, "FK", FK_BG, 14, BLUE_INK, font=F, rough=0, sw=1)
d.text(690, 98, "foreign key: points to a patient in patients.csv", 15, font=F)
d.arrow(1120, 108, 1200, 108, rough=0)
d.text(1215, 98, "one patient  ->  many rows in the other table (one-to-many)", 15, font=F)

Y = 160
ulc = card(40, Y, "ulcers.csv", "192 rows  |  1 row = 1 ulcer present at week 0", [
    ("PK", "du_id", "Unique ulcer ID (D001, D002 ...)"),
    ("FK", "patient_id", "Whose ulcer?  ->  patients.csv"),
    ("", "largest_diameter_mm", "Size at week 0 (mm)"),
    ("", "duration_days_patient_estimate", "How old the ulcer is (days)"),
    ("", "event_healed", "1 = seen healed during the study"),
    ("", "healing_visit_week", "Week first seen healed (blank = never)"),
    ("", "time_weeks", "Weeks until healed, or last visit"),
    ("", "healed_by_w4 / w8 / w12", "1 = healed by that week"),
], ORANGE)
pat = card(820, Y, "patients.csv", "83 rows  |  1 row = 1 patient", [
    ("PK", "patient_id", "Unique patient ID (P001 ... P083)"),
    ("", "centre_id", "Hospital (25 centres)"),
    ("", "treatment", "A or Placebo (chosen at random)"),
    ("", "background_therapy_B", "1 = also takes therapy B (for H)"),
    ("", "stratum_du_ge3", "1 = started with 3 or more ulcers"),
    ("", "baseline_du_count", "Number of ulcers at week 0"),
    ("", "age_years, sex", "Age and sex"),
    ("", "pain_vas_w0 / w12", "Pain 0-100 at week 0 and week 12"),
    ("", "haq_w0 / w12", "Disability 0-3 at week 0 and week 12"),
    ("", "discontinued_treatment", "1 = stopped the drug early"),
    ("", "last_assessed_week", "Last visit seen: week 4, 8 or 12"),
    ("", "complete_healing_w12", "1 = all ulcers healed at week 12"),
    ("", "... 35 more columns", "History, risk factors, other scores"),
], BLUE)
vis = card(1600, Y, "visits.csv", "332 rows  |  1 row = 1 patient at 1 visit", [
    ("PK FK", "patient_id", "Which patient?  ->  patients.csv"),
    ("PK", "visit_week", "Visit week: 0, 4, 8 or 12"),
    ("", "assessed", "1 = patient was examined"),
    ("", "active_baseline_du", "Old ulcers still open"),
    ("", "active_new_du", "New ulcers that appeared"),
    ("", "active_total_du", "Old + new (blank if not examined)"),
    ("", "active_total_du_locf", "Total, gaps filled with last value"),
], GREEN)
d.text(1600, Y + HEAD_H + COLHEAD_H + 7 * ROW_H + 10,
       "patient_id + visit_week together are unique\n(83 patients x 4 visits = 332 rows)", 14, "#495057", font=F)

# links: patients.patient_id -> ulcers.patient_id and visits.patient_id
d.arrow(818, pat[0], 662, ulc[1], color=BLUE_INK, rough=0, sw=3)
d.text(690, pat[0] - 62, "1 patient\nhas 1 to 8\nulcers", 15, BLUE_INK, font=F)
d.arrow(1442, pat[0], 1598, vis[0], color=BLUE_INK, rough=0, sw=3)
d.text(1470, pat[0] - 62, "1 patient\nhas exactly\n4 visits", 15, BLUE_INK, font=F)

B = 760
d.box(40, B, 700, 250,
      "Join the tables in pandas\n\n"
      "ulc = ulcers.merge(\n"
      "    patients[['patient_id', 'treatment',\n"
      "              'background_therapy_B']],\n"
      "    on='patient_id', how='left',\n"
      "    validate='many_to_one')\n\n"
      "Result: 192 rows, each ulcer now has its group", YELLOW, 16, font=CODE, rough=0, align="left")
d.box(780, B, 700, 250,
      "Health checks on the links (all pass)\n\n"
      "1. Every patient_id in ulcers and visits exists in patients\n"
      "2. Ulcers per patient = baseline_du_count (total 192)\n"
      "3. Every patient has exactly 4 visits\n"
      "4. Week 0 active_baseline_du = baseline_du_count\n"
      "5. No duplicate (patient_id, visit_week) pair", GREY, 16, font=F, rough=0, align="left")
d.box(1520, B, 700, 250,
      "Why this matters\n\n"
      "- treatment and therapy B are stored ONLY in patients.csv,\n"
      "  so merge them in before comparing ulcers.\n\n"
      "- Ulcers of the same patient share the same body and\n"
      "  treatment: they are clustered, so 192 ulcers are NOT\n"
      "  192 independent pieces of evidence.", RED, 16, font=F, rough=0, align="left")
d.save("09_data_map_table_relations.excalidraw")
