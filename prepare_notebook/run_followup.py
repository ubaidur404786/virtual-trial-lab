# Run "Ubaid_DU_followup_answers.ipynb" from a fresh kernel in an EMPTY folder that has only the 3 CSV files
# (the same situation as Google Colab after the upload), print progress for every cell, save the outputs,
# and write the measured run time into the first cell.
#   .venv\Scripts\python prepare_notebook\run_followup.py <empty scratch folder>
import math, os, shutil, sys, time
import nbformat
from nbclient import NotebookClient

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NB = os.path.join(ROOT, "Ubaid_DU_followup_answers.ipynb")
RUN = os.path.abspath(sys.argv[1])
if os.path.exists(RUN):
    shutil.rmtree(RUN)
os.makedirs(RUN)
for f in ["patients.csv", "ulcers.csv", "visits.csv"]:
    shutil.copy(os.path.join(ROOT, f), RUN)

nb = nbformat.read(NB, as_version=4)
n = len(nb.cells)
t_start = time.time()


class Progress(NotebookClient):
    async def async_execute_cell(self, cell, cell_index, **kw):
        t0 = time.time()
        if cell.cell_type == "code":
            print(f"[{cell_index + 1:2d}/{n}] running: {(cell.source.splitlines() or [''])[0][:80]}", flush=True)
        r = await super().async_execute_cell(cell, cell_index, **kw)
        if cell.cell_type == "code":
            print(f"        done in {time.time() - t0:6.1f} s   (total {(time.time() - t_start) / 60:4.1f} min)", flush=True)
        return r


Progress(nb, kernel_name="du-trial", timeout=None, resources={"metadata": {"path": RUN}}).execute()
minutes = (time.time() - t_start) / 60
nb.cells[0].source = nb.cells[0].source.replace("RUNTIME", str(5 * math.ceil(minutes / 5)))
nbformat.write(nb, NB)
left = sorted(set(os.listdir(RUN)) - {"patients.csv", "ulcers.csv", "visits.csv"})
print(f"\nDONE in {minutes:.1f} min. Files created in the run folder (should be none): {left}")
