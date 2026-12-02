# Plan: the follow-up answers notebook

## 1. What I make

| File | What it is |
|---|---|
| `Ubaid_DU_trail_analysis.ipynb` | **version 1, not changed at all.** The new notebook links to it ("details in v1, Section 9.2") |
| **`Ubaid_DU_followup_answers.ipynb`** (new) | **only the answers to the 11 tasks** of the email, in the email's order: Part A, Part B, Part C |
| `Ubaid_DU_followup_answers.html` (new) | the same notebook as a web page, because GitHub removes the colours and boxes |

**The examiner reviews it in Google Colab**, so the notebook must work **alone**, with no other file next to it (see section 8).

The mixed `Ubaid_DU_trail_analysis v2.ipynb` stays on my computer as a backup. I do not submit it.

## 2. The flow of the notebook (top to bottom)

| # | Section | What the reader gets |
|---|---|---|
| 0 | **Title and "How to read this notebook"** | 5 lines: what this notebook is, the link to version 1, the colour legend, and a clickable task list |
| 1 | **Setup** | libraries (each with a `# Reference:` link, as in version 1), load the 3 CSV files, the paper's full name |
| A | **Part A: the real trial and the paper** | Task 1 (what are A and B), Task 2 (my numbers vs the paper), Task 3 (the paper's own limitations) |
| B | **Part B: can I trust my virtual trials?** | Task 4 (is 8% false alarms real or noise), Task 5 (power table), Task 6 (S4 fixed) |
| C | **Part C: what the virtual trials teach about H** | Tasks 7, 8, 9, 10, 11 |
| | **Final answer** | 5 to 6 short lines: the answer to the whole problem |
| | **References** | the paper, the libraries, the methods (Schoenfeld, winner's curse ...) |
| | **Note on AI use** | one short line (see section 7) |

## 3. Every task looks the same (my style, like my Task 1 in version 2)

```
<h2 red>  Task N (Part X)
<h3 red>  the exact sentence of the email
<h2 green> CommentN Start :

  The question in simple words      1 or 2 sentences, no jargon
  What the paper says               small paper crop + caption + the sentence in my own words
  What I did                        1 short code cell (or none)
  What I found                      1 table or 1 figure (2 figures side by side if needed)
  So ...                            2 or 3 lines: what it means for H
  More details                      "version 1, Section 10.9" (only if it exists there)

<h2 green> CommentN End :
```

- The box has a green border (no background colour, so it stays readable in dark mode).
- Simple English. A technical word gets its meaning in round brackets the first time, for example *power (the chance to find the effect if it is real)*.
- No duplicate: if version 1 already shows something, I write one line and link to it.
- Tables like in my version 1: `| In the data | In the paper | What it means |`.

## 4. The paper crops (so nobody needs to open the PDF)

Every crop has a caption with **page, column, heading, paragraph and lines**, for example:

> *Hachulla et al. 2015, page 3, right column, "Results → Primary end point", paragraph 1, lines 4 to 7.*

Under each crop I also write **what it says in simple words**, so the reader understands it even without reading the crop.
The line numbers are counted by the crop script (PyMuPDF reads each line of the paragraph), not by hand.

| Task | Crop (already made) | Page | What it supports |
|---|---|---|---|
| 1 | abstract: sildenafil 20 mg t.i.d. | 1 | A = sildenafil |
| 1 | bosentan "stable for at least 1 month" | 2 | B = bosentan, same rule as the data dictionary |
| 1 | bosentan alone does not heal DUs | 1 | why H is interesting |
| 2 | primary HR 1.33, p = 0.18 | 3 | primary result |
| 2 | per protocol result | 4 | second result |
| 2 | bosentan subgroup | 4 | H in the paper |
| 2 | Figure 2: healing % per visit | 5 | placebo healing rates |
| 2 | Figure 1: trial profile (8 / 6 dropouts) | 2 | dropouts |
| 3 | high placebo healing | 5 | limitation 1 |
| 3 | time to healing not exact (visits only) | 5 | limitation 2 |
| 3 | calcium channel blockers | 5 | limitation 3 |
| 3 | endpoint choice | 6 | limitation 4 |
| 3 | dose and slow recruitment, underpowered | 6 | limitation 5 |
| 3 | sample size plan (144 DUs) | 2 | why power was low |
| 3 | conclusion about the bosentan subgroup | 6 | the paper's own view of H |

Parts B and C are about my virtual trials, so they need fewer crops. I reuse the sample size crop in Task 5 and the bosentan subgroup crop in Task 9 (the paper's numbers are the "winner" we check).

## 5. Code: short and simple

- Libraries only: **pandas, numpy, scipy, matplotlib, lifelines, statsmodels** (the same as version 1).
- Every code cell starts with a comment saying what it does, and every library call has a `# Reference:` link, as in version 1. `followup_tools.py` has the same reference comments.
- The helper functions (virtual trial generator, fast Cox) are in **one cell** called "Helper functions". In Colab it is folded (`# @title`), so the reader sees only the title and can click to open the code. The fast Cox is needed because thousands of trials with lifelines take hours; one cell shows it gives the **same HR as lifelines**, so the reader can trust it.
- Long simulations (Tasks 4, 5, 7 to 11) run inside the notebook. All results are **already saved in the notebook**, so the examiner does not need to run anything. The top says how long "Run all" takes. Same seed (2026), so the numbers stay the same.
- Each figure is small (about 4 x 3 inches), 2 side by side when they belong together.
- The numbers are the ones already checked in version 2 (for example HR 1.42, p = 0.18; false alarms 8.25%; 278 patients for 80% power). Nothing new to check, only cleaner.

## 6. Checking at the end

1. Run the whole notebook from a fresh kernel in the Terminal panel (visible progress for every cell), in an empty folder that has **only the 3 CSV files**, the same as Colab after the upload.
2. Confirm **no error** in any cell, and that no cell reads any other local file (no `version2_figures/`, no `.py`).
3. A small script compares **every number written in the text** with the printed output, so the text and the results always agree.
4. Confirm every figure and every paper crop is shown (no broken image links).
5. Export to HTML and look at it in the browser (light and dark mode).

## 7. Note on AI use (at the end, short)

> **Note.** To make this notebook easy to read, I used AI to turn my rough comments into a clean, readable format. I ran every code cell and checked every result myself.

Version 1 already says the AI helped me with code, so this note stays honest with that.

## 8. Google Colab (the examiner reviews it there)

| Problem in Colab | What I do |
|---|---|
| Colab has no `lifelines` | the first cell installs it, only in Colab (the same Colab cell as version 1) |
| Colab has no CSV files | the same cell asks to upload `patients.csv`, `ulcers.csv`, `visits.csv`, as in version 1 |
| Images next to the notebook (`version2_figures/...png`) do **not** show in Colab | every paper crop is put **inside** the notebook (the image is stored in the cell itself), so it shows everywhere: Colab, Jupyter, VS Code, GitHub |
| Colab cannot see a separate `.py` file | the helper functions are in one folded cell in the notebook (`# @title Helper functions`) |
| Clickable links like `[Task 5](#task-5)` do not jump in Colab | every Part and Task title is a real markdown heading, so it shows in Colab's **Table of contents** (left side bar). The top of the notebook says: "use the Table of contents on the left to jump to a task" |
| Red titles must also appear in the Table of contents | titles are written as `## <span style="color: red;">Task 5 (Part B)</span>` (a heading with red colour), not as `<h2>` HTML |
| Dark theme in Colab | no background colours, only coloured text and a green border |
| Running takes time | all outputs are saved, so the examiner can read without running. The top says: "Results are already shown. Run all takes about N minutes" |

**Last check in Colab:** I cannot sign in to Colab for you. After my local checks, you open the notebook in Colab (File → Upload notebook) and look at it once; or you sign in inside the browser pane and I look at it with you there.
