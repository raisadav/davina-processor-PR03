#!/usr/bin/env python3
"""Jalankan sel kode semua notebook tanpa Jupyter; notebook tidak diubah. Gagal bila ada satu pemeriksaan gagal."""
import json, os, pathlib, subprocess, sys
A = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) == 2:
    p = pathlib.Path(sys.argv[1]).resolve(); os.chdir(p.parent); g = {"__name__": "__main__"}
    for i, c in enumerate(json.loads(p.read_text(encoding="utf-8"))["cells"]):
        if c["cell_type"] == "code":
            exec(compile("".join(c["source"]), f"{p.name} sel {i}", "exec"), g)
    sys.exit()
buruk = 0
from concurrent.futures import ThreadPoolExecutor
P = sorted(A.glob("CH*/notebook/*.ipynb"))                             # tiap notebook hanya menulis berkas babnya sendiri, jadi aman bersamaan
with ThreadPoolExecutor(4) as t: R = list(t.map(lambda p: subprocess.run([sys.executable, __file__, str(p)], capture_output=True, text=True), P))
for p, r in zip(P, R):
    akhir = [l for l in r.stdout.splitlines() if " NB " in l][-1:] or ["FAIL " + p.name + "\n" + r.stderr[-600:]]
    print(akhir[0]); buruk += r.returncode != 0
sys.exit(bool(buruk))
