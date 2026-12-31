"""Model eksekusi per instruksi. Dua hitungan yang harus sepakat:

  arti()    arti instruksi menurut spesifikasi RV32I: rd, nilai, next PC (integer Python, tanpa istilah mux)
  langkah() rute menurut tabel kontrol Bab 9 + rute Bab 8 + alur Bab 7, untuk sinyal di dalam slice

Pakai: python3 CH09/model/inti_model.py <mode> <berkas> <seed> <n> [rom.hex]
       mode: rute (RTL9-003) | alur (RTL9-004) | acak (RTL9-005) | program (MP09)
"""
import pathlib, random, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH08/model", "CH07/model", "CH06/model", "CH05/model", "CH04/model")]
from decode_model import *
from datapath_model import rute
from control_flow_model import alur, signed, CABANG, BATAS
from kontrol_model import kontrol, kemas, MISC_MEM, SYSTEM

M = 2 ** 32
NOP, FENCE, ECALL, EBREAK = enc_i(0), 0x0FF0000F, 0x00000073, 0x00100073
F3I = {"addi": 0, "slti": 2, "sltiu": 3, "xori": 4, "ori": 6, "andi": 7}
HITUNG = {"ADD": lambda a, b: a + b, "SUB": lambda a, b: a - b, "AND": lambda a, b: a & b, "OR": lambda a, b: a | b, "XOR": lambda a, b: a ^ b,
          "SLL": lambda a, b: a << b % 32, "SRL": lambda a, b: a >> b % 32, "SRA": lambda a, b: signed(a) >> b % 32,
          "SLT": lambda a, b: signed(a) < signed(b), "SLTU": lambda a, b: a < b}


def arti(w, pc, baca):
    """-> None bila tidak boleh commit di Bab 9; selain itu (rd atau None, nilai, next PC)"""
    x = fields(w); o, f3 = x["opcode"], x["funct3"]
    i = lambda f: immediate(w, f)
    a, b, lanjut = baca(x["rs1"]), baca(x["rs2"]), (pc + 4) % M
    if o in (OP, OP_IMM):
        nama, pakai_imm, sah, _ = decode_aritmetika(o, f3, x["funct7"])
        return (x["rd"], int(HITUNG[nama](a, i("I") % M if pakai_imm else b)) % M, lanjut) if sah else None
    if o == LUI:   return x["rd"], i("U") % M, lanjut
    if o == AUIPC: return x["rd"], (pc + i("U")) % M, lanjut
    if o == JAL:   t = (pc + i("J")) % M; return (x["rd"], lanjut, t) if t % 4 == 0 else None
    if o == JALR and f3 == 0:
        t = (a + i("I")) % M // 2 * 2; return (x["rd"], lanjut, t) if t % 4 == 0 else None
    if o == BRANCH and f3 in CABANG:
        _, s, relasi = CABANG[f3]
        t = (pc + i("B")) % M if relasi(signed(a) if s else a, signed(b) if s else b) else lanjut
        return (None, None, t) if t % 4 == 0 else None
    return None


class Inti:
    def __init__(self, pc=0):
        self.pc, self.r = pc, {0: 0}

    def baca(self, i):
        return self.r.get(i, 0)

    def langkah(self, w):
        x, pc = fields(w), self.pc
        nama, _, v, il = decode_aritmetika(x["opcode"], x["funct3"], x["funct7"])
        k, kelas = kontrol(x["opcode"], x["funct3"], v, il, KODE[nama] if nama else 0)
        imm = immediate(w, "ISBUJ"[k["imm_kind"]]) % M
        d1, d2 = self.baca(x["rs1"]), self.baca(x["rs2"])
        dp = rute(d1, d2, pc, imm, k["alu_operation"], k["alu_a_sel"], k["alu_b_sel"], k["wb_sel"])
        cf = alur(pc, d1, d2, imm, x["funct3"], k["is_branch"], k["is_jal"], k["is_jalr"])
        commit = int(k["supported"] and not cf["illegal"] and not dp["ilegal"] and not cf["misaligned"])
        h = dict(w=w, pc=pc, kelas=kelas, tahu1=x["rs1"] in self.r, tahu2=x["rs2"] in self.r, k=k, imm=imm, rs1=x["rs1"], rs2=x["rs2"], rd=x["rd"], d1=d1, d2=d2, a=dp["a"], b=dp["b"], alu=dp["hasil"], wb=dp["wb"],
                 next=cf["next"], taken=cf["taken"], redirect=cf["redirect"], misaligned=cf["misaligned"], ilegal=k["illegal"] | cf["illegal"] | dp["ilegal"], commit=commit)
        s = arti(w, pc, self.baca)
        assert (s is not None) == bool(commit), f"{w:08x} pc={pc:08x}: arti dan rute berbeda pendapat soal commit"
        h["tulis"] = 0
        if commit:
            assert s[2] == h["next"] and (s[0] is not None) == bool(k["rf_we"]) and (s[0] is None or s[1] == h["wb"]), f"{w:08x}: arti {s} lawan rute {h}"
            if k["rf_we"] and x["rd"]:
                self.r[x["rd"]] = h["wb"]; h["tulis"] = 1
            self.pc = h["next"]
        return h


def baris(h, nama):
    """x = nilai register yang belum pernah ditulis; testbench memperlakukannya sebagai tidak dinilai."""
    k = h["k"]; tak = dict(d1=not h["tahu1"], d2=not h["tahu2"], a=not h["tahu1"] and not k["alu_a_sel"], b=not h["tahu2"] and not k["alu_b_sel"])
    tak["alu"] = tak["a"] or tak["b"]; tak["wb"] = tak["alu"] and not k["wb_sel"]
    assert not (tak["wb"] and h["tulis"]), "register yang belum diisi dipakai program"
    d1, d2, a, b, alu_, wb = ("x" * 8 if tak[n] else f"{h[n]:08x}" for n in ("d1", "d2", "a", "b", "alu", "wb"))
    return (f"{h['w']:08x} {h['pc']:08x} {kemas(k):06x} {h['imm']:08x} {d1} {d2} {a} {b} {alu_} {wb} {h['next']:08x} "
            f"{h['taken']}{h['redirect']}{h['misaligned']}{h['ilegal']}{h['commit']}{h['tulis']} {nama}\n")


def muat(i, v):
    """li xi, v sebagai LUI + ADDI."""
    v %= M; rendah = signed((v & 0xFFF) << 20) >> 20
    return [enc_u(v - rendah, i), enc_i(rendah, i, i)]


def acak_instruksi(r, sasaran=None):
    d, a, b = r.randrange(32), r.randrange(32), r.randrange(32)
    if r.random() < 0.25: d = r.choice([a, b, 0])
    p = r.random()
    if p < .27: return enc_r(r.choice(list(KODE_R)), d, a, b)
    if p < .52:
        n = r.choice(list(F3I) + ["slli", "srli", "srai"])
        return enc_i(r.randrange(-2048, 2048), d, a, F3I[n]) if n in F3I else enc_i(r.randrange(32) + 0x400 * (n == "srai"), d, a, 1 if n == "slli" else 5)
    if p < .60: return enc_u(r.getrandbits(20) * 4096, d)
    if p < .68: return enc_u(r.getrandbits(20) * 4096, d, AUIPC)
    if p < .84: return enc_b(r.randrange(-4096, 4096, 4), a, b if r.random() < .7 else a, r.choice(list(CABANG)))
    if p < .91: return enc_j(r.randrange(-2 ** 20, 2 ** 20, 4), d)
    if p < .97: return enc_i(r.randrange(-2048, 2048), d, a, 0, JALR)
    return r.choice([enc_i(8, d, a, 2, LOAD), enc_s(8, a, b), FENCE, ECALL, r.getrandbits(32)])


AWAL = {5: 7, 12: 11, 6: 3, 1: 0xFFFFFFFF, 2: 1, 3: 0x80000000, 4: 0x7FFFFFFF, 10: 0x1001, 11: 0x2000, 13: 0x1003}


def isi_register(c, f, r, isi=AWAL):
    for i in range(1, 32):
        for w in muat(i, isi.get(i, r.choice([r.getrandbits(32), r.getrandbits(30) * 4, r.choice(BATAS)]))):
            f.write(baris(c.langkah(w), "init"))
    return 62


def tulis_rute(f, seed, n, _):
    r, c = random.Random(seed), Inti()
    j = isi_register(c, f, r)
    kasus = [("add", enc_r("ADD", 7, 5, 12)), ("addi", enc_i(12, 7, 5)), ("lui", enc_u(0x12345000, 10)), ("auipc", enc_u(0x12000, 9, AUIPC)), ("add-rd=rs1", enc_r("ADD", 5, 5, 6)), ("baca-x5", enc_r("OR", 14, 5, 0)),
             ("add-rd=rs2", enc_r("ADD", 6, 5, 6)), ("addi-rd=rs1", enc_i(-1, 12, 12)), ("tulis-x0", enc_r("ADD", 0, 5, 6)), ("baca-x0", enc_i(0, 15, 0)), ("sub", enc_r("SUB", 7, 5, 12)), ("srai", enc_i(0x404, 16, 3, 5)), ("sltiu", enc_i(-1, 17, 1, 3))]
    kasus += [(f"{n.lower()}", enc_r(n, 20 + i, 1 + i % 6, 5)) for i, n in enumerate(KODE_R)]
    kasus += [("op-cacat", 0x02C283B3), ("slli-cacat", enc_i(0x201, 7, 5, 1)), ("lw-ditunda", enc_i(12, 10, 5, 2, LOAD)), ("sw-ditunda", enc_s(16, 5, 12)), ("opcode-tak-dikenal", 0xFFFFFFFF)]
    acak = []
    while len(acak) < n:
        w = acak_instruksi(r)
        if fields(w)["opcode"] in (OP, OP_IMM, LUI, AUIPC): acak.append(("acak", w))
    for k, w in kasus + acak:
        c.pc = r.getrandbits(30) * 4 if k == "acak" else 0x1000 + 4 * j         # PC diberi testbench di RTL9-003
        f.write(baris(c.langkah(w), k)); j += 1
    return j


def tulis_alur(f, seed, n, _):
    r, c = random.Random(seed), Inti()
    j = isi_register(c, f, r)
    kasus = []
    for f3, (nama, *_) in CABANG.items():
        for kk, a, b in (("sama", 5, 5), ("kecil-besar", 5, 12), ("besar-kecil", 12, 5), ("ffffffff-1", 1, 2), ("1-ffffffff", 2, 1), ("80000000-7fffffff", 3, 4)):
            kasus.append((f"{nama.lower()}-{kk}", enc_b(32 if a < b else -32, a, b, f3)))
    kasus += [("jal-maju", enc_j(0x40, 7)), ("jal-mundur", enc_j(-0x20, 8)), ("jal-rd-x0", enc_j(8, 0)), ("jalr-ganjil", enc_i(4, 9, 10, 0, JALR)), ("jalr-rd=rs1", enc_i(8, 11, 11, 0, JALR)),
              ("jalr-misaligned", enc_i(0, 14, 13, 0, JALR)), ("baca-x14", enc_r("OR", 15, 14, 0)), ("jal-misaligned", enc_j(6, 14)), ("beq-misaligned", enc_b(6, 5, 5)), ("bne-misaligned-tidak-diambil", enc_b(6, 5, 5, 1)),
              ("branch-f3-010", enc_b(8, 5, 5, 2)), ("branch-f3-011", enc_b(8, 5, 5, 3)), ("jalr-f3-001", enc_i(0, 14, 11, 1, JALR))]
    acak = []
    while len(acak) < n:
        w = acak_instruksi(r)
        if fields(w)["opcode"] in (BRANCH, JAL, JALR): acak.append(("acak", w))
    for k, w in kasus + acak:
        f.write(baris(c.langkah(w), k)); j += 1
    return j


def tulis_acak(f, seed, n, _):
    r, c = random.Random(seed), Inti()
    j = isi_register(c, f, r)
    kasus = [("op-imm", enc_i(12, 7, 5)), ("lui", enc_u(0x12345000, 10)), ("auipc", enc_u(0x12000, 9, AUIPC)), ("jal", enc_j(0x40, 7)), ("branch-rd-bit-nol", enc_b(0x20, 5, 12, 1)), ("branch", enc_b(0x2C, 5, 12, 1)), ("jalr-cacat", enc_i(0, 14, 11, 1, JALR)), ("load", enc_i(12, 14, 5, 2, LOAD)),
             ("store", enc_s(16, 5, 12)), ("fence", FENCE), ("ecall", ECALL), ("tak-dikenal", 0x0000007F), ("add", enc_r("ADD", 7, 5, 12))]
    for k, w in kasus + [("acak", acak_instruksi(r)) for _ in range(n)]:
        f.write(baris(c.langkah(w), k)); j += 1
    return j


# Program buku 9.7, ditambah loop, pasangan BLT/BLTU, panggil-kembali, lalu LOAD sebagai penutup yang berhenti.
PROGRAM = [("lui x1, 0x10", enc_u(0x10000, 1)), ("addi x1, x1, 5", enc_i(5, 1, 1)), ("addi x2, x0, 3", enc_i(3, 2)), ("add x3, x1, x2", enc_r("ADD", 3, 1, 2)), ("sltu x4, x2, x3", enc_r("SLTU", 4, 2, 3)),
           ("auipc x5, 0", enc_u(0, 5, AUIPC)), ("beq x4, x0, .+8", enc_b(8, 4, 0)), ("addi x6, x0, 9", enc_i(9, 6)), ("jal x7, .+4", enc_j(4, 7)), ("addi x8, x7, 0", enc_i(0, 8, 7)),
           ("addi x9, x0, 3", enc_i(3, 9)), ("addi x10, x0, 0", enc_i(0, 10)), ("add x10, x10, x9", enc_r("ADD", 10, 10, 9)), ("addi x9, x9, -1", enc_i(-1, 9, 9)), ("bne x9, x0, .-8", enc_b(-8, 9, 0, 1)),
           ("addi x11, x0, -1", enc_i(-1, 11)), ("blt x11, x2, .+8", enc_b(8, 11, 2, 4)), ("addi x12, x0, 1", enc_i(1, 12)), ("bltu x11, x2, .+8", enc_b(8, 11, 2, 6)), ("addi x13, x0, 2", enc_i(2, 13)),
           ("jal x1, .+12", enc_j(12, 1)), ("addi x15, x14, 1", enc_i(1, 15, 14)), ("jal x0, .+12", enc_j(12, 0)), ("addi x14, x0, 40", enc_i(40, 14)), ("jalr x0, 0(x1)", enc_i(0, 0, 1, 0, JALR)), ("lw x10, 12(x5)", enc_i(12, 10, 5, 2, LOAD))]


def jalankan_program(prog=None, pc=0, batas=200):
    prog = prog or PROGRAM; c = Inti(pc)
    while (c.pc - pc) // 4 < len(prog) and batas:
        teks, w = prog[(c.pc - pc) // 4]
        h = c.langkah(w); batas -= 1
        yield teks, h, c
        if not h["commit"]:
            return


def tulis_program(f, seed, n, rom):
    with open(rom, "w", newline="\n") as g:
        g.write("".join(f"{w:08x}\n" for _, w in PROGRAM))
    j = 0
    for teks, h, _ in jalankan_program():
        f.write(baris(h, teks.replace(" ", "_"))); j += 1
    return j


if __name__ == "__main__":
    mode, keluar, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with open(keluar, "w", newline="\n") as f:
        j = dict(rute=tulis_rute, alur=tulis_alur, acak=tulis_acak, program=tulis_program)[mode](f, seed, n, *(sys.argv[5:6] or [None]))
    print(f"{j} instruksi -> {keluar} (seed {seed}); arti ISA dan rute kontrol sepakat di setiap langkah")
