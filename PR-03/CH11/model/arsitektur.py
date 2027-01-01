"""Model arsitektur EduRV-32: satu instruksi mengubah satu keadaan menjadi keadaan berikutnya.

Diturunkan dari spesifikasi RV32I dan HDS-CORE, tidak tahu nama sinyal atau modul RTL. Dipakai tiga kali:
inti single-cycle (Bab 11), multi-cycle (Bab 13), dan pipeline (Bab 14) harus memberi jejak yang sama.

Isi: rakit() assembler kecil, Keadaan dan langkah(), jalankan(), penulis berkas program untuk testbench.
"""
import pathlib, random, re, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH06/model", "CH05/model", "CH04/model")]
from decode_model import enc_r, enc_i, enc_s, enc_b, enc_u, enc_j, immediate, KODE_R, LOAD, STORE, BRANCH, LUI, AUIPC, JAL, JALR, OP, OP_IMM

M, UKURAN = 2 ** 32, 2 ** 14                       # memori data pengajaran 16 KiB, alamat di atasnya berulang
FENCE, ECALL, EBREAK = 0x0FF0000F, 0x00000073, 0x00100073
SUPPORTED, DEFERRED, ILLEGAL, ACCESS, TARGET = "SUPPORTED", "DEFERRED", "ILLEGAL", "ACCESS_MISALIGNED", "TARGET_MISALIGNED"
STATUS = [SUPPORTED, DEFERRED, ILLEGAL, ACCESS, TARGET]

u32 = lambda v: v % M
s32 = lambda v: (v + 2 ** 31) % M - 2 ** 31

ALU = {"add": lambda a, b: a + b, "sub": lambda a, b: a - b, "and": lambda a, b: a & b, "or": lambda a, b: a | b, "xor": lambda a, b: a ^ b,
       "sll": lambda a, b: a * 2 ** (b % 32), "srl": lambda a, b: a // 2 ** (b % 32), "sra": lambda a, b: s32(a) // 2 ** (b % 32),
       "slt": lambda a, b: int(s32(a) < s32(b)), "sltu": lambda a, b: int(a < b)}
R = {(0, 0): "add", (0, 32): "sub", (1, 0): "sll", (2, 0): "slt", (3, 0): "sltu", (4, 0): "xor", (5, 0): "srl", (5, 32): "sra", (6, 0): "or", (7, 0): "and"}
I = {0: "addi", 2: "slti", 3: "sltiu", 4: "xori", 6: "ori", 7: "andi"}
B = {0: ("beq", lambda a, b: a == b), 1: ("bne", lambda a, b: a != b), 4: ("blt", lambda a, b: s32(a) < s32(b)), 5: ("bge", lambda a, b: s32(a) >= s32(b)),
     6: ("bltu", lambda a, b: a < b), 7: ("bgeu", lambda a, b: a >= b)}
L = {0: ("lb", 1, True), 1: ("lh", 2, True), 2: ("lw", 4, True), 4: ("lbu", 1, False), 5: ("lhu", 2, False)}
S = {0: ("sb", 1), 1: ("sh", 2), 2: ("sw", 4)}
MNEMONIK = [*R.values(), *I.values(), "slli", "srli", "srai", "lui", "auipc", "jal", "jalr", *[n for n, _ in B.values()], *[n for n, *_ in L.values()], *[n for n, _ in S.values()]]
assert len(MNEMONIK) == 37                          # profil eksekusi Bab 11


# ---------------------------------------------------------------- decode dan satu langkah
def decode(w):
    """-> (jenis, nama). jenis DEFERRED atau ILLEGAL berarti tidak dieksekusi."""
    o, f3, f7 = w % 128, w >> 12 & 7, w >> 25
    if o == OP: return ("ALU_R", R[f3, f7]) if (f3, f7) in R else (ILLEGAL, "?")
    if o == OP_IMM:
        if f3 == 1: return ("ALU_I", "slli") if f7 == 0 else (ILLEGAL, "?")
        if f3 == 5: return ("ALU_I", {0: "srli", 32: "srai"}[f7]) if f7 in (0, 32) else (ILLEGAL, "?")
        return "ALU_I", I[f3]
    if o in (LUI, AUIPC, JAL): n = {LUI: "lui", AUIPC: "auipc", JAL: "jal"}[o]; return n.upper(), n
    if o == JALR: return ("JALR", "jalr") if f3 == 0 else (ILLEGAL, "?")
    for k, t, n in ((BRANCH, B, "BRANCH"), (LOAD, L, "LOAD"), (STORE, S, "STORE")):
        if o == k: return (n, t[f3][0]) if f3 in t else (ILLEGAL, "?")
    if o in (0x0F, 0x73): return DEFERRED, {FENCE: "fence", ECALL: "ecall", EBREAK: "ebreak"}.get(w, "system")
    return ILLEGAL, "?"


class Keadaan:
    """PC, x0..x31, dan memori byte little-endian. x0 selalu nol."""
    def __init__(self, x=None, m=None, pc=0):
        self.pc, self.x, self.m = pc, [0] * 32, bytearray(UKURAN)
        for i, v in (x or {}).items(): self.x[i] = u32(v) if i else 0
        for a, v in (m or {}).items(): self.m[a % UKURAN:a % UKURAN + 4] = u32(v).to_bytes(4, "little")

    def word(self, a):
        a = a % UKURAN // 4 * 4
        return int.from_bytes(self.m[a:a + 4], "little")


def langkah(k, w):
    """Ubah keadaan k dengan instruksi w, kembalikan satu baris jejak. Instruksi yang tidak diterima menahan semua state."""
    jenis, nama = decode(w)
    rd, rs1, rs2, f3 = w >> 7 & 31, w >> 15 & 31, w >> 20 & 31, w >> 12 & 7
    a, b, pc = k.x[rs1], k.x[rs2], k.pc
    h = dict(pc=pc, w=w, nama=nama, jenis=jenis, status=SUPPORTED, next=u32(pc + 4), rd_we=0, rd=0, data=0, baca=0, tulis=0, addr=0, strb=0, wdata=0, a=a, b=b, taken=None, ea=None)

    def tahan(s):
        h.update(status=s, next=pc)
        return h
    if jenis in (DEFERRED, ILLEGAL): return tahan(jenis)
    hasil, tujuan = None, None
    if jenis == "ALU_R": hasil = ALU[nama](a, b)
    elif jenis == "ALU_I": hasil = ALU[{"slti": "slt", "sltiu": "sltu", "slli": "sll", "srli": "srl", "srai": "sra"}.get(nama, nama[:-1])](a, rs2 if f3 in (1, 5) else u32(immediate(w, "I")))
    elif jenis == "LUI": hasil = immediate(w, "U")
    elif jenis == "AUIPC": hasil = pc + immediate(w, "U")
    elif jenis == "BRANCH":
        h["taken"] = int(B[f3][1](a, b))
        if h["taken"]: tujuan = u32(pc + immediate(w, "B"))
    elif jenis == "JAL": hasil, tujuan = pc + 4, u32(pc + immediate(w, "J"))
    elif jenis == "JALR": hasil, tujuan = pc + 4, u32(a + immediate(w, "I")) // 2 * 2
    if tujuan is not None:
        h["target"] = tujuan
        if tujuan % 4: return tahan(TARGET)
        h["next"] = tujuan
    if jenis in ("LOAD", "STORE"):
        ea, n = u32(a + immediate(w, "I" if jenis == "LOAD" else "S")), (L if jenis == "LOAD" else S)[f3][1]
        h["ea"] = ea
        if ea % n: return tahan(ACCESS)
        h["addr"] = ea // 4 * 4
        if jenis == "LOAD":
            h["baca"] = 1
            hasil = int.from_bytes(bytes(k.m[(ea + i) % UKURAN] for i in range(n)), "little", signed=L[f3][2])
        else:
            h["tulis"] = 1
            for i in range(n):                                          # byte ke-i dari rs2 masuk ke alamat ea+i
                byte, j = b >> 8 * i & 255, (ea + i) % 4
                k.m[(ea + i) % UKURAN] = byte
                h["strb"] |= 1 << j; h["wdata"] |= byte << 8 * j
    if hasil is not None and rd:
        k.x[rd] = u32(hasil); h.update(rd_we=1, rd=rd, data=u32(hasil))
    k.pc = h["next"]
    return h


KOLOM = ["cycle", "pc", "instruction", "status", "next_pc", "rd_we", "rd", "rd_data", "mem_read", "mem_write", "mem_addr", "mem_wstrb", "mem_wdata"]


def baris_csv(h, c):
    return [c, f"{h['pc']:08x}", f"{h['w']:08x}", h["status"], f"{h['next']:08x}", h["rd_we"], h["rd"], f"{h['data']:08x}", h["baca"], h["tulis"], f"{h['addr']:08x}", f"{h['strb']:04b}", f"{h['wdata']:08x}"]


# ---------------------------------------------------------------- assembler kecil
NO = lambda s: int(s.strip().lstrip("x"))


def rakit(teks, pc=0):
    """Teks assembly -> [(teks baris, kata mesin)]. Label ditulis 'nama:'; tujuan boleh label atau '.+8'."""
    baris, label = [], {}
    for b in re.split(r"[\n;]", teks):
        b = b.split("#")[0].strip()
        while m := re.match(r"(\w+):\s*", b): label[m[1]] = pc + 4 * len(baris); b = b[m.end():]
        if b: baris.append(b)
    keluar = []
    for i, b in enumerate(baris):
        n, _, sisa = b.partition(" "); o = [x.strip() for x in sisa.split(",")] if sisa else []
        di = pc + 4 * i
        ke = lambda s: int(s[1:]) if s[0] == "." else label[s] - di
        mem = lambda s: (int(s[:s.index("(")], 0), NO(s[s.index("(") + 1:-1]))
        if n == ".word": w = int(o[0], 0)
        elif n in R.values(): w = enc_r(n.upper(), NO(o[0]), NO(o[1]), NO(o[2]))
        elif n in I.values(): w = enc_i(int(o[2], 0), NO(o[0]), NO(o[1]), {v: k for k, v in I.items()}[n])
        elif n in ("slli", "srli", "srai"): w = enc_i(int(o[2], 0) + 1024 * (n == "srai"), NO(o[0]), NO(o[1]), 1 if n == "slli" else 5)
        elif n in ("lui", "auipc"): w = enc_u(int(o[1], 0) << 12, NO(o[0]), LUI if n == "lui" else AUIPC)
        elif n == "jal": w = enc_j(ke(o[1]), NO(o[0]))
        elif n == "jalr": v, r = mem(o[1]); w = enc_i(v, NO(o[0]), r, 0, JALR)
        elif n in {v[0] for v in B.values()}: w = enc_b(ke(o[2]), NO(o[0]), NO(o[1]), {v[0]: k for k, v in B.items()}[n])
        elif n in {v[0] for v in L.values()}: v, r = mem(o[1]); w = enc_i(v, NO(o[0]), r, {x[0]: k for k, x in L.items()}[n], LOAD)
        elif n in {v[0] for v in S.values()}: v, r = mem(o[1]); w = enc_s(v, r, NO(o[0]), {x[0]: k for k, x in S.items()}[n])
        elif n in ("fence", "ecall", "ebreak"): w = {"fence": FENCE, "ecall": ECALL, "ebreak": EBREAK}[n]
        else: raise ValueError(b)
        keluar.append((b, w))
    return keluar


# ---------------------------------------------------------------- program terarah
class Program:
    """ROM di luar program berisi EBREAK, jadi setiap program berhenti dengan status DEFERRED di alamat sesudah instruksi terakhir."""
    def __init__(self, nama, asm, x=None, m=None, ket="", pc0=0):
        self.nama, self.asm, self.x, self.m, self.ket, self.pc0 = nama, rakit(asm) if isinstance(asm, str) else asm, x or {}, m or {}, ket, pc0
        self.teks = asm if isinstance(asm, str) else "\n".join(a for a, _ in asm)      # sumber assembly apa adanya, untuk GNU as

    def rom(self, pc): i = (pc - self.pc0) // 4; return self.asm[i][1] if 0 <= i < len(self.asm) else EBREAK

    def jalankan(self, tambahan=2, batas=2000):
        """Jejak sampai berhenti, ditambah beberapa baris untuk membuktikan state benar-benar ditahan."""
        k, j, sisa = Keadaan(self.x, self.m, self.pc0), [], tambahan
        while True:
            h = langkah(k, self.rom(k.pc)); j.append(h)
            assert len(j) < batas, f"{self.nama}: tidak pernah berhenti"
            assert k.x[0] == 0
            if h["status"] != SUPPORTED:
                if not sisa: return j, k
                sisa -= 1


A = Program("A", "addi x1, x0, 5; addi x2, x0, 7; add x3, x1, x2; sub x4, x3, x1; xor x5, x4, x2", ket="rantai ketergantungan aritmetika")
B_ = Program("B", "addi x1, x0, 0x40; lui x2, 0x11223; addi x2, x2, 0x344; sw x2, 0(x1); lb x3, 0(x1); lbu x4, 3(x1); lh x5, 2(x1); lw x6, 0(x1); lw x0, 0(x1)", ket="pulang-pergi register dan memori")
C = Program("C", "addi x1, x0, 3; loop: addi x1, x1, -1; bne x1, x0, loop; jal x5, done; addi x6, x0, 99; done: addi x7, x0, 7", ket="loop dan JAL")
ABC = [A, B_, C]
TANDA = {5: 0xCAFE0005, 6: 0xA1B2C3D4, 7: 0x2000, 8: 0x80000000, 9: 0x7FFFFFFF, 10: 0xFFFFFFFF, 11: 1, 12: 0x2001, 13: 0x1002}
TERARAH = [
    Program("batas-x0", "add x0, x10, x11; add x5, x0, x0; addi x0, x6, 1; sub x14, x0, x11; jal x0, lanjut; addi x5, x0, 1; lanjut: auipc x15, 0; jalr x0, 12(x15); addi x5, x0, 2; or x16, x0, x6", TANDA),
    Program("alias-rd", "add x6, x6, x11; add x11, x6, x11; add x9, x9, x9; lw x7, 0(x7); addi x7, x7, 1", TANDA, {0x2000: 0x1234}),
    Program("tanda", "slt x14, x8, x9; sltu x15, x8, x9; blt x8, x9, a; addi x5, x0, 1; a: bltu x8, x9, b; addi x16, x0, 16; b: bge x9, x8, c; addi x5, x0, 2; c: bgeu x9, x8, d; addi x17, x0, 17; d: sra x18, x8, x11; srl x19, x8, x11; srai x20, x8, 31", TANDA),
    Program("lane", "sb x6, 0(x7); sb x6, 1(x7); sb x6, 2(x7); sb x6, 3(x7); lw x14, 0(x7); sh x6, 4(x7); sh x6, 6(x7); lw x15, 4(x7); lh x16, 6(x7); lhu x17, 6(x7); lb x18, 3(x7); lbu x19, 3(x7); sw x8, 12(x7); lw x20, 12(x7); lbu x21, 15(x7)", TANDA),
    Program("load-x0", "lw x0, 4(x7); lb x0, 7(x7); add x14, x0, x0; lw x15, 4(x7)", TANDA, {0x2004: 0x80FF7F01}),
    Program("store-imm-rd", "sw x6, 20(x7); add x14, x20, x0; lw x15, 20(x7)", {**TANDA, 20: 0x5A5A5A5A}, ket="bit [11:7] store = 20, jadi tulisan register yang salah terlihat di x20"),
    Program("panggil", "jal x1, fungsi; addi x14, x14, 1; jal x0, selesai; fungsi: addi x14, x0, 40; jalr x0, 0(x1); selesai: sw x14, 0(x7)", TANDA),
    Program("store-pertama", "sw x6, 8(x7); addi x14, x0, 1", TANDA, {0x2008: 0x0BADF00D}, ket="store di alamat 0: selama reset memori tidak boleh berubah"),
    Program("mundur", "jal x0, b; a: addi x14, x0, 1; jal x0, c; b: jal x15, a; c: addi x16, x15, 0", TANDA),
]
BERHENTI = [
    Program("fence", "addi x14, x0, 1; fence; addi x5, x0, 9", TANDA), Program("ecall", "addi x14, x0, 1; ecall; addi x5, x0, 9", TANDA), Program("ebreak", "ebreak; addi x5, x0, 9", TANDA),
    Program("kata-nol", ".word 0x00000000", TANDA), Program("op-cacat", "addi x14, x0, 1; .word 0x02C282B3; addi x5, x0, 9", TANDA, ket="funct7 = 1, rd = x5"), Program("opcode-asing", ".word 0x006302FF", TANDA),
    Program("lwu", ".word 0x0003E283", TANDA), Program("store-f3-011", ".word 0x0063B023", TANDA), Program("jalr-f3-1", ".word 0x000392E7", TANDA), Program("branch-f3-2", ".word 0x00002463", TANDA),
    Program("lw-misaligned", "addi x14, x0, 1; lw x5, 0(x12); addi x15, x0, 9", TANDA, {0x2000: 0x01020304}), Program("lh-misaligned", "lh x5, 0(x12)", TANDA),
    Program("sw-misaligned", "sw x6, 2(x7)", TANDA, {0x2000: 0x01020304}), Program("sh-misaligned", "sh x6, 3(x7)", TANDA, {0x2000: 0x01020304}),
    Program("jal-misaligned", "addi x14, x0, 1; jal x5, .+6", TANDA), Program("jalr-misaligned", "jalr x5, 0(x13)", TANDA), Program("beq-misaligned", "beq x0, x0, .+6", TANDA),
    Program("bne-misaligned-tak-diambil", "bne x0, x0, .+6; addi x14, x0, 3", TANDA),
]
DEMO = Program("demo-urut", """
    addi x10, x0, 0x100; addi x11, x0, 6; addi x12, x0, 0
  isi: slli x13, x12, 2; add x13, x13, x10; xori x14, x12, 5; sub x14, x14, x11; sw x14, 0(x13); addi x12, x12, 1; blt x12, x11, isi
  luar: addi x15, x0, 0; addi x12, x0, 1
  dalam: slli x13, x12, 2; add x13, x13, x10; lw x16, -4(x13); lw x17, 0(x13); bge x17, x16, rapi; sw x17, -4(x13); sw x16, 0(x13); addi x15, x0, 1
  rapi: addi x12, x12, 1; blt x12, x11, dalam; bne x15, x0, luar
    lw x18, 0(x10); lw x19, 20(x10); jal x1, akhir; addi x18, x0, 99
  akhir: lhu x20, 20(x10); sb x19, 24(x10)""", ket="mengurutkan enam bilangan bertanda di memori (bubble sort)")


# ---------------------------------------------------------------- generator program acak (NB11-004)
def acak_program(seed, n=None, salah=False, nama=None):
    """10-50 instruksi dari 37 mnemonik. x28/x29 basis data, x30 penghitung loop, x31 tujuan JALR; tidak pernah dipakai sebagai rd acak."""
    r = random.Random(seed); n = n or r.randrange(10, 51)
    bebas = list(range(0, 16)); basis = {28: 0x2000, 29: 0x2400}
    x = {i: r.choice([r.getrandbits(32), r.getrandbits(8), 0, 1, M - 1, 2 ** 31, 2 ** 31 - 1]) for i in range(1, 32)} | basis | {30: 1}
    m = {a: r.getrandbits(32) for a in range(0x2000, 0x2040, 4)}
    p, ulang = [], 0                                                    # baris memakai '@k' untuk 'maju k instruksi'
    bf = lambda: r.choice(bebas)
    sumber = lambda: r.choice(bebas + [28])
    while len(p) < n:
        sisa = n - len(p); q = r.random()
        if q < .22: p.append(f"{r.choice(list(R.values()))} x{bf()}, x{sumber()}, x{sumber()}")
        elif q < .42:
            k = r.choice([*I.values(), "slli", "srli", "srai"])
            p.append(f"{k} x{bf()}, x{sumber()}, {r.randrange(32) if k[:2] in ('sl', 'sr') and k[-2:] != 'ti' and k != 'sltiu' else r.choice([r.randrange(-2048, 2048), r.randrange(-4, 5)])}")
        elif q < .50: p.append(f"{r.choice(['lui', 'auipc'])} x{bf()}, {r.randrange(2 ** 20)}")
        elif q < .78:
            k, lb = r.choice([(a, b) for a, b, _ in L.values()] + [(a, b) for a, b in S.values()] * 2); b = r.choice([28, 29])
            off = r.randrange(0, 64, lb) if b == 28 else r.randrange(-1024, -960, lb)     # dua basis, daerah yang sama, offset positif dan negatif
            p.append(f"{k} x{bf()}, {off}(x{b})")
        elif q < .90 and sisa > 2: p.append(f"{r.choice([v[0] for v in B.values()])} x{sumber()}, x{r.choice([bf(), bf(), sumber()])}, @{r.randrange(1, min(sisa, 6))}")
        elif q < .94 and sisa > 2: p.append(f"jal x{bf()}, @{r.randrange(1, min(sisa, 6))}")
        elif q < .97 and sisa > 4: k = r.randrange(2, min(sisa - 1, 6)); p += ["auipc x31, 0", f"jalr x{bf()}, {4 * k}(x31)"]
        elif sisa > 6 and not ulang:                                    # satu loop terhitung, badannya lurus
            ulang = 1; isi = [f"{r.choice(['add', 'xor', 'sub'])} x{bf()}, x{bf()}, x{bf()}" for _ in range(r.randrange(1, 4))]
            p += [f"addi x30, x0, {r.randrange(2, 5)}", *isi, "addi x30, x30, -1", f"bne x30, x0, .-{4 * len(isi) + 4}"]
    if salah: p.insert(r.randrange(len(p) // 2, len(p)), r.choice(["fence", "ecall", "ebreak", ".word 0x02C282B3", "lw x5, 2(x28)", "lh x5, 1(x28)", "sw x6, 1(x28)", "sh x6, 3(x28)", "jal x5, .+6", ".word 0xFFFFFFFF"]))
    aman = lambda j: min(j + 1 if j < len(p) and p[j].startswith("jalr") else j, len(p))   # jangan mendarat di JALR tanpa AUIPC-nya: x31 basi bisa membuat loop tanpa akhir
    for i, b in enumerate(p):
        if "@" in b: p[i] = b[:b.index("@")] + f".+{4 * (aman(i + int(b[b.index('@') + 1:])) - i)}"
        elif b.startswith("jalr"):
            u = max(j for j in range(i) if p[j].startswith("auipc x31")); p[i] = b[:b.index(",") + 2] + f"{4 * (aman(u + int(b[b.index(',') + 2:b.index('(')]) // 4) - u)}(x31)"
    return Program(nama or f"acak-{seed}", "\n".join(p), x, m)


# ---------------------------------------------------------------- berkas program untuk testbench
def tulis(f, prog, tambahan=2, baris=None, jejak=None):
    """Tag: P mulai program, I isi ROM, R isi register, D isi memori data, T baris jejak, X register akhir, M memori akhir, E selesai.
    baris(j, k) boleh menambah tag khusus organisasi (jadwal siklus) sebelum E."""
    j, k = jejak or prog.jalankan(tambahan)
    f.write(f"P {prog.nama} {len(j)}\n")
    for i, (_, w) in enumerate(prog.asm): f.write(f"I {i:x} {w:08x}\n")
    awal = Keadaan(prog.x, prog.m)
    for i in range(1, 32): f.write(f"R {i:x} {awal.x[i]:08x}\n")
    for a, v in prog.m.items(): f.write(f"D {a % UKURAN // 4:x} {u32(v):08x}\n")
    for h in j:
        f.write(f"T {h['pc']:08x} {h['w']:08x} {1 << 4 - STATUS.index(h['status']):x} {h['next']:08x} {h['rd_we']:x} {h['rd']:x} {h['data']:08x} {h['baca']:x} {h['tulis']:x} {h['addr']:08x} {h['strb']:x} {h['wdata']:08x}\n")
    if baris: f.writelines(baris(j, k))
    for i in range(1, 32): f.write(f"X {i:x} {k.x[i]:08x}\n")
    for a in range(0, UKURAN, 4):
        if k.word(a) or awal.word(a): f.write(f"M {a // 4:x} {k.word(a):08x}\n")
    f.write("E 0 0\n")
    return len(j)


WAJIB = [*[f"instruksi {n}" for n in MNEMONIK], *[f"{n} {t}" for n, _ in B.values() for t in ("diambil", "tidak diambil")], "JAL link", "JAL rd=x0", "JALR link", "JALR rd=x0", *[f"{n} offset {o}" for n in ("lb", "lbu", "sb") for o in range(4)],
         *[f"{n} offset {o}" for n in ("lh", "lhu", "sh") for o in (0, 2)], "load ke x0", "sumber x0", "rd = rs1", "rd = rs2", *[f"status {s}" for s in STATUS], "store lalu load alamat sama", "belok maju", "belok mundur"]


def coverage(semua):
    """Hitung bin Bab 11.7.1 dari jejak model. semua: daftar jejak."""
    b = {n: 0 for n in WAJIB}
    for j in semua:
        terakhir = set()
        for h in j:
            t = [f"status {h['status']}"]
            if h["status"] == SUPPORTED:
                w, n, jn = h["w"], h["nama"], h["jenis"]; rd, r1, r2 = w >> 7 & 31, w >> 15 & 31, w >> 20 & 31
                t.append(f"instruksi {n}")
                if h["taken"] is not None: t.append(f"{n} {'diambil' if h['taken'] else 'tidak diambil'}")
                if jn in ("JAL", "JALR"): t.append(f"{jn} {'link' if rd else 'rd=x0'}")
                if h["ea"] is not None: t.append(f"{n} offset {h['ea'] % 4}")
                if jn == "LOAD" and not rd: t.append("load ke x0")
                if jn in ("ALU_R", "ALU_I", "BRANCH") and (not r1 or jn != "ALU_I" and not r2): t.append("sumber x0")
                if jn not in ("LUI", "AUIPC", "JAL", "BRANCH", "STORE") and rd and rd == r1: t.append("rd = rs1")
                if jn == "ALU_R" and rd and rd == r2: t.append("rd = rs2")
                if h["tulis"]: terakhir.add(h["addr"])
                if h["baca"] and h["addr"] in terakhir: t.append("store lalu load alamat sama")
                if h["next"] != h["pc"] + 4: t.append("belok maju" if h["next"] > h["pc"] else "belok mundur")
            for n in t:
                if n in b: b[n] += 1
    return b


def simpan_coverage(b, ke):
    kosong = [n for n, v in b.items() if not v]
    open(ke, "w", newline="\n").write("bin,jumlah,wajib\n" + "".join(f"{n},{v},ya\n" for n, v in b.items()))
    assert not kosong, f"coverage belum lengkap: {kosong}"
    print(f"{len(b)} bin coverage wajib terisi -> {ke}")


LIMA_SEED = [11001, 11002, 11003, 11004, 11005]
if __name__ == "__main__":
    mode, keluar, n = sys.argv[1], sys.argv[2], int((sys.argv[3:4] or ["0"])[0])
    P = dict(smoke=[A], abc=ABC, terarah=ABC + TERARAH + BERHENTI, kampanye=ABC + TERARAH + BERHENTI + [acak_program(s) for s in LIMA_SEED],
             rilis=ABC + TERARAH + BERHENTI + [DEMO] + [acak_program(s) for s in LIMA_SEED] + [acak_program(20000 + i, salah=i % 3 == 0) for i in range(n)])[mode]
    with open(keluar, "w", newline="\n") as f: j = sum(tulis(f, p) for p in P)
    print(f"{len(P)} program, {j} baris jejak acuan -> {keluar}")
    if len(sys.argv) > 4: simpan_coverage(coverage([p.jalankan()[0] for p in P]), sys.argv[4])
