# Check the executed follow-up notebook:
#  1. no error in any cell, every code cell ran
#  2. no cell reads a local file other than the 3 CSV files (so it works alone in Colab)
#  3. every embedded image decodes, no image points to a local file
#  4. key numbers written in the text appear in the printed outputs
import base64, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
nb = json.load(open(os.path.join(ROOT, "Ubaid_DU_followup_answers.ipynb"), encoding="utf-8"))
cells = nb["cells"]
ok = True

def out_text(c):
    t = []
    for o in c.get("outputs", []):
        if "text" in o: t.append("".join(o["text"]))
        elif "data" in o and "text/plain" in o["data"]: t.append("".join(o["data"]["text/plain"]))
    return "\n".join(t)

# 1
code = [c for c in cells if c["cell_type"] == "code"]
errors = [i for i, c in enumerate(cells) if any(o.get("output_type") == "error" for o in c.get("outputs", []))]
not_run = [i for i, c in enumerate(cells) if c["cell_type"] == "code" and c.get("execution_count") is None]
print(f"1. code cells {len(code)}, errors {errors}, not run {not_run}")
ok &= not errors and not not_run

# 2
reads = set()
for c in code:
    for m in re.findall(r"""(?:read_csv|load|open)\(\s*["']([^"']+)["']""", "".join(c["source"])):
        reads.add(m)
print("2. files read by the code:", sorted(reads))
ok &= reads <= {"patients.csv", "ulcers.csv", "visits.csv"}

# 3
md = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "markdown")
srcs = re.findall(r'<img src="([^"]+)"', md)
local = [s for s in srcs if not s.startswith("data:image/png;base64,")]
bad = 0
for s in srcs:
    if s.startswith("data:"):
        raw = base64.b64decode(s.split(",", 1)[1])
        bad += raw[:8] != b"\x89PNG\r\n\x1a\n"
figs = sum("image/png" in o.get("data", {}) for c in code for o in c.get("outputs", []))
print(f"3. embedded paper crops {len(srcs)}, local image links {local}, broken {bad}; figures in outputs {figs}")
ok &= not local and bad == 0

# 4: number in the text -> must appear in the output of the code cells
allout = "\n".join(out_text(c) for c in code)
expected = {
    "Task 1": ["42 / 41", "192 (89 / 103)", "28 (15 / 13)", "35 / 38", "9.6 / 4.1"],
    "Task 2.1": ["1.42", "0.18", "1.34", "0.25", "1.64", "1.55"],
    "Task 2.2": ["2.24", "0.06"],
    "Task 2.3": ["0.495", "0.055", "0.079"],
    "Task 2.6": ["0.88 to 2.48"],
    "Task 3": ["one-sided 0.80", "two-sided 0.70"],
    "Calibration": ["factor = 1.36", "interaction of 3.38"],
    "Task 4": ["'rate %': 8.25", "7.2", "6.8"],
    "Task 5": ["54.1", "37.7", "20.1", "278", "171", "more than 600"],
    "Task 6": ["213"],
    "Task 7": ["20.4", "55.1", "32.5", "23.7"],
    "Task 8": ["6.85", "7.7", "14.2", "9.1", "26.6", "5.1"],
    "Task 9": ["2.17", "2.84", "2.59"],
    "Task 11": ["37.5", "85.5", "55.5", "37.7"],
}
for task, nums in expected.items():
    miss = [n for n in nums if n not in allout]
    print(f"4. {task:12s}", "OK" if not miss else f"MISSING {miss}")
    ok &= not miss
print("\nALL CHECKS PASS" if ok else "\nSOME CHECKS FAILED")
