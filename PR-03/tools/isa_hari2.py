#!/usr/bin/env python3
"""Latihan ISA Bab 7-10: prediksi sendiri dulu, lalu dibandingkan dengan dua alat.

  1. GNU as/objdump : kata mesin (encoding)
  2. Spike          : perilaku program per instruksi (PC, rd, alamat memori), dibandingkan dengan model Python kita

Spike dan GNU adalah alat pemeriksa, bukan sumber kebenaran; sumbernya spesifikasi RV32I.
Pakai: python3 tools/isa_hari2.py     hasil: evidence/chapterNN/ISAn_GNU.{log,csv} dan ISAn_SPIKE.{log,csv}
"""
import csv, os, pathlib, random, re, subprocess, sys

A = pathlib.Path(__file__).resolve().parent.parent
os.chdir(A); sys.path[:0] = [str(A / f"CH{n:02d}/model") for n in (10, 9, 8, 7, 6, 5, 4)]
from memori_model import *

B, D, DASAR = "riscv64-unknown-elf-", "build/ISA2", 0x80000000
os.makedirs(D, exist_ok=True)
addi = lambda d, a, v: (f"addi x{d}, x{a}, {v}", enc_i(v, d, a))
PROG = {
    7: ("alur kontrol", [addi(5, 0, 3), addi(7, 0, 0), addi(7, 7, 1), addi(5, 5, -1), ("bne x5, x0, .-8", enc_b(-8, 5, 0, 1)),
        addi(8, 0, -1), addi(9, 0, 1), ("blt x8, x9, .+8", enc_b(8, 8, 9, 4)), addi(10, 0, 1), ("bltu x8, x9, .+8", enc_b(8, 8, 9, 6)), addi(11, 0, 1),
        ("jal x1, .+12", enc_j(12, 1)), addi(12, 0, 1), addi(12, 0, 2), ("auipc x13, 0", enc_u(0, 13, AUIPC)), addi(13, 13, 21), ("jalr x1, 0(x13)", enc_i(0, 1, 13, 0, JALR)), addi(14, 0, 1), addi(14, 0, 2),
        addi(15, 1, 0), ("jal x1, .+6", enc_j(6, 1))]),
    8: ("rute datapath", [addi(5, 0, 7), addi(12, 0, 11), ("add x7, x5, x12", enc_r("ADD", 7, 5, 12)), addi(7, 5, 12), ("lui x10, 0x12345", enc_u(0x12345000, 10)), ("auipc x10, 0x12345", enc_u(0x12345000, 10, AUIPC)),
        ("jal x1, .+8", enc_j(8, 1)), addi(9, 0, 1), ("beq x5, x12, .+8", enc_b(8, 5, 12)), addi(12, 0, 7), ("beq x5, x12, .+8", enc_b(8, 5, 12)), addi(9, 0, 2), ("add x5, x5, x12", enc_r("ADD", 5, 5, 12))]),
    9: ("mini-project Bab 9", [*PROGRAM[:-1]]),
    10: ("mini-project Bab 10", [*PROGRAM_MEM]),
}
CONTOH2 = {
    7: [("ISA7-001", "bne x5, x0, .-8", enc_b(-8, 5, 0, 1)), ("ISA7-002", "blt x8, x9, .+8", enc_b(8, 8, 9, 4)), ("ISA7-002", "bltu x8, x9, .+8", enc_b(8, 8, 9, 6)), ("ISA7-003", "jal x1, .+2048", enc_j(2048, 1)),
        ("ISA7-004", "jalr x1, 4(x10)", enc_i(4, 1, 10, 0, JALR)), ("ISA7-005", "jal x1, .+6", enc_j(6, 1))],
    8: [("ISA8-001", "add x7, x5, x12", enc_r("ADD", 7, 5, 12)), ("ISA8-001", "addi x7, x5, 12", enc_i(12, 7, 5)), ("ISA8-002", "lui x10, 0x12345", enc_u(0x12345000, 10)), ("ISA8-002", "auipc x10, 0x12345", enc_u(0x12345000, 10, AUIPC)),
        ("ISA8-003", "jal x1, .+64", enc_j(64, 1)), ("ISA8-004", "beq x5, x12, .+16", enc_b(16, 5, 12)), ("ISA8-005", "lw x10, 12(x5)", enc_i(12, 10, 5, 2, LOAD)), ("ISA8-005", "sw x12, 16(x5)", enc_s(16, 5, 12))],
    9: [("ISA9-001", "add x7, x5, x12", enc_r("ADD", 7, 5, 12)), ("ISA9-001", "addi x7, x5, 12", enc_i(12, 7, 5)), ("ISA9-002", "lui x10, 0x12345", enc_u(0x12345000, 10)), ("ISA9-002", "auipc x10, 0x12345", enc_u(0x12345000, 10, AUIPC)),
        ("ISA9-003", "jal x1, .+64", enc_j(64, 1)), ("ISA9-003", "jalr x1, 8(x5)", enc_i(8, 1, 5, 0, JALR)), ("ISA9-004", "beq x5, x12, .+44", enc_b(44, 5, 12)), ("ISA9-005", "lw x10, 12(x5)", enc_i(12, 10, 5, 2, LOAD))],
    10: [("ISA10-001", "lb x10, 0(x5)", l("LB", 10, 0, 5)), ("ISA10-001", "lbu x11, 0(x5)", l("LBU", 11, 0, 5)), ("ISA10-002", "lh x10, 2(x5)", l("LH", 10, 2, 5)), ("ISA10-002", "lhu x11, 2(x5)", l("LHU", 11, 2, 5)),
         *[("ISA10-003", f"sb x6, {o}(x5)", s("SB", 6, o, 5)) for o in range(4)], ("ISA10-004", "lh x10, 0(x5)", l("LH", 10, 0, 5)), ("ISA10-004", "lw x10, 0(x5)", l("LW", 10, 0, 5)), ("ISA10-004", "sw x6, 0(x5)", s("SW", 6, 0, 5)), ("ISA10-005", "lw x0, 0(x5)", l("LW", 0, 0, 5))],
}


def acak_bab(n, r):
    x = lambda: r.randrange(32); im = lambda: r.randrange(-2048, 2048)
    for _ in range(150):
        d, a, b, v = x(), x(), x(), im()
        if n == 7:
            f3 = r.choice(list(CABANG)); o = r.randrange(-4096, 4096, 4); yield f"{CABANG[f3][0].lower()} x{a}, x{b}, .{o:+d}", enc_b(o, a, b, f3)
            o = r.randrange(-2 ** 20, 2 ** 20, 4); yield f"jal x{d}, .{o:+d}", enc_j(o, d)
            yield f"jalr x{d}, {v}(x{a})", enc_i(v, d, a, 0, JALR)
        elif n in (8, 9):
            k = r.choice(list(KODE_R)); yield f"{k.lower()} x{d}, x{a}, x{b}", enc_r(k, d, a, b)
            k = r.choice(list(F3I)); yield f"{k} x{d}, x{a}, {v}", enc_i(v, d, a, F3I[k])
            k, f3, t = r.choice([("slli", 1, 0), ("srli", 5, 0), ("srai", 5, 0x400)]); yield f"{k} x{d}, x{a}, {b}", enc_i(b + t, d, a, f3)
            u = r.randrange(2 ** 20); yield f"auipc x{d}, {u:#x}", enc_u(u * 4096, d, AUIPC)
        else:
            k = r.choice(["LB", "LH", "LW", "LBU", "LHU"]); yield f"{k.lower()} x{d}, {v}(x{a})", l(k, d, v, a)
            k = r.choice(["SB", "SH", "SW"]); yield f"{k.lower()} x{b}, {v}(x{a})", s(k, b, v, a)


def jalan(c, log):
    p = subprocess.run(c, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.append(f"$ {c}\n{p.stdout.rstrip()}")
    return p.returncode, p.stdout


def gnu(n):
    log, r = [], random.Random(7000 + n)
    uji = CONTOH2[n] + [(f"program {PROG[n][0]}", a, w) for a, w in PROG[n][1]] + [("acak", a, w) for a, w in acak_bab(n, r)]
    open(f"{D}/isa{n}.s", "w", newline="\n").write(".option norelax\n.text\n" + "".join(f"  {a}\n" for _, a, _ in uji))
    jalan(B + "as --version | head -1", log)
    rc, _ = jalan(f"{B}as -march=rv32i -mabi=ilp32 {D}/isa{n}.s -o {D}/isa{n}.o && {B}objcopy -O binary -j .text {D}/isa{n}.o {D}/isa{n}.bin", log)
    jalan(f"{B}objdump -d -M no-aliases,numeric {D}/isa{n}.o | sed -n '8,{7 + len(CONTOH2[n])}p'", log)
    d = open(f"{D}/isa{n}.bin", "rb").read(); kata = [int.from_bytes(d[i:i + 4], "little") for i in range(0, len(d), 4)]
    beda = [(a, f"{p:08x}", f"{k:08x}") for (_, a, p), k in zip(uji, kata) if p != k]
    ok = rc == 0 and not beda and len(kata) == len(uji)
    log.append(f"{'PASS' if ok else 'FAIL'} ISA{n} encoding: {len(uji)} prediksi, {len(kata)} kata GNU, {len(beda)} beda {beda[:4]}")
    e = f"evidence/chapter{n:02d}/ISA{n}_GNU"
    with open(e + ".csv", "w", newline="") as f:
        c = csv.writer(f, lineterminator="\n"); c.writerow(["id", "assembly", "prediksi", "gnu", "opcode", "rd", "funct3", "rs1", "rs2", "funct7", "sama"])
        c.writerows([i, a, f"{p:08x}", f"{k:08x}", *fields(p).values(), p == k] for (i, a, p), k in zip(uji, kata))
    open(e + ".log", "w", newline="\n").write("\n".join(log) + "\n"); print(log[-1])
    return ok


def spike(n):
    """Program yang sama di model kita dan di Spike, mulai dari 0x80000000. Berhenti pada instruksi yang tidak boleh commit di EduRV-32."""
    log, (judul, prog) = [], PROG[n]
    kita = []
    for teks, h, _ in jalankan_memori(prog, DASAR):
        kita.append(dict(teks=teks, pc=h["pc"], w=h["w"], rd=h["rd"] if h["tulis"] else 0, nilai=h["wb"] if h["tulis"] else 0, ea=h["alu"] if h["baca"] or h["tulis_mem"] else None, commit=h["commit"], next=h["next"], tolak=h["tolak"], mis=h["misaligned"]))
    open(f"{D}/p{n}.s", "w", newline="\n").write(".option norelax\n.text\n.globl _start\n_start:\n" + "".join(f"  {a}\n" for a, _ in prog) +
                                               "  lui x31, %hi(tohost)\n  addi x30, x0, 1\n  sw x30, %lo(tohost)(x31)\n1: jal x0, 1b\n.section .tohost, \"aw\"\n.balign 64\n.globl tohost\ntohost: .word 0,0\n.globl fromhost\nfromhost: .word 0,0\n")
    rc, _ = jalan(f"{B}as -march=rv32i -mabi=ilp32 {D}/p{n}.s -o {D}/p{n}.o && {B}ld -n -m elf32lriscv -Ttext={DASAR:#x} --section-start=.tohost=0x80001000 -e _start {D}/p{n}.o -o {D}/p{n}.elf", log)
    jalan("spike --help 2>&1 | head -1", log)
    cmd = f"timeout 1 spike --isa=rv32i --priv=m -m0x2000:0x1000,{DASAR:#x}:0x10000 -l --log-commits --log={D}/p{n}.spike {D}/p{n}.elf"
    jalan(cmd, log)
    with open(f"{D}/p{n}.spike") as f:                                 # sesudah trap tanpa handler Spike berputar terus; 400 baris awal cukup
        baris = [b.rstrip("\n") for b, _ in zip(f, range(400))]
    open(f"{D}/p{n}.spike", "w").write("\n".join(baris) + "\n")
    commit, trap = [], []
    for b in baris:
        m_ = re.match(r"core\s+0: 3 0x([0-9a-f]{8}) \(0x([0-9a-f]{8})\)(.*)", b)
        if m_ and int(m_[1], 16) >= DASAR:
            reg = re.search(r" x(\d+)\s+0x([0-9a-f]{8})", m_[3]); mem = re.search(r"mem 0x([0-9a-f]{8})", m_[3])
            commit.append(dict(pc=int(m_[1], 16), w=int(m_[2], 16), rd=int(reg[1]) if reg else 0, nilai=int(reg[2], 16) if reg else 0, ea=int(mem[1], 16) if mem else None))
        elif "trap_" in b: trap.append(b.strip())
    maju = [k for k in kita if k["commit"]]
    beda = [(k["teks"], {x: (k[x], c[x]) for x in c if k[x] != c[x]}) for k, c in zip(maju, commit) if any(k[x] != c[x] for x in c)]
    akhir = kita[-1]
    ok = rc == 0 and len(commit) >= len(maju) and not beda
    log += [f"  {c['pc']:08x} {c['w']:08x} x{c['rd']:<2} {c['nilai']:08x} mem={'-' if c['ea'] is None else format(c['ea'], '08x')}  {k['teks']}" for k, c in zip(maju, commit)]
    lanjut = commit[len(maju)] if len(commit) > len(maju) else None
    if not akhir["commit"]:
        log.append(f"BATAS PROFIL: {akhir['teks']} di {akhir['pc']:08x}. EduRV-32: {'akses misaligned, ditahan tanpa trap' if akhir['tolak'] else 'target misaligned, dilaporkan tanpa trap'}. "
                   f"Spike: {trap[0] if trap else f'''menjalankannya, x{lanjut['rd']}={lanjut['nilai']:08x}''' if lanjut else 'tidak ada data'}")
    log.append(f"{'PASS' if ok else 'FAIL'} ISA{n} Spike ({judul}): {len(maju)} instruksi dibandingkan (PC, kata, rd, nilai, alamat memori), {len(beda)} beda {beda[:3]}")
    e = f"evidence/chapter{n:02d}/ISA{n}_SPIKE"
    with open(e + ".csv", "w", newline="") as f:
        c_ = csv.writer(f, lineterminator="\n"); c_.writerow(["pc", "kata", "assembly", "rd", "nilai_model", "nilai_spike", "alamat_memori", "next_pc_model", "sama"])
        c_.writerows([f"{k['pc']:08x}", f"{k['w']:08x}", k["teks"], k["rd"], f"{k['nilai']:08x}", f"{c['nilai']:08x}", "" if k["ea"] is None else f"{k['ea']:08x}", f"{k['next']:08x}", all(k[x] == c[x] for x in c)] for k, c in zip(maju, commit))
    open(e + ".log", "w", newline="\n").write("\n".join(log) + "\n"); print("\n".join(x for x in log[-2:] if "PASS" in x or "FAIL" in x or "BATAS" in x))
    return ok


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as t:                                   # empat bab bersamaan, tidak saling bergantung
        sys.exit(not all(list(t.map(gnu, PROG)) + list(t.map(spike, PROG))))
