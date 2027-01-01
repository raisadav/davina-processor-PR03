#!/usr/bin/env python3
"""Latihan ISA Bab 11-14: program yang sama diperiksa dua alat luar.

  1. GNU as/objdump : kata mesin harus sama dengan hasil rakit() kita
  2. Spike          : PC, rd, nilai, dan alamat memori tiap instruksi harus sama dengan CH11/model/arsitektur.py

GNU dan Spike hanya pembanding. Sumber kebenarannya tetap spesifikasi RV32I dan HDS.
Spike memuat kode di 0x80000000, jadi model dijalankan dengan PC awal yang sama. Isi awal register dan memori dipasang oleh prolog.
Pakai: python3 tools/isa_hari3.py     hasil: evidence/chapterNN/ISAn_GNU_SPIKE.{log,csv}
"""
import csv, os, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

A_ = pathlib.Path(__file__).resolve().parent.parent
os.chdir(A_); sys.path[:0] = [str(A_ / f"CH{n}/model") for n in (14, 13, 11)]
import arsitektur as ar, jadwal_pl as pl

B, D, DASAR = "riscv64-unknown-elf-", "build/ISA3", 0x80000000
os.makedirs(D, exist_ok=True)
B2 = ar.Program("B-di-0x2040", ar.B_.teks.replace("addi x1, x0, 0x40", "lui x1, 2; addi x1, x1, 0x40"))     # alamat 0x40 dipakai modul debug Spike
URUT = ar.Program("demo-urut-di-0x2100", ar.DEMO.teks.replace("addi x10, x0, 0x100", "lui x10, 2; addi x10, x10, 0x100"))
AWAL13 = {5: 7, 6: 0xA1B2C3D4, 7: 0x2000, 8: 0x80000000, 9: 3}
ISA13 = [ar.Program("ISA13-001-add", "add x10, x5, x9", AWAL13), ar.Program("ISA13-002-load", "sw x6, 0(x7); lb x10, 0(x7); lw x0, 0(x7)", AWAL13), ar.Program("ISA13-003-store", "sw x6, 4(x7); sh x6, 10(x7); sb x6, 13(x7); lw x11, 4(x7); lw x12, 8(x7); lw x13, 12(x7)", AWAL13),
         ar.Program("ISA13-004-branch", "blt x8, x9, kena; addi x10, x0, 1; kena: bltu x8, x9, .+8; addi x11, x0, 2", AWAL13)]
ISA14 = [pl.EMAS, pl.DELAPAN, pl.MUAT, pl.SIMPAN, pl.CAMPUR, pl.DUAPULUH, pl.JEDA, pl.RAW]
DAFTAR = {11: [ar.A, B2, ar.C, URUT, *[ar.acak_program(s) for s in ar.LIMA_SEED]], 13: ISA13, 14: [*ISA14, *[pl.acak_bebas(s) for s in pl.LIMA]]}


def sh(c): return subprocess.run(c, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def periksa(n, p):
    """Satu program: rakit dengan GNU, jalankan di Spike, bandingkan keduanya dengan model."""
    f, log = f"{D}/{n}_{p.nama}", []
    isi = ["  .option norvc", "  .globl _start", "_start:"]
    for a, v in p.m.items(): isi += [f"  li x1, {a}", f"  li x2, {v}", "  sw x2, 0(x1)"]
    isi += [f"  li x{i}, {p.x.get(i, 0) % ar.M}" for i in range(1, 32)] + ["mulai:"] + ["  " + b.strip() for b in re.split(r"[\n;]", p.teks) if b.split("#")[0].strip()] + ["selesai:", "  ebreak"]
    pathlib.Path(f + ".s").write_text("\n".join(isi) + "\n", newline="\n")
    r = sh(f"{B}as -march=rv32i -mabi=ilp32 -o {f}.o {f}.s && {B}ld -m elf32lriscv -n -Ttext={DASAR:#x} -e _start -o {f}.elf {f}.o && {B}nm {f}.elf && {B}objdump -d -M no-aliases,numeric {f}.elf")
    alamat = {b: int(a, 16) for a, b in re.findall(r"^([0-9a-f]{8}) \w (\w+)$", r.stdout, re.M)}
    if r.returncode or "mulai" not in alamat: return [f"GAGAL RAKIT {p.nama}", r.stdout[-600:]], [], 1
    gnu = [int(w, 16) for a, w in re.findall(r"^([0-9a-f]{8}):\t([0-9a-f]{8})", r.stdout, re.M) if alamat["mulai"] <= int(a, 16) < alamat["selesai"]]
    beda_kata = [(t, f"{w:08x}", f"{g:08x}") for (t, w), g in zip(p.asm, gnu) if w != g] + ([("jumlah kata", len(p.asm), len(gnu))] if len(gnu) != len(p.asm) else [])
    q = ar.Program(p.nama, p.asm, p.x, p.m, pc0=alamat["mulai"])
    jejak = [h for h in q.jalankan(0)[0] if h["status"] == ar.SUPPORTED]
    sh(f"timeout 2 spike --isa=rv32i --priv=m -m0x2000:0x1000,{DASAR:#x}:0x10000 -l --log-commits --log={f}.spike {f}.elf")
    commit = []
    with open(f"{f}.spike") as s:
        for b, _ in zip(s, range(6000)):                                 # sesudah EBREAK tanpa handler Spike berputar; bagian awal cukup
            m = re.match(r"core\s+0: 3 0x([0-9a-f]{8}) \(0x([0-9a-f]{8})\)(.*)", b)
            if m and int(m[1], 16) >= alamat["mulai"]:
                g, e = re.search(r" x(\d+)\s+0x([0-9a-f]{8})", m[3]), re.search(r"mem 0x([0-9a-f]{8})", m[3])
                commit.append((int(m[1], 16), int(m[2], 16), int(g[1]) if g else 0, int(g[2], 16) if g else 0, int(e[1], 16) if e else None))
                if len(commit) == len(jejak): break
    os.remove(f"{f}.spike")
    kita = [(h["pc"], h["w"], h["rd"], h["data"], h.get("ea") if h["jenis"] in ("LOAD", "STORE") else None) for h in jejak]
    beda = [(i, k, c) for i, (k, c) in enumerate(zip(kita, commit)) if k != c] + ([("jumlah", len(kita), len(commit))] if len(kita) != len(commit) else [])
    teks = {w: t for t, w in p.asm}; baris = []
    for k, c in zip(kita, commit):
        baris.append([p.nama, f"{k[0]:08x}", f"{k[1]:08x}", teks.get(k[1], ""), k[2], f"{k[3]:08x}", f"{c[3]:08x}", "" if k[4] is None else f"{k[4]:08x}", k == c])
    ok = not beda and not beda_kata
    log.append(f"{'PASS' if ok else 'FAIL'} ISA{n} {p.nama}: {len(gnu)} kata mesin sama dengan GNU, {len(jejak)} instruksi sama dengan Spike" + ("" if ok else f"; beda kata {beda_kata[:2]}, beda langkah {beda[:2]}"))
    return log, baris, int(not ok)


if __name__ == "__main__":
    versi = [sh("spike --help 2>&1 | head -1").stdout.strip(), sh(f"{B}as --version | head -1").stdout.strip()]
    buruk = 0
    with ThreadPoolExecutor(6) as t: semua = {n: list(t.map(lambda p, n=n: periksa(n, p), P)) for n, P in DAFTAR.items()}
    for n, hasil in semua.items():
        e = f"evidence/chapter{n}/ISA{n}_GNU_SPIKE"; log = versi + [b for l, _, _ in hasil for b in l]; buruk += sum(g for *_, g in hasil)
        with open(e + ".csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n"); w.writerow(["program", "pc", "kata", "assembly", "rd", "nilai_model", "nilai_spike", "alamat_memori", "sama"]); w.writerows(b for _, bb, _ in hasil for b in bb)
        ringkas = f"{'FAIL' if sum(g for *_, g in hasil) else 'PASS'} ISA{n}: {len(hasil)} program, {sum(len(b) for _, b, _ in hasil)} instruksi dibandingkan dengan Spike"
        open(e + ".log", "w", newline="\n").write("\n".join(log + [ringkas]) + "\n"); print("\n".join([x for x in log if "FAIL" in x or "GAGAL" in x] + [ringkas]))
    sys.exit(bool(buruk))
