#!/usr/bin/env python3
"""Gate Hari 3: satu program, tiga organisasi inti, satu jejak arsitektur. Hazard sengaja dijalankan terpisah.

  A. Program bebas hazard yang sama masuk ke inti single-cycle, multi-cycle, dan pipeline. Jejak commit dari RTL dibandingkan baris demi baris.
  B. Pembandingnya sendiri diuji: satu nilai di jejak pipeline diubah, harus ditemukan di baris itu.
  C. ISA14-004 dan ISA14-005: program yang melanggar profil dijalankan di pipeline Bab 14 supaya kerusakannya terlihat. Ini bukan cacat RTL,
     tetapi batas cakupan yang diserahkan ke Bab 15 dan 16.
Pakai: python3 tools/gate_hari3.py      (sesudah regresi CH11, CH13, CH14, karena memakai hasil kompilasinya)
"""
import csv, os, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

AKAR = pathlib.Path(__file__).resolve().parent.parent
os.chdir(AKAR); sys.path[:0] = [str(AKAR / f"CH{n}/model") for n in (14, 13, 11)]
import arsitektur as ar, jadwal_pl as pl, jadwal_mc as mc

D, E = "build/GATE3", "evidence/hari3"
for d in (D, E): os.makedirs(d, exist_ok=True)
SIM = dict(single="build/CH11/RTL11-005/bersih.vvp", multi="build/CH13/RTL13-005/bersih.vvp", pipeline="build/CH14/RTL14-005/bersih.vvp")
LOG, GAGAL = [], []


def catat(*s):
    for x in s: LOG.append(x); print(x)


def cek(ok, n):
    GAGAL.extend([] if ok else [n]); catat(f"  [{'OK   ' if ok else 'SALAH'}] {n}")


def jalan(sim, prog, *arg):
    c = ["vvp", "-n", sim, "+id=GATE3", f"+prog={prog}", *arg]
    r = subprocess.run(c, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return " ".join(c), r.stdout, r.returncode


def baca(f):
    d = {}
    for b in csv.DictReader(open(f)): d.setdefault(b.pop("program"), []).append([v for k, v in b.items() if k != "cycle"])
    return d


def banding(a, b, kolom):
    """Divergensi pertama antara dua jejak, atau None. b (pipeline) berhenti di akhir program, jadi a boleh lebih panjang."""
    for i, y in enumerate(b):
        x = a[i] if i < len(a) else None
        if x != y: return i, next((k for k, p, q in zip(kolom, x or [""] * 99, y) if p != q), "jumlah"), x, y
    return None


def bagian_a():
    P = [ar.Program(p.nama, p.asm, p.x, p.m) for p in pl.TERARAH] + [pl.acak_bebas(40000 + i, salah=i % 4 == 0, akhir_belok=i % 3 == 0) for i in range(300)]
    for p in P: assert not pl.periksa_profil(p), p.nama
    for k, b, j in (("single", None, None), ("multi", mc.baris_fase, None), ("pipeline", 1, 1)):
        with open(f"{D}/{k}.txt", "w", newline="\n") as f:
            for p in P: ar.tulis(f, p, baris=pl.baris_jadwal(p, None) if b == 1 else b and b(p), jejak=pl.jejak_lurus(p) if j else None)
    with ThreadPoolExecutor(3) as t: h = dict(zip(SIM, t.map(lambda k: jalan(SIM[k], f"{D}/{k}.txt", f"+jejak={D}/{k}.csv"), SIM)))
    catat("== A. PROGRAM YANG SAMA DI TIGA INTI ==")
    for k, (c, o, rc) in h.items(): catat(f"$ {c}", o.strip()); cek(rc == 0, f"inti {k} cocok dengan model arsitektur")
    J = {k: baca(f"{D}/{k}.csv") for k in SIM}; kolom = ar.KOLOM[1:]; baris, total, beda = [], [0, 0, 0, 0], []
    for p in P:
        jl, _ = pl.jejak_lurus(p); n = len(jl)
        s, m, q = (J[k][p.nama] for k in SIM)
        for lain, n_ in ((s, "single"), (m, "multi")):
            d = banding(lain, q, kolom)
            if d or len(q) != n: beda.append((p.nama, n_, d))
        sc, sm = n, sum(len(mc.fase(x)) for x in jl)
        sp = len(pl.jadwal(len(p.asm), None, n - 1 if jl[-1]["status"] != ar.SUPPORTED else None))
        henti = jl[-1]["status"] != ar.SUPPORTED
        if not henti: total = [a + b for a, b in zip(total, (n, sc, sm, sp))]
        baris.append([p.nama, n, sc, sm, sp, "-" if henti else f"{sm / n:.2f}", "-" if henti else f"{sp / n:.2f}", jl[-1]["status"], "sama" if not any(b[0] == p.nama for b in beda) else "BEDA"])
    with open(f"{E}/GATE3_tiga_inti.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["program", "instruksi", "siklus_single", "siklus_multi", "siklus_pipeline", "CPI_multi", "CPI_pipeline", "status_akhir", "jejak_tiga_inti"]); w.writerows(baris)
    cek(not beda, f"jejak commit tiga inti sama: {len(P)} program, {sum(b[1] for b in baris)} instruksi" + (f"; beda {beda[:2]}" if beda else ""))
    n, sc, sm, sp = total
    catat(f"  Program tanpa instruksi ditolak: {n} instruksi. Siklus single {sc} (CPI 1.00), multi {sm} (CPI {sm / n:.2f}), pipeline {sp} (CPI {sp / n:.2f} termasuk isi dan kuras)")
    catat("  Angka siklus bukan waktu. Periode clock ketiga inti belum diukur, jadi tidak ada klaim mana yang lebih cepat.")
    return J, kolom


def bagian_b(J, kolom):
    catat("", "== B. PEMBANDING HARUS PEKA =="); q = [r[:] for r in J["pipeline"]["campur"]]
    q[3][kolom.index("rd")] = "10" if q[3][kolom.index("rd")] != "10" else "11"; q[5][kolom.index("rd_data")] = "deadbeef"
    d = banding(J["single"]["campur"], q, kolom)
    cek(bool(d) and d[0] == 3 and d[1] == "rd", f"dua nilai dirusak (baris 3 dan 5), yang dilaporkan hanya baris 3: {d and d[:2]}")


def lurus_langgar(p):
    """Jejak benar menurut ISA (mengikuti belokan), sedangkan jadwal pipeline tetap mengambil instruksi berurutan."""
    j, k = p.jalankan(0)
    return [h for h in j if h["status"] == ar.SUPPORTED], k


def hazard(p, ke, harap, arti):
    f = f"{D}/{p.nama}.txt"; v = pl.periksa_profil(p)
    with open(f, "w", newline="\n") as g: ar.tulis(g, p, baris=lambda j, k: pl.baris_jadwal(p, None)([dict(status=ar.SUPPORTED)], None), jejak=lurus_langgar(p))
    c, o, rc = jalan(SIM["pipeline"], f, f"+pipa={E}/{p.nama}_pipa.csv")
    b = next((x for x in o.splitlines() if x.startswith(("FAIL", "PASS"))), o[-200:])
    with open(ke, "a", newline="\n") as g:
        g.write(f"\nprogram {p.nama}: {'; '.join(t for t, _ in p.asm)}\npemeriksa profil: {v[0] if v else 'bebas hazard'}\n$ {c}\n{b}\narti: {arti}\n")
    catat(f"  {p.nama}: profil {v[0][0] + ' -> ' + v[0][4] if v else 'bebas hazard'}", f"    {b}"); cek(bool(re.search(harap, b)) and bool(v) == ("PASS" not in harap), f"{p.nama}: {arti}")


def bagian_c():
    catat("", "== C. MELANGGAR PROFIL DENGAN SENGAJA ==")
    F4, F5 = "evidence/chapter14/ISA14-004_RAW.log", "evidence/chapter14/ISA14-005_BRANCH.log"
    for f, t in ((F4, "ISA14-004: RAW sengaja. FAIL di sini diharapkan: di luar cakupan Bab 14, pemiliknya Bab 15."), (F5, "ISA14-005: branch diambil dengan instruksi muda di belakangnya. FAIL di sini diharapkan, pemiliknya Bab 16.")): open(f, "w", newline="\n").write(t + "\n")
    for d in (1, 2, 3, 4):
        isi = "; ".join(["addi x5, x0, 9", *[f"addi x{10 + i}, x1, {i}" for i in range(d - 1)], "add x6, x5, x5"])
        p = ar.Program(f"raw-jarak-{d}", isi, {**pl.Z, 5: 1000})
        hazard(p, F4, "^PASS" if d == 4 else r"field=rd_data expected=00000012 actual=000007d0", "jarak 4 sudah aman, x5 baru sudah ada di register file" if d == 4 else "konsumen membaca x5 lama: 1000 + 1000 = 2000, seharusnya 18")
    hazard(pl.LOAD_USE, F4, "field=rd_data", "konsumen membaca x5 sebelum load selesai")
    hazard(pl.PORT, F4, "program=store-lalu-load", "store di WB dan load di MEM berebut satu port memori")
    hazard(pl.BELOK, F5, r"baris=1 .*field=pc expected=00000010 actual=00000004", "instruksi di jalur salah ikut commit karena belum ada flush")


if __name__ == "__main__":
    bagian_b(*bagian_a()); bagian_c()
    catat("", f"{'FAIL' if GAGAL else 'PASS'} GATE3: {len([x for x in LOG if '[OK' in x])} pemeriksaan, {len(GAGAL)} gagal {GAGAL or ''}")
    open(f"{E}/GATE3.log", "w", newline="\n").write("\n".join(LOG) + "\n"); sys.exit(bool(GAGAL))
