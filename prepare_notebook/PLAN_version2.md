# Plan: `Ubaid_DU_trail_analysis v2.ipynb`

## What I want

`Ubaid_DU_trail_analysis.ipynb` (version 1) is what Prof. Garcia already read. I **never change** that file.

`Ubaid_DU_trail_analysis v2.ipynb` is a copy of it. In this copy:

- every **old** text, code cell and output stays **exactly as it was**;
- every **new** thing is added **next to** the old part it belongs to, so the reader sees new and old side by side;
- a reader who already read version 1 can **jump from one green box to the next** and skip everything else.

The end goal: answer all 11 tasks of the email in **simple English**, compare my results with the **paper** step by step (with a small crop of the paper and its page number), and show the reader exactly where each number comes from.

---

## 1. The 3 ways a new thing looks (the same everywhere)

| What is new | How it looks | Example |
|---|---|---|
| **A task answer** (one of the 11 email items) | a **green box**: red task title, then the green "Comment N Start / End" headings | see box below |
| **A small new fact inside an old sentence** | a red word in round brackets, old sentence untouched | `Treatment A (<span style="color: red;">sildenafil</span>)` |
| **A new code cell** | first line is `# VERSION 2 - Task N: ...` and, if it reruns an old cell, `# Rerun of code cell in Section X.Y with one change: ...` | see section 5 |

### The green box (the same HTML for every task)

```html
<div style="border: 3px solid #2b8a3e; border-radius: 10px; padding: 14px; background-color: #f3faf5;">

<h2 style="color: red;">Task N (Part B)</h2>
<h3 style="color: red;">the exact sentence of the email</h3>

<h2 style="color: green;">Comment N Start :</h2>

... my answer in simple words, tables, small figures, paper crops ...

<h2 style="color: green;">Comment N End :</h2>
</div>
```

- An empty line after `<div ...>` and before `</div>` is needed, otherwise the Markdown inside (tables, bold) is not drawn.
- **Important:** colours and boxes show in **Jupyter, VS Code and Colab**, but **GitHub's notebook viewer removes them** (it shows plain text). If I share a GitHub link, I also share a PDF/HTML export of the notebook. I will add one line about this in the "Version 2" note.

---

## 2. Heading structure: Part 1 to Part 4

The notebook already has `Part1`, `Part 2`, `Part3`, `Part 4` headings. I only make them the same style (red `<h1>` and a line under them), without changing the sections inside:

| Notebook part | Old sections inside (kept) | New task boxes added inside |
|---|---|---|
| **Part 1: About the data** | 0 About the study, 1 Libraries, 2 Testing steps, 3 Load, 4 Missing values, 5 Patients/ulcers/visits, 6 Baseline | **Task 1** (already done by me, put in its green box) |
| **Part 2: Data analysis** | 7 Primary analysis (KM + Cox), 8 Secondary analyses | small red pointers: "compared with the paper in Task 2" |
| **Part 3: Hypothesis testing (H)** | 9 Hypothesis H (9.1 subgroups, 9.2 interaction) | **Task 2**, **Task 3**, link to `explanations/hypothesis_testing/explanation.md` |
| **Part 4: Generative AI (virtual trials)** | 10.1 to 10.12 | **Tasks 4, 5, 6** (Part B) next to 10.8 / 10.9 / 10.11, then **Tasks 7 to 11** (Part C) as a new 10.13, then **Final answer** |
| End | 11 Summary, References, Tools and AI use | new rows in red, new references in red, new AI note |

The email's **Part A / B / C** are shown inside the task boxes ("Task 4 (Part B)"), so both orders are clear: the notebook order (Part 1 to 4) and the email order (Part A, B, C).

---

## 3. The top of the notebook (cell 1), corrected

The current text has grammar mistakes. New text (same meaning, simple English):

```markdown
<h1 style="color: red;">Version 2</h1>

**If you already read version 1, read only the green boxes.** In version 2 I answer all the
questions of your email (Tasks 1 to 11) and compare my results with the <span style="color: red;">paper</span>
(Hachulla et al., Ann Rheum Dis 2015, the SEDUCE trial).

I did not change any old text, code or result. Everything new is marked like this:

| Mark | Meaning |
|---|---|
| green box with a red **Task** title | my answer to one email task (green "Comment Start / End" headings) |
| <span style="color: red;">red word</span> in an old sentence | a new fact added to the old text (for example the drug name) |
| code cell starting with `# VERSION 2` | new code; if it reruns an old cell, the first lines say which cell and what changed |

**Where is each task?**

| Task | Email part | What | Where |
|---|---|---|---|
| 1 | A | What are A and B? | Part 1, after the title |
| 2 | A | My results vs the paper | Part 3, after 9.2 |
| ... | ... | ... | ... (all 11 rows, each a link to its box) |
| Final | | The answer to the whole problem | before Section 11 |

(Colours show in Jupyter, VS Code and Colab, not in the GitHub preview.)
```

Each row of the table is a clickable link (`[Task 5](#task-5)`); each green box starts with `<a id="task-5"></a>`.

---

## 4. Each task: where it goes, what I show, which paper crop

**Paper pages:** the PDF has 8 pages. I always write **both** the PDF page and the section/paragraph, for example:
*"Paper, page 4, section **Results → Primary end point**, paragraph 1"*. The crop shows only the exact sentence or table row with the number, never the whole page.

**Figures:** all new figures are **small** (about 4 x 3 inches) and saved in `version2_figures/`. I show 2 or 3 of them **side by side** with an HTML table, each with a caption that says which step it belongs to:

```html
<table><tr>
<td><img src="version2_figures/t2_paper_hr.png" width="300"><br><b>Fig 2a</b> (Step 2.1): the paper's HR, page 4</td>
<td><img src="version2_figures/t2_our_hr.png" width="300"><br><b>Fig 2b</b> (Step 2.1): my HR, Section 7.2</td>
</tr></table>
```

### Part A: Context

| Task | Box placed | Steps inside the box | Paper crop (page, section) | New code |
|---|---|---|---|---|
| **1** A and B | Part 1 (cell 4, already written) | keep my text; add the 2 crops; add red names in the old headings/comments of sections 7, 8, 9, 10, 11 (about 15 places, **text only**, old figure labels stay "A"/"B") | p.1 title + abstract ("sildenafil 20 mg t.i.d."); p.2 **Patients and methods → Patients**, the bosentan "stable for at least 1 month" sentence | none |
| **2** Results vs paper | Part 3, after 9.2 | 2.1 primary HR; 2.2 bosentan subgroup (and adjusted for severity); 2.3 placebo healing % at W4/W8/W12; 2.4 dropouts; 2.5 one summary table (paper / mine / same or different); 2.6 why my numbers differ (synthetic copy, random healing times, bootstrap spread 0.88 to 2.48); 2.7 why synthetic data cannot give clinical conclusions | p.4 **Results → Primary end point** (HR 1.33, p 0.18); p.4 bosentan subgroup sentence (p 0.08 → 0.41 after adjustment); p.5 **Figure 2** (healing % per visit); p.3 **Figure 1** trial profile (dropouts) | rerun of 9.1 with `baseline_du_count` added; healing % per visit; dropout counts; bootstrap of HR |
| **3** Paper's own limitations | right after Task 2 | table: limitation in the paper → what it means in simple words → where I see it in my data | p.6 **Discussion → reasons for not reaching the primary end point**; p.6 **Strengths and limitations** | Extra: sample-size check (81 events: 80% power only one-sided) |

Small red pointers in Part 2 (one line each, under the old comments in 5, 7.1, 7.2, 9.1):
`<span style="color: red;">Version 2: compared with the paper in Task 2, Step 2.1.</span>`

### Part B: Strengthen the simulator (inside Part 4)

| Task | Box placed | Steps inside the box | New code |
|---|---|---|---|
| **4** S3 with 2,000 trials | after 10.9 | 4.1 why 300 trials are not enough (Monte-Carlo error (the noise of a simulation)): SE = sqrt(0.05·0.95/300) = 1.3 points; 4.2 run 2,000 null trials; 4.3 result 8.25% (CI 7.1 to 9.5) → the 8% is **real**, not noise; 4.4 why (few B patients + robust SE in small samples + ties) | fast Cox function (checked against lifelines first), generator v2, 2,000 trials |
| **5** Power table | after Task 4 | 5.1 grid: interaction HR {1, 1.5, 2, 2.45, 3} × n {83, 120, 200, 300, 400, 600}; 5.2 table + small power curves; 5.3 hand check with the Schoenfeld formula (a formula for power from number of events); 5.4 reading: 80% power needs about 280 patients for HR 2.0 | grid loop |
| **6** Fix S4 | next to 10.8 (old S4 comment) | 6.1 what the old S4 checked and why it was not enough; 6.2 the direct check: "no ulcer is healed after the patient's last visit" on real, null and calibrated data; 6.3 a deliberately broken generator to show the check **can fail**; 6.4 results explained | generator returns `last` per ulcer; check function |

### Part C: Use the generator to explore H (new section 10.13)

| Task | Steps inside the box | Where the numbers come from |
|---|---|---|
| **7** Four-cell scenarios | healing % in each of 4 groups (sildenafil/placebo × bosentan/no bosentan) from published values (SEDUCE placebo 66%, RAPIDS-2: bosentan does not speed healing); % → hazard by hand (λ = −ln(1 − p)/12); power of each scenario | paper p.5 Figure 2 crop + RAPIDS-2 reference |
| **8** Confounding | sicker patients take bosentan more, true interaction = 1 → how often a false "significant" interaction appears; then severity changes the sildenafil effect; then adjust for severity | simulation |
| **9** Winner's curse | true interaction 1.5, 5,000 trials; average observed HR when p is between 0.05 and 0.10 (exaggeration ratio (how much too big the estimate is)); my 2.45 sits in that window | simulation |
| **10** Design comparison | standard design vs randomise within bosentan strata vs enrich to 50% bosentan vs patient-level endpoint (ulcers at W12); smallest n for 80% power: enrich ≈ 250 is best, count endpoint ≈ 465 is worst | simulation |
| **11** Robustness | non-constant hazard, treatment-related dropout, stronger frailty (shared patient effect); false alarms and power at n = 83 and 200; do my conclusions hold? | simulation |

**Final answer** box (before Section 11): the problem in 3 lines → what I found (one table) → what it means → what a next trial should do. Plus 4 one-line answers I can say in the interview.

**Section 11 Summary:** old table kept; new rows added in red (S3 with 2,000 trials, power table, design result).

---

## 5. How every task box is written (my style)

```
Task N title (red) + email sentence (red)
Comment N Start (green)
  What is the question?        -> 1-3 short sentences
  Step N.1, N.2, ...           -> one idea per step, numbers in bold
     paper crop (if any)       -> caption: page, section, paragraph
     my result                 -> small figure / table, side by side with the paper
     Same or different?        -> one line
  In simple words              -> what it means for H
Comment N End (green)
```

Rules:

- Short sentences, simple words. A technical word gets a plain meaning in round brackets the first time it appears in a box, for example *censored (we stopped watching before it healed)*, *hazard ratio (how many times faster it heals)*.
- Every number says where it comes from: *"code cell Task 4.2, printed line 2"* or *"paper, page 4, Results"*.
- If a new code cell reruns an old one, the comment and the code both say it:

  ```python
  # VERSION 2 - Task 2, Step 2.2
  # Rerun of the code cell in Section 9.1 with ONE change:
  #   added "baseline_du_count" to the model (the paper adjusts for severity this way)
  ```

- Dummy examples and ASCII chains only where a task needs a hidden calculation (Monte-Carlo SE in Task 4, % → hazard in Task 7, exaggeration ratio in Task 9). The long teaching version stays in `explanations/hypothesis_testing/explanation.md`; the notebook links to it from Part 3 ("for a step-by-step explanation of the interaction test, see ...").

---

## 6. Where the new code comes from, and how it is run

- The code and results of all 11 tasks already exist in `prepare_notebook/version1_DU_trial_analysis.ipynb` (my working notebook, built and checked on 1 Dec). I **copy** the needed cells from there, with the same seed (`SEED = 2026`), so the numbers are the same as in the web app.
- New cells are written so they do **not** overwrite old variable names (prefix `v2_`), so old cells still give the same output.
- Running the whole notebook takes about 20 to 25 minutes (the simulations). I run it **in the Terminal panel** so the progress is visible:
  `jupyter nbconvert --to notebook --execute --inplace "Ubaid_DU_trail_analysis v2.ipynb"`
- After the run, a small script compares **every old cell's output** with the original file. If any old output changed (for example a random number), I put the original output back, so version 1 results stay word for word.
- `Ubaid_DU_trail_analysis.ipynb` (version 1) is never opened for writing.

---

## 7. Paper crops

- Made from `Helping Guide/SEDUCE Ann Rheum Dis 2015.pdf` with PyMuPDF: I crop only the sentence, table row or figure needed, at 150 dpi, saved in `version2_figures/paper_*.png`.
- The 14 crops in `prepare_notebook/paper_figures/` are re-cut **smaller** (they are now whole paragraphs).
- Every crop has a caption: *Hachulla et al. 2015, page 4, "Results → Primary end point", paragraph 1.* The paper is Open Access (CC BY-NC 4.0), so short crops with a citation are allowed; I say this once in the Version 2 note.

---

## 8. AI use (new text, added under the old "Tools and AI use", in red)

> **Version 2.** For version 2 I again used an AI assistant (Claude, in the Claude Code desktop app). I used it to **brainstorm**: to read the paper with me, to find new ideas and methods for the 11 tasks (for example the Monte-Carlo error, the winner's curse, the design comparison), to try other ways to solve the same problem, and to find references. It also helped me with code, as in version 1.
> **I ran every code cell myself and checked every result and every comparison with the paper.** The explanations are written in my own words.

Note for me: the old AI text (version 1) says the AI helped draft code. The new text must stay honest with that, so I keep "it also helped me with code" and do not write "only brainstorming".

---

## 9. Order of work

1. Copy-check: confirm `v2` = version 1 + my cells 0, 1, 2, 4 changes (done).
2. Cell 1 "Version 2" note + task map with links.
3. Part headings in one style; Task 1 in its green box + 2 paper crops; red drug names in old text.
4. Cut the small paper crops (about 12).
5. Part A: Tasks 2 and 3 (markdown + new code cells).
6. Part B: Tasks 4, 5, 6.
7. Part C: Tasks 7 to 11, Final answer, Summary rows, References, AI note.
8. Run the notebook in the Terminal panel (about 25 min), restore any changed old outputs, check every number in the text against the printed outputs.
9. Open it in VS Code / Jupyter and look at every green box (colours, side-by-side figures, links).
10. Later, if I like it: export `explanation.md` to Word (steps with their figures side by side) for the interview/presentation.

**Deadline:** send notebook + app to Prof. Garcia by **Thursday 3 Dec, 13:00 CET**.
