# Execute "Ubaid_DU_trail_analysis v2.ipynb" in a scratch copy of the data (so the old Section 10.12 cell
# cannot overwrite web_app/src/data/sim_results.json), print progress for every cell, then:
#   - old cells get back EXACTLY their original outputs (version 1 results stay word for word)
#   - new (v2) cells keep their fresh outputs
#   - the new figures are copied to version2_figures/
# Run from the project folder with the project venv:
#   .venv\Scripts\python prepare_notebook\run_v2.py <scratch folder>
import json, os, shutil, sys, time, copy
import nbformat
from nbclient import NotebookClient

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NB = os.path.join(ROOT, "Ubaid_DU_trail_analysis v2.ipynb")
ORIG = os.path.join(ROOT, "prepare_notebook", "v2_before_build_backup.ipynb")
RUN = os.path.abspath(sys.argv[1])
os.makedirs(RUN, exist_ok=True)
for f in ["patients.csv", "ulcers.csv", "visits.csv"]:
    shutil.copy(os.path.join(ROOT, f), RUN)

nb = nbformat.read(NB, as_version=4)
n = len(nb.cells)
t_start = time.time()


class Progress(NotebookClient):
    async def async_execute_cell(self, cell, cell_index, **kw):
        t0 = time.time()
        first = (cell.source.splitlines() or [""])[0][:70]
        tag = "NEW" if "v2" in cell.metadata.get("tags", []) else "old"
        if cell.cell_type == "code":
            print(f"[{cell_index + 1:3d}/{n}] {tag} running: {first}", flush=True)
        r = await super().async_execute_cell(cell, cell_index, **kw)
        if cell.cell_type == "code":
            print(f"          done in {time.time() - t0:5.1f} s   (total {(time.time() - t_start) / 60:4.1f} min)", flush=True)
        return r


Progress(nb, kernel_name="du-trial", timeout=None, resources={"metadata": {"path": RUN}}).execute()

# put back the original outputs of every old cell (matched in order: old cells keep their order)
orig = json.load(open(ORIG, encoding="utf-8"))["cells"]
old_iter = iter(orig)
restored = 0
for c in nb.cells:
    if "v2" in c.metadata.get("tags", []):
        continue
    o = next(old_iter)
    if c.cell_type == "code":
        c.outputs = nbformat.from_dict(o.get("outputs", []))
        c.execution_count = o.get("execution_count")
        restored += 1
nbformat.write(nb, NB)

os.makedirs(os.path.join(ROOT, "version2_figures"), exist_ok=True)
figs = [f for f in os.listdir(os.path.join(RUN, "version2_figures"))]
for f in figs:
    shutil.copy(os.path.join(RUN, "version2_figures", f), os.path.join(ROOT, "version2_figures", f))
print(f"\nDONE in {(time.time() - t_start) / 60:.1f} min: {restored} old code cells restored, {len(figs)} new figures copied.")
