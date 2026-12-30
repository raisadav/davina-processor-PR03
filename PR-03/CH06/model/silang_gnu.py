"""ISA6-001 s.d. ISA6-005: kata diprediksi encoder sendiri DULU, baru dibandingkan dengan assembler GNU.

Pakai: python3 CH06/model/silang_gnu.py   (hasil: evidence/chapter06/ISA6_GNU.log dan .csv)
"""
import csv, os, random, re, subprocess, sys
from decode_model import *

os.chdir(pathlib.Path(__file__).resolve().parents[2])
os.makedirs("build/CH06/gnu", exist_ok=True); os.makedirs("evidence/chapter06", exist_ok=True)
D, B = "build/CH06/gnu", "riscv64-unknown-elf-"
log = []


def jalan(c):
    p = subprocess.run(c, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.append(f"$ {c}\n{p.stdout.rstrip()}")
    return p.returncode, p.stdout


F3I = {"addi": 0, "slti": 2, "sltiu": 3, "xori": 4, "ori": 6, "andi": 7}
uji = [("ISA6-001", "add x7, x5, x12", enc_r("ADD", 7, 5, 12)), ("ISA6-002", "sub x7, x5, x12", enc_r("SUB", 7, 5, 12)),
       ("ISA6-003", "addi x1, x2, 2047", enc_i(2047, 1, 2)), ("ISA6-003", "addi x1, x2, 2046", enc_i(2046, 1, 2)),
       ("ISA6-003", "addi x1, x2, -2048", enc_i(-2048, 1, 2)), ("ISA6-003", "addi x1, x2, -2047", enc_i(-2047, 1, 2)), ("ISA6-003", "addi x1, x2, -1", enc_i(-1, 1, 2)),
       ("ISA6-004 R", "xor x3, x4, x5", enc_r("XOR", 3, 4, 5)), ("ISA6-004 I", "lw x6, -8(x7)", enc_i(-8, 6, 7, 2, LOAD)),
       ("ISA6-004 S", "sw x8, 20(x9)", enc_s(20, 9, 8)), ("ISA6-004 B", "bne x10, x11, .-12", enc_b(-12, 10, 11, 1)),
       ("ISA6-004 U", "lui x12, 0xabcde", enc_u(0xABCDE000, 12)), ("ISA6-004 J", "jal x1, .+2050", enc_j(2050, 1)),
       ("ISA6-005", "srai x5, x6, 3", enc_i(0x403, 5, 6, 5))]
r = random.Random(6005)
for _ in range(150):
    n, d, a, b = r.choice(list(KODE_R)), r.randrange(32), r.randrange(32), r.randrange(32)
    uji.append(("acak R", f"{n.lower()} x{d}, x{a}, x{b}", enc_r(n, d, a, b)))
    n, v = r.choice(list(F3I)), r.randint(-2048, 2047)
    uji.append(("acak I", f"{n} x{d}, x{a}, {v}", enc_i(v, d, a, F3I[n])))
    v = r.randint(-2048, 2047); uji.append(("acak S", f"sw x{b}, {v}(x{a})", enc_s(v, a, b)))
    v = r.randrange(-4096, 4095, 2); uji.append(("acak B", f"beq x{a}, x{b}, .{v:+d}", enc_b(v, a, b)))
    v = r.randrange(-2 ** 20, 2 ** 20 - 1, 2); uji.append(("acak J", f"jal x{d}, .{v:+d}", enc_j(v, d)))
    v = r.randrange(2 ** 20); uji.append(("acak U", f"lui x{d}, {v:#x}", enc_u(v * 4096, d)))
# .option norelax dan alamat absolut besar menjaga assembler tidak mengganti cabang jauh dengan pasangan instruksi
with open(f"{D}/isa6.s", "w", newline="\n") as f:
    f.write(".option norelax\n.text\n.globl _start\n_start:\n" + "".join(f"  {a}\n" for _, a, _ in uji))
gagal = 0
jalan(B + "as --version | head -1")
rc, _ = jalan(f"{B}as -march=rv32i -mabi=ilp32 {D}/isa6.s -o {D}/isa6.o"); gagal += rc != 0
rc, _ = jalan(f"{B}objcopy -O binary -j .text {D}/isa6.o {D}/isa6.bin"); gagal += rc != 0
_, reloc = jalan(f"{B}objdump -r {D}/isa6.o | grep -c R_RISCV")
rc, out = jalan(f"{B}objdump -d -M no-aliases,numeric {D}/isa6.o | sed -n '8,21p'")
jalan(f"{B}objdump -d {D}/isa6.o | sed -n '8,9p'")
biner_gnu = open(f"{D}/isa6.bin", "rb").read()
kata = [int.from_bytes(biner_gnu[i:i + 4], "little") for i in range(0, len(biner_gnu), 4)]
beda = [(i, a, p, k) for (i, a, p), k in zip(uji, kata) if p != k]
gagal += len(beda) + (len(kata) != len(uji))
log.append(f"BANDINGKAN {len(uji)} prediksi dengan {len(kata)} kata GNU: {len(beda)} beda " + str([(i, a, hex(p), hex(k)) for i, a, p, k in beda[:5]]))
with open("evidence/chapter06/ISA6_GNU.csv", "w", newline="") as f:
    c = csv.writer(f, lineterminator="\n"); c.writerow(["id", "assembly", "prediksi", "gnu", "opcode", "rd", "funct3", "rs1", "rs2", "funct7", "sama"])
    for (i, a, p), k in zip(uji, kata):
        c.writerow([i, a, f"{p:08x}", f"{k:08x}", *fields(p).values(), p == k])
# Batas konfigurasi: target yang salah harus terlihat, bukan diam-diam diterima
open(f"{D}/bukan_rv32i.s", "w", newline="\n").write("  mul x1, x2, x3\n")
rc, out = jalan(f"{B}as -march=rv32i -mabi=ilp32 {D}/bukan_rv32i.s -o {D}/x.o"); gagal += rc == 0
open(f"{D}/batas.s", "w", newline="\n").write("  addi x1, x2, 2048\n")
rc, out = jalan(f"{B}as -march=rv32i -mabi=ilp32 {D}/batas.s -o {D}/x.o"); gagal += rc == 0
open(f"{D}/kompresi.s", "w", newline="\n").write("  addi x1, x1, 1\n")
jalan(f"{B}as -march=rv32ic -mabi=ilp32 {D}/kompresi.s -o {D}/x.o && {B}objdump -d -M no-aliases {D}/x.o | tail -1")
log.append(f"{'PASS' if not gagal else 'FAIL'} ISA6: encoder sendiri {'sama' if not gagal else 'BERBEDA'} dengan GNU untuk {len(uji)} instruksi")
open("evidence/chapter06/ISA6_GNU.log", "w", newline="\n").write("\n".join(log) + "\n")
print("\n".join(log)[-2600:])
sys.exit(bool(gagal))
