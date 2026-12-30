#!/usr/bin/env python3
"""Rangkum manifest semua bab menjadi evidence/RINGKASAN.md. Angka tidak diketik tangan."""
import csv, datetime, hashlib, os, pathlib, re, sys
A = pathlib.Path(__file__).resolve().parent.parent
os.chdir(A)
b, total, mutan, buruk = [], 0, 0, 0
for m in sorted(A.glob("evidence/chapter*/manifest.csv")):
    baris = list(csv.DictReader(open(m, encoding="utf-8")))
    sva = {}
    p = m.with_name("manifest_sva.csv")
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8")):
            sva.setdefault(r["latihan"], []).append(r["hasil"])
    for i in dict.fromkeys(r["latihan"] for r in baris):
        rs = [r for r in baris if r["latihan"] == i]
        mt = [r for r in rs if re.fullmatch(r"mutan \w+ FAIL", r["pemeriksaan"])]
        n = next((re.search(r": (\d+) pem", r["rincian"]).group(1) for r in rs if r["pemeriksaan"] == "PASS awal" and "pem" in r["rincian"]), "?")
        ok = all(r["hasil"] == "OK" for r in rs)
        s = "-" if i not in sva else "OK" if all(x == "OK" for x in sva[i]) else "GAGAL"
        total += 1; mutan += len(mt); buruk += (not ok) or s == "GAGAL"
        b.append(f"| {i} | {'LULUS' if ok else 'GAGAL'} | {n} | {sum(r['hasil'] == 'OK' for r in mt)}/{len(mt)} | {s} | [log](chapter{m.parent.name[-2:]}/{i}.log) |")
h = [f"| `{f.relative_to(A).as_posix()}` | `{hashlib.sha256(f.read_bytes()).hexdigest()}` |" for f in sorted(A.glob("CH0*/rtl/*.sv"))]
isi = ["# Ringkasan bukti", "", f"Dibuat `tools/ringkas.py`, {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC.", "",
       f"**{total - buruk}/{total} latihan RTL lulus, {mutan} mutan diuji.** Kolom SVA: uji temporal atau invariant di simulator kedua (Verilator).", "",
       "| Latihan | Hasil | Pemeriksaan | Mutan tertangkap | SVA | Bukti |", "|---|---|---|---|---|---|", *b, "", "## SHA-256 RTL", "", "| Berkas | Hash |", "|---|---|", *h, ""]
pathlib.Path("evidence/RINGKASAN.md").write_text("\n".join(isi), encoding="utf-8", newline="\n")
print(f"{total - buruk}/{total} latihan lulus, {mutan} mutan -> evidence/RINGKASAN.md")
sys.exit(bool(buruk))
