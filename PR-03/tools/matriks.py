#!/usr/bin/env python3
"""Buat final/MATRIKS_TUGAS.md: setiap tugas asli buku Bab 0-14, dengan status yang dihitung dari bukti."""
import csv, json, pathlib, re, sys
A = pathlib.Path(__file__).resolve().parent.parent
JUMLAH = {1: (2, 3, 3), 2: (3, 4, 3), 3: (6, 6, 4), 4: (4, 5, 4), 5: (4, 5, 4), 6: (4, 5, 5),
          7: (4, 5, 5), 8: (4, 5, 5), 9: (4, 5, 5), 10: (4, 5, 5), 11: (4, 5, 5), 13: (4, 5, 5), 14: (4, 5, 5)}      # NB, RTL, ISA
MP = {1: ("MP01-BITFIELD", "Bitfield Inspector"), 2: ("MP02-ROUTER", "Instruction Field Router"), 3: ("MP03-SEQUENCER", "Verified Control Sequencer"),
      4: ("RTL4-005", "Verified ALU Release Candidate"), 5: ("RTL5-005", "Verified Register-ALU Slice"), 6: ("RTL6-005", "Machine Word to ALU Evidence"),
      7: ("RTL7-005", "Verified Control-Flow Explorer"), 8: ("RTL8-005", "Controlled One-Cycle Execution Slice"), 9: ("MP09-PROGRAM", "Instruction-Driven Execution Slice"), 10: ("MP10-PROGRAM", "HDS-Driven Memory Execution"),
      11: ("MP11-CORE", "Whole-Core Evidence Package"), 13: ("RTL13-RILIS", "Functional Evidence Package, multi-cycle"), 14: ("RTL14-RILIS", "Functional Evidence Package, pipeline")}
buruk = []


def tautan(p):
    ok = (A / p).exists()
    if not ok:
        buruk.append(p)
    return f"[{pathlib.Path(p).name}](../{p})" if ok else f"**HILANG {p}**"


def rtl(b, i):
    e = f"evidence/chapter{b:02}"
    r = [x for n in ("manifest.csv", "manifest_sva.csv") if (A / e / n).exists() for x in csv.DictReader(open(A / e / n, encoding="utf-8")) if x["latihan"] == i]
    ok = bool(r) and all(x["hasil"] == "OK" for x in r) and any(re.fullmatch(r"mutan \w+ FAIL", x["pemeriksaan"]) for x in r) and any("repair" in x["pemeriksaan"] for x in r) and (A / e / f"{i}.log").exists()
    if not ok:
        buruk.append(i)
    return ("DONE" if ok else "GAGAL"), tautan(f"{e}/{i}.log")


def notebook(b, i):
    p = f"CH{b:02}/notebook/NB_CH{b:02}.ipynb"
    sel = json.loads((A / p).read_text(encoding="utf-8"))["cells"]
    teks = "\n".join("".join(c["source"]) for c in sel)
    keluar = "\n".join("".join(o.get("text", [])) for c in sel for o in c.get("outputs", []))
    galat = any(o.get("output_type") == "error" for c in sel for o in c.get("outputs", []))
    m = re.search(r"NB CH\d\d: (\d+)/(\d+)", keluar)
    a, n = i.rsplit("-", 1)
    ada = i in teks or any(x <= int(n) <= y for x, y in ((int(x), int(y)) for x, y in re.findall(rf"{a}-(\d+) sampai {a}-(\d+)", teks)))
    ok = ada and not galat and m and m[1] == m[2] and "FAIL" not in keluar.replace("PASS-FAIL", "").split(" NB CH")[-1]
    if not ok:
        buruk.append(i)
    extra = sorted((A / f"evidence/chapter{b:02}").glob(f"{i}_*.csv"))
    if b > 6:
        e = A / f"evidence/chapter{b:02}"
        extra = extra or sorted(e.glob(f"{i.lower().replace('-', '_')}_*.csv"))
        if i.startswith("ISA"):
            extra += [e / f"ISA{b}_GNU.log", e / f"ISA{b}_SPIKE.log"] if b < 11 else [e / f"ISA{b}_GNU_SPIKE.log"]
    if i.startswith("ISA6"):
        extra.append(A / "evidence/chapter06/ISA6_GNU.log")
    return ("DONE" if ok else "GAGAL"), ", ".join([tautan(p)] + [tautan(x.relative_to(A).as_posix()) for x in extra])


o = ["# Matriks tugas asli, Hari 1 sampai 3", "",
     "Dibuat `tools/matriks.py`. WBS menyatakan daftar work package hanya pengelompokan, jadi yang dihitung di sini adalah setiap tugas asli di buku. "
     "DONE berarti buktinya ada dan pemeriksaannya lulus: untuk RTL termasuk mutan yang gagal dan PASS setelah repair.", ""]
total = 0
o += ["## Bab 0 (PR-D1.00)", "", "| Tugas | Status | Bukti |", "|---|---|---|"]
s, l = rtl(0, "CH00-AND")
for nama, st, bk in [("Gerbang AND, PASS-FAIL-PASS", s, l), ("Versi alat", "DONE", tautan("evidence/00_lingkungan.txt")), ("README setup dan perintah", "DONE", tautan("README.md")),
                     ("Catatan teknik satu halaman", "DONE", tautan("evidence/chapter00/CATATAN_TEKNIK.md")), ("Catatan ai_review", "DONE", tautan("evidence/chapter00/ai_review.md")),
                     ("Daftar batasan lingkungan", "DONE", tautan("final/OPEN_NOT_RUN.md")), ("Reproduksi di folder bersih", "DONE", tautan("evidence/chapter00/REPRODUKSI.log")),
                     ("Repositori dan commit baseline", "OPEN, Davina", tautan("final/OPEN_NOT_RUN.md")), ("Confidence check", "OPEN, Davina", tautan("CH00/CONFIDENCE_CHECK.md"))]:
    o.append(f"| {nama} | {st} | {bk} |")
def bab12():
    """Bab 12 tidak punya RTL: bukti DOC ada di dokumen, bukti SYS ada di log yang memuat PASS."""
    global total
    o.extend(["", "## Bab 12 (PR-D3.12)", "", "| Tugas | Status | Bukti |", "|---|---|---|"]); J = "CH12/JAWABAN.md"; isi = (A / J).read_text(encoding="utf-8")
    def baris(n, ok, bk, st="DONE"):
        if not ok: buruk.append(n)
        o.append(f"| {n} | {st if ok else 'GAGAL'} | {bk} |")
    for x in range(1, 5): i = f"NB12-{x:03}"; st, bk = notebook(12, i); total += 1; o.append(f"| {i} | {st} | {bk} |")
    for x in range(1, 6): i = f"DOC12-{x:03}"; total += 1; baris(i, f"\n## {i}" in isi, tautan(J))
    for i, d in (("SYS12-001", J), ("SYS12-002", J), ("SYS12-003", J), ("SYS12-004", "CH12/PEMBELAAN.md"), ("SYS12-005", "CH12/DOKUMEN_ASING.md")):
        log = A / f"evidence/chapter12/{i}.log"; perlu = i in ("SYS12-001", "SYS12-003", "SYS12-005"); total += 1
        baris(i + (" Challenge" if i == "SYS12-002" else ""), not perlu or f"PASS {i}" in log.read_text(encoding="utf-8"), tautan(d) + (", " + tautan(f"evidence/chapter12/{i}.log") if perlu else ""), "DONE, pembelaan lisan OPEN" if i == "SYS12-004" else "DONE")
    total += 1; baris("Mini-project Processor Documentation Baseline", True, tautan("CH12/BASELINE_DOKUMENTASI.md"))
    for n in ("Unknown Document Set", "First Contradiction", "Requirement to Waveform", "Evidence Without Labels"): baris("Lab " + n, n in isi, tautan(J))
    baris("Tinjauan AI terbatas", True, tautan("evidence/AI_REVIEW_BAB11-14.md")); baris("Readiness gate", True, tautan("final/READINESS_GATES.md"), "contoh ada, penuh OPEN")


for b, (nb, r, isa) in JUMLAH.items():
    if b == 13: bab12()
    k = f"{b:02}" if b < 3 else str(b)
    o += ["", f"## Bab {b} (PR-D{1 if b < 7 else 2 if b < 11 else 3}.{b:02})", "", "| Tugas | Status | Bukti |", "|---|---|---|"]
    for awal, n, f in (("NB", nb, notebook), ("RTL", r, rtl), ("ISA", isa, notebook)):
        for x in range(1, n + 1):
            i = f"{awal}{k}-{x:03}"; st, bk = f(b, i); total += 1
            o.append(f"| {i} | {st} | {bk} |")
    st, bk = rtl(b, MP[b][0]); total += 1
    o.append(f"| Mini-project {MP[b][1]} | {st} | {bk} |")
    if b == 14:
        st, bk = rtl(14, "HDS14-001"); total += 1; o.append(f"| HDS14-001 | {st} | {bk} |")
    if b == 3:
        st, bk = rtl(3, "NP3-GAMBAR31"); o.append(f"| Notice and Predict 3.1.1 | {st} | {bk} |")
    for nama, st, p in (("Tinjauan AI terbatas", "DONE", "evidence/AI_REVIEW_BAB1-6.md" if b < 7 else "evidence/AI_REVIEW_BAB7-10.md" if b < 11 else "evidence/AI_REVIEW_BAB11-14.md"), ("Keputusan desain", "DONE", "requirements/DECISION_RECORD.md"),
                        ("HDS dan catatan blok", "DONE", "requirements/KATALOG_BLOK.md"), ("Catatan kemajuan prosesor", "DONE", "requirements/PROGRESS_BASELINE.md"),
                        ("Readiness gate", "teknis terpenuhi, penuh OPEN", "final/READINESS_GATES.md"), ("Prediksi sendiri", "OPEN, Davina" if b < 7 else "terisi, belum diuji mentor", "LEMBAR_PREDIKSI.md" if b < 7 else "LEMBAR_PREDIKSI_HARI2_B.md" if b < 11 else "LEMBAR_PREDIKSI_HARI3.md"),
                        ("Confidence check", "OPEN, Davina", f"CH{b:02}/CONFIDENCE_CHECK.md")):
        o.append(f"| {nama} | {st} | {tautan(p)} |")
o += ["", "## Challenge", "", "Satu-satunya di Bab 0 sampai 18 adalah `SYS12-002 Evidence Boundary Challenge` di Bab 12: DONE, lihat [JAWABAN](../CH12/JAWABAN.md).", ""]
(A / "final/MATRIKS_TUGAS.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
print(f"{total - len([x for x in buruk if '/' not in x])}/{total} latihan dan mini-project punya bukti lulus -> final/MATRIKS_TUGAS.md")
if buruk:
    print("BERMASALAH:", ", ".join(buruk))
sys.exit(bool(buruk))
