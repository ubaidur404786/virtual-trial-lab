# Print the text outputs of every new (v2) code cell, and confirm old cells are unchanged vs the backup.
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
nb = json.load(open(os.path.join(ROOT, "Ubaid_DU_trail_analysis v2.ipynb"), encoding="utf-8"))
orig = json.load(open(os.path.join(ROOT, "prepare_notebook", "v2_before_build_backup.ipynb"), encoding="utf-8"))["cells"]

old_cells = [c for c in nb["cells"] if "v2" not in c.get("metadata", {}).get("tags", [])]
same_code = all(a["source"] == b["source"] and a.get("outputs") == b.get("outputs")
                for a, b in zip(old_cells, orig) if a["cell_type"] == "code")
print(f"old cells: {len(old_cells)} (backup {len(orig)}); old code + outputs identical: {same_code}\n")

for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code" or "v2" not in c.get("metadata", {}).get("tags", []):
        continue
    print(f"===== cell {i}: {c['source'][0].strip()}")
    for o in c.get("outputs", []):
        if o.get("output_type") == "error":
            print("ERROR:", o["ename"], o["evalue"])
        elif "text" in o:
            print("".join(o["text"]).rstrip())
        elif "data" in o and "text/plain" in o["data"]:
            print("".join(o["data"]["text/plain"]).rstrip()[:3000])
