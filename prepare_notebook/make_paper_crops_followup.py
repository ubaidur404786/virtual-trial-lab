# Cut small crops of the SEDUCE paper for the follow-up notebook and find WHERE each crop is:
# page, column, the heading above it, and the line numbers under that heading (counted by the script).
# Output: followup_figures/<name>.png  +  followup_figures/crops.json  (the builder embeds the images in the notebook)
# Run from the project folder (needs PyMuPDF):  python prepare_notebook/make_paper_crops_followup.py
import json, os
import pymupdf as fitz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PDF = os.path.join(ROOT, "Helping Guide", "SEDUCE Ann Rheum Dis 2015.pdf")
OUT = os.path.join(ROOT, "followup_figures")
os.makedirs(OUT, exist_ok=True)
doc = fitz.open(PDF)
LEFT, RIGHT, ABSTRACT = (40, 291), (305, 555), (143, 345)
COL_NAME = {LEFT: "left column", RIGHT: "right column", ABSTRACT: "abstract box"}
INFO = {}


def text_lines(page, cols):
    """All text lines inside a column, top to bottom: (y0, y1, font size, bold, text)."""
    out = []
    for b in doc[page - 1].get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            x0, y0, x1, y1 = l["bbox"]
            if cols[0] - 2 <= x0 <= cols[1] and y0 > 40:
                sp = l["spans"][0]
                bold = all(x["font"].endswith(".B") for x in l["spans"] if x["text"].strip())
                out.append((y0, y1, round(sp["size"], 1), bold,
                            "".join(s["text"] for s in l["spans"]).strip()))
    return sorted(out)


def crop(name, page, start, end, cols, heading=None, pad=2.5, zoom=2.2):
    """Crop from the line holding `start` to the line holding `end`, and count its lines under the heading above."""
    pg = doc[page - 1]
    clip_col = fitz.Rect(cols[0], 0, cols[1], pg.rect.height)
    s = [r for r in pg.search_for(start) if clip_col.intersects(r)]
    e = [r for r in pg.search_for(end) if clip_col.intersects(r)]
    assert s and e, (name, start, end)
    y0 = s[0].y0 - pad
    y1 = max(r.y1 for r in e if r.y0 >= y0 - 1) + 0.6
    pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(cols[0], y0, cols[1], y1)).save(os.path.join(OUT, name + ".png"))

    lines = text_lines(page, cols)
    body = [l for l in lines if 8.5 <= l[2] <= 9.6 and not l[3] and l[4]]   # body text (headings are whole-bold lines)
    first = next(i for i, l in enumerate(body) if l[0] >= y0 - 1)
    last = max(i for i, l in enumerate(body) if l[1] <= y1 + 1)
    # the heading = the last heading line above the crop in this column (if there is one)
    heads = [l for l in lines if l[0] <= y0 + pad + 1 and l[3] and 9.4 <= l[2] < 11]
    if heads and heading is None:
        parts = [heads[-1]]                                            # a heading can use 2 lines: join them
        for h in reversed(heads[:-1]):
            if parts[0][0] - h[1] < 4:
                parts.insert(0, h)
        heading = " ".join(h[4] for h in parts)
    if heads:
        top = heads[-1][1]
        n0 = sum(1 for l in body if top < l[0] < body[first][0])
        where = f"lines {n0 + 1} to {n0 + last - first + 1} under the heading"
    else:
        where = f"lines {first + 1} to {last + 1} from the top of the column"
    INFO[name] = dict(page=page, column=COL_NAME[cols], heading=heading, lines=where)
    print(f"{name}: page {page}, {COL_NAME[cols]}, '{heading}', {where}")


def crop_rect(name, page, rect, where, zoom=2.0):
    doc[page - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(*rect)).save(os.path.join(OUT, name + ".png"))
    INFO[name] = dict(page=page, column=where, heading=None, lines=None)
    print(f"{name}: page {page}, {where}")


# Task 1: what A and B are
crop("paper_t1_abstract_drug", 1, "Randomised, placebo-controlled study in", "on ischaemic DU healing", ABSTRACT, heading="Abstract")
crop("paper_t1_bosentan_rule", 2, "Patients receiving bosentan at enrolment", "1 month before inclusion", LEFT)
crop("paper_t1_bosentan_alone", 1, "endothelin receptor antagonist, tested", "partial healing of DUs in SSc", RIGHT)
# Task 2: results vs the paper
crop("paper_t2_primary_hr", 3, "Primary end point", "model adjusted for the number of DUs at entry", RIGHT)
crop("paper_t2_per_protocol", 4, "Per protocol analysis", "adjusted for the number of DUs at entry.", RIGHT)
crop("paper_t2_bosentan_subgroup", 4, "Subgroup of patients receiving bosentan", "(p=0.41)", RIGHT)
crop("paper_t2_withdrawals", 3, "Eighty-four patients entered the study", "One patient withdrew prematurely", LEFT)
crop("paper_t2_safety", 4, "Adverse events led to study discontinuation", "dizziness: n=1 each", RIGHT)
# Task 3: the paper's own limitations
crop("paper_t3_high_placebo", 5, "An unexpectedly high healing rate", "were healed at W12 in the placebo group", LEFT)
crop("paper_t3_inaccurate_time", 5, "Inaccurate evaluation of time to healing", "Such a difference could not be detected", RIGHT)
crop("paper_t3_ccb", 5, "In our study, 45.1% of the patients", "observed in the placebo group.", RIGHT)
crop("paper_t3_endpoint", 6, "Time to healing is undoubtedly", "as the primary end point", LEFT)
crop("paper_t3_dose_recruitment", 6, "Among other potential limitations", "makes the study underpowered", LEFT)
crop("paper_t3_sample_size_plan", 2, "A total of 144 DUs", "set at 0.05", LEFT)
crop("paper_t3_conclusion", 6, "The results are promising in the subgroup", "receiving bosentan concomitantly", LEFT)
# whole figures
crop_rect("paper_t2_figure1_trial_profile", 2, (305, 396, 555, 752), "Figure 1 (trial profile), right column")
crop_rect("paper_t2_figure2_healing", 5, (40, 48, 555, 268), "Figure 2, top of the page")

json.dump(INFO, open(os.path.join(OUT, "crops.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
