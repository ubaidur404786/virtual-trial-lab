# Cut small crops of the SEDUCE paper for version 2 of the notebook.
# Each crop shows only the sentence / table row / figure that the notebook compares with.
# Run from the project folder:  python prepare_notebook/make_paper_crops_v2.py
import os
import pymupdf as fitz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PDF = os.path.join(ROOT, "Helping Guide", "SEDUCE Ann Rheum Dis 2015.pdf")
OUT = os.path.join(ROOT, "version2_figures")
os.makedirs(OUT, exist_ok=True)
doc = fitz.open(PDF)
LEFT, RIGHT, ABSTRACT = (40, 291), (305, 555), (143, 345)


def crop(name, page, start, end, cols, pad=2.5, zoom=2.2):
    """Crop page `page` (1-based) from the line holding `start` to the line holding `end`, inside column `cols`."""
    pg = doc[page - 1]
    clip_col = fitz.Rect(cols[0], 0, cols[1], pg.rect.height)
    s = [r for r in pg.search_for(start) if clip_col.intersects(r)]
    e = [r for r in pg.search_for(end) if clip_col.intersects(r)]
    assert s and e, (name, start, end)
    y0 = s[0].y0 - pad
    y1 = max(r.y1 for r in e if r.y0 >= y0 - 1) + 0.6     # small bottom margin: no half line of the next sentence
    rect = fitz.Rect(cols[0], y0, cols[1], y1)
    pg.get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=rect).save(os.path.join(OUT, name + ".png"))
    print(f"{name}: page {page}, {rect}")


def crop_rect(name, page, rect, zoom=2.2):
    doc[page - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=fitz.Rect(*rect)).save(os.path.join(OUT, name + ".png"))
    print(f"{name}: page {page}, {rect}")


# Task 1: what A and B are
crop("paper_t1_abstract_drug", 1, "Randomised, placebo-controlled study in", "on ischaemic DU healing", ABSTRACT)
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

# Figures (whole figure, with its caption)
crop_rect("paper_t2_figure1_trial_profile", 2, (305, 396, 555, 752), zoom=1.8)
crop_rect("paper_t2_figure2_healing", 5, (40, 48, 555, 268), zoom=1.6)
