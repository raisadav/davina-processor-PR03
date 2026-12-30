"""Model decode dan encoder RV32I, diturunkan dari tabel format (bukan dari urutan kontrol RTL).

Instruksi diperlakukan sebagai TEKS biner 32 karakter: s[0] adalah bit 31. Encoder menyusun teks dari
nilai integer; harapan immediate adalah integer itu sendiri. Encoder dicek silang dengan assembler GNU
di CH06/model/silang_gnu.py.
"""
import pathlib, random, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH04/model", "CH05/model")]
from alu_model import alu_model, KODE
from regfile_model import RegfileModel

OP, OP_IMM, LOAD, STORE, BRANCH, LUI, AUIPC, JAL, JALR = 0x33, 0x13, 0x03, 0x23, 0x63, 0x37, 0x17, 0x6F, 0x67
JENIS = {"I": 0, "S": 1, "B": 2, "U": 3, "J": 4}
RENTANG = {"I": (-2048, 2047, 1), "S": (-2048, 2047, 1), "B": (-4096, 4094, 2), "U": (-2 ** 31, 2 ** 31 - 4096, 4096), "J": (-2 ** 20, 2 ** 20 - 2, 2)}
TABEL_OP = {("0000000", "000"): "ADD", ("0100000", "000"): "SUB", ("0000000", "111"): "AND", ("0000000", "110"): "OR",
            ("0000000", "100"): "XOR", ("0000000", "001"): "SLL", ("0000000", "101"): "SRL", ("0100000", "101"): "SRA",
            ("0000000", "010"): "SLT", ("0000000", "011"): "SLTU"}
TABEL_IMM = {"000": "ADD", "010": "SLT", "011": "SLTU", "100": "XOR", "110": "OR", "111": "AND"}
KODE_R = {n: k for k, n in TABEL_OP.items()}


def biner(x, n):
    return format(x % 2 ** n, f"0{n}b")


def fields(w):
    s = biner(w, 32)
    pot = lambda hi, lo: int(s[31 - hi:32 - lo], 2)
    return dict(opcode=pot(6, 0), rd=pot(11, 7), funct3=pot(14, 12), rs1=pot(19, 15), rs2=pot(24, 20), funct7=pot(31, 25))


# ---- encoder: susun teks biner dari nilai -------------------------------------------------
def enc_r(nama, rd, rs1, rs2):
    f7, f3 = KODE_R[nama]
    return int(f7 + biner(rs2, 5) + biner(rs1, 5) + f3 + biner(rd, 5) + biner(OP, 7), 2)


def enc_i(imm, rd=0, rs1=0, f3=0, opc=OP_IMM):
    return int(biner(imm, 12) + biner(rs1, 5) + biner(f3, 3) + biner(rd, 5) + biner(opc, 7), 2)


def enc_s(imm, rs1=0, rs2=0, f3=2, opc=STORE):
    b = biner(imm, 12)
    return int(b[:7] + biner(rs2, 5) + biner(rs1, 5) + biner(f3, 3) + b[7:] + biner(opc, 7), 2)


def enc_b(imm, rs1=0, rs2=0, f3=0, opc=BRANCH):
    b = biner(imm, 13)                       # b[0] = bit 12 ... b[12] = bit 0 (selalu nol)
    return int(b[0] + b[2:8] + biner(rs2, 5) + biner(rs1, 5) + biner(f3, 3) + b[8:12] + b[1] + biner(opc, 7), 2)


def enc_u(imm, rd=0, opc=LUI):
    return int(biner(imm, 32)[:20] + biner(rd, 5) + biner(opc, 7), 2)


def enc_j(imm, rd=0, opc=JAL):
    b = biner(imm, 21)                       # b[0] = bit 20 ... b[20] = bit 0 (selalu nol)
    return int(b[0] + b[10:20] + b[9] + b[1:9] + biner(rd, 5) + biner(opc, 7), 2)


# ---- decoder immediate: dipakai notebook, bukan sumber harapan RTL -------------------------
PETA = {"I": range(31, 19, -1), "S": [*range(31, 24, -1), *range(11, 6, -1)], "B": [31, 7, *range(30, 24, -1), *range(11, 7, -1), None],
        "U": [*range(31, 11, -1), *[None] * 12], "J": [31, *range(19, 11, -1), 20, *range(30, 20, -1), None]}


def immediate(w, fmt):
    """Nilai signed; bobot bit teratas negatif (komplemen dua)."""
    s, peta = biner(w, 32), list(PETA[fmt])
    bit = [0 if p is None else int(s[31 - p]) for p in peta]
    n = len(bit)
    return -bit[0] * 2 ** (n - 1) + sum(b * 2 ** (n - 1 - i) for i, b in enumerate(bit) if i)


def decode_aritmetika(opcode, f3, f7):
    """-> (nama operasi atau None, b_imm, valid, illegal)"""
    a, b = biner(f7, 7), biner(f3, 3)
    if opcode == OP:
        nama = TABEL_OP.get((a, b))
    elif opcode == OP_IMM:
        nama = TABEL_OP.get((a, b)) if b in ("001", "101") else TABEL_IMM[b]
    else:
        return None, 0, 0, 0
    return nama, int(opcode == OP_IMM), int(nama is not None), int(nama is None)


# (nama, kata, format) : sepuluh lebih kata terkontrol, enam format
CONTOH = [("add_x7_x5_x12", 0x00C283B3, "R"), ("sub_x7_x5_x12", 0x40C283B3, "R"), ("add_x1_x2_x3", 0x003100B3, "R"),
          ("addi_x5_x5_-1", 0xFFF28293, "I"), ("addi_x0_x0_0", 0x00000013, "I"), ("lw_x1_0(x2)", 0x00012083, "I"),
          ("sw_x1_4(x2)", 0x00112223, "S"), ("beq_x1_x2_+16", enc_b(16, 1, 2), "B"), ("bne_x1_x2_-4", enc_b(-4, 1, 2, 1), "B"),
          ("lui_x5_0x12345", enc_u(0x12345000, 5), "U"), ("jal_x1_+2048", enc_j(2048, 1), "J"), ("jal_x0_-4", enc_j(-4, 0), "J")]


def tulis_fields(f, seed, n):
    r = random.Random(seed)
    kata = [(k, w) for k, w, _ in CONTOH]
    kata += [(f"{k}^bit{b}", w ^ 2 ** b) for k, w, _ in CONTOH[:3] for b in range(32)]
    kata += [("acak", r.getrandbits(32)) for _ in range(n)]
    for k, w in kata:
        x = fields(w)
        f.write(f"{w:08x} {x['opcode']:02x} {x['rd']:02x} {x['funct3']:x} {x['rs1']:02x} {x['rs2']:02x} {x['funct7']:02x} {k}\n")
    return len(kata)


def tulis_imm(f, seed, n):
    r, j = random.Random(seed), 0
    enc = {"I": lambda v: enc_i(v, r.randrange(32), r.randrange(32), r.randrange(8)), "S": lambda v: enc_s(v, r.randrange(32), r.randrange(32), r.randrange(8)),
           "B": lambda v: enc_b(v, r.randrange(32), r.randrange(32), r.randrange(8)), "U": lambda v: enc_u(v, r.randrange(32)), "J": lambda v: enc_j(v, r.randrange(32))}
    for fmt, (lo, hi, langkah) in RENTANG.items():
        satu_bit = [2 ** b for b in range(32) if langkah <= 2 ** b <= hi]
        nilai = [lo, lo + langkah, -langkah, 0, langkah, hi - langkah, hi] + satu_bit + [r.randrange(lo, hi + 1, langkah) for _ in range(n)]
        for v in nilai:
            f.write(f"{enc[fmt](v):08x} {JENIS[fmt]} {v % 2 ** 32:08x} 0 {fmt}:{v}\n"); j += 1
    for k in (5, 6, 7):
        for _ in range(20):
            f.write(f"{r.getrandbits(32):08x} {k} 00000000 1 jenis-ilegal\n"); j += 1
    return j


def tulis_decode(f, *_):
    for opc in range(128):
        for f3 in range(8):
            for f7 in range(128):
                nama, b_imm, v, il = decode_aritmetika(opc, f3, f7)
                f.write(f"{opc:02x} {f3} {f7:02x} {KODE[nama] if nama else 0:x} {b_imm} {v} {il}\n")
    return 2 ** 17


REG = {5: 7, 12: 11, 1: 5, 2: 3, 3: 0xFFFFFFFF, 4: 0x80000000, 10: 0x20, 11: 4}


def tulis_slice(f, seed, n):
    r, m, j = random.Random(seed), RegfileModel(), 0

    def baris(we, wa, wd, w, k):
        nonlocal j
        x = fields(w)
        nama, b_imm, v, il = decode_aritmetika(x["opcode"], x["funct3"], x["funct7"])
        op, a, b = KODE[nama] if nama else 0, m.baca(x["rs1"]) or 0, m.baca(x["rs2"]) or 0
        h = alu_model(a, b, op)
        f.write(f"{we} {wa:02x} {wd:08x} {w:08x} {x['rd']:02x} {op:x} {b_imm}{v}{il}{int(v and not b_imm)} {a:08x} {b:08x} {h['result']:08x} "
                f"{h['zero']}{h['negative']}{h['carry']}{h['overflow']}{h['illegal']} {k}\n")
        m.tepi(we, wa, wd); j += 1

    for i in range(1, 32):
        baris(1, i, REG.get(i, r.getrandbits(32)), 0x13, "init")
    baris(0, 0, 0, 0x00C283B3, "jangkar-add")
    baris(0, 0, 0, 0x40C283B3, "jangkar-sub")
    for nama in KODE_R:
        baris(0, 0, 0, enc_r(nama, 7, 4 if nama in ("SRL", "SRA", "SLT", "SLTU") else 5, 11 if nama[0] == "S" else 12), nama.lower())
    baris(0, 0, 0, enc_r("ADD", 9, 0, 3), "x0-rs1")
    baris(0, 0, 0, enc_r("SUB", 0, 5, 0), "rd-x0")
    baris(0, 0, 0, enc_r("SLL", 6, 1, 10), "geser-32=0")
    baris(0, 0, 0, enc_i(-1, 5, 5), "op-imm")
    baris(0, 0, 0, 0x00012083, "load")
    baris(0, 0, 0, 0x00112223, "store")
    baris(0, 0, 0, 0x02C283B3, "f7-ilegal")
    baris(0, 0, 0, enc_i(0x201, 7, 5, 1), "slli-ilegal")
    for _ in range(n):
        p = r.random()
        w = enc_r(r.choice(list(KODE_R)), r.randrange(32), r.randrange(32), r.randrange(32)) if p < 0.7 else r.getrandbits(25) * 128 + r.choice([OP, OP_IMM, LOAD, STORE, BRANCH, LUI, JAL])
        baris(int(r.random() < 0.4), r.randrange(32), r.getrandbits(32), w, "acak")
    return j


if __name__ == "__main__":
    mode, keluar, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with open(keluar, "w", newline="\n") as f:
        j = dict(fields=tulis_fields, imm=tulis_imm, decode=tulis_decode, slice=tulis_slice)[mode](f, seed, n)
    print(f"{j} vektor -> {keluar} (seed {seed})")
