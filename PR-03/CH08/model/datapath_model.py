"""Oracle rute datapath Bab 8: tabel rute HDS-DP sebagai data, ALU dan register file dari model beku Bab 4 dan 5.

Pakai: python3 CH08/model/datapath_model.py <mode> <berkas> <seed> <n> [csv coverage]
       mode: a | b | wb | rute | acak
"""
import csv, itertools, pathlib, random, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH05/model", "CH04/model")]
from alu_model import alu_model, KODE
from regfile_model import RegfileModel

M = 2 ** 32
# selector -> nama sumber. Kode yang tidak ada di tabel = ilegal.
SUMBER_A = {0: "rs1", 1: "pc"}
SUMBER_B = {0: "rs2", 1: "imm"}
SUMBER_WB = {0: "alu", 1: "pc+4", 2: "imm"}
# kelas instruksi -> (a, b, wb, tulis rd) : Tabel 8.4 buku. None = nilai tidak dipakai, selector tetap 0.
RUTE = {"OP": (0, 0, 0, 1), "OP-IMM": (0, 1, 0, 1), "LUI": (0, 1, 2, 1), "AUIPC": (1, 1, 0, 1), "JAL/JALR": (0, 1, 1, 1), "BRANCH": (0, 0, 0, 0)}


def rute(rs1, rs2, pc, imm, op, a_sel, b_sel, wb_sel):
    """Nilai di setiap titik rute, tanpa state."""
    nilai = {"rs1": rs1, "rs2": rs2, "pc": pc, "imm": imm, "pc+4": (pc + 4) % M}
    a, b = nilai.get(SUMBER_A.get(a_sel), 0), nilai[SUMBER_B[b_sel]]
    h = alu_model(a, b, op)
    nilai["alu"] = h["result"]
    wb = nilai.get(SUMBER_WB.get(wb_sel), 0)
    ilegal = int(a_sel not in SUMBER_A or wb_sel not in SUMBER_WB or h["illegal"])
    return dict(a=a, b=b, hasil=h["result"], wb=wb, ilegal=ilegal, status=(h["zero"], h["negative"], h["carry"], h["overflow"]))


def transaksi(m, rs1, rs2, rd, pc, imm, op, a_sel, b_sel, wb_sel, we):
    """Satu siklus: nilai sebelum tepi, lalu commit ke register file."""
    d1, d2 = m.baca(rs1), m.baca(rs2)
    h = rute(d1, d2, pc, imm, op, a_sel, b_sel, wb_sel)
    h.update(d1=d1, d2=d2, commit=int(we and not h["ilegal"] and rd != 0))
    m.tepi(we and not h["ilegal"], rd, h["wb"])
    return h


def tulis_pilih(mode):
    def isi(f, seed, n, _):
        r, j = random.Random(seed), 0
        tetap = [(0x11223344, 0x100), (0xB, 0xFFFFFFFC), (0, 0xFFFFFFFF), (0xFFFFFFFC, 0xFFFFFFFC), (0x80000000, 0x7FFFFFFF)]
        for x, y in tetap + [(r.getrandbits(32), r.getrandbits(32)) for _ in range(n)]:
            for s in range(2 if mode == "b" else 4):
                z = 0x33333333 if j < 40 else r.getrandbits(32)
                h = rute(x, 0, y, 0, 0, s, 0, 0) if mode == "a" else rute(0, x, 0, y, 0, 0, s, 0) if mode == "b" else None
                if mode == "wb":                          # x = hasil ALU, y = PC, z = immediate
                    v, il = {0: x, 1: (y + 4) % M, 2: z}.get(s, 0), int(s == 3)
                else:
                    v, il = h[mode], h["ilegal"]
                f.write(f"{x:08x} {y:08x} {z:08x} {s} {v:08x} {il}\n"); j += 1
        return j
    return isi


class Penulis:
    def __init__(self, f):
        self.f, self.m, self.j, self.kena = f, RegfileModel(), 0, {}

    def __call__(self, k, rs1, rs2, rd, pc, imm, op, a, b, wb, we):
        imm %= M
        h = transaksi(self.m, rs1, rs2, rd, pc, imm, op, a, b, wb, we)
        self.f.write(f"{rs1:02x} {rs2:02x} {rd:02x} {pc:08x} {imm:08x} {op:x} {a} {b} {wb} {we} {h['d1']:08x} {h['d2']:08x} {h['a']:08x} {h['b']:08x} {h['hasil']:08x} {h['wb']:08x} "
                     f"{''.join(map(str, h['status']))}{h['ilegal']}{h['commit']} {k}\n")
        self.j += 1
        if k != "init":
            al = "rd=x0" if rd == 0 else "rd=rs1" if rd == rs1 else "rd=rs2" if rd == rs2 else "beda"
            sa, sb, sw = SUMBER_A.get(a, "ilegal"), SUMBER_B[b], SUMBER_WB.get(wb, "ilegal")
            for bin_ in [("ALU-A", sa), ("ALU-B", sb), ("WB", sw), ("alias", al), ("we", we), ("A x B", f"{sa} x {sb}"), ("WB x we", f"{sw} x {we}"), ("alias x WB", f"{al} x {sw}")] + \
                    ([("operasi x rute", f"{op} x {sa},{sb}")] if op < 10 and sa != "ilegal" else []) + ([("ALU", "operasi ilegal")] if op > 9 else []) + \
                    ([("PC + imm", "positif" if imm < M // 2 else "bit tanda 1")] if (a, b) == (1, 1) else []):
                self.kena[bin_] = self.kena.get(bin_, 0) + 1
        return h

    def init(self, isi, r):
        for i in range(1, 32):                            # diisi lewat rute LUI: immediate langsung ke rd
            self("init", 0, 0, i, 0, isi.get(i, r.getrandbits(32)), 0, 0, 1, 2, 1)


def tulis_rute(f, seed, n, cov):
    """Mini-project Tabel 8.9, tiap rute wajib, alias, lalu acak pendek."""
    r, p = random.Random(seed), Penulis(f)
    p.init({5: 7, 12: 11, 6: 3}, r)
    ADD = KODE["ADD"]
    p("1-add", 5, 12, 7, 0x100, 0, ADD, 0, 0, 0, 1);              p("2-addi", 7, 3, 8, 0x104, 4, ADD, 0, 1, 0, 1)
    p("3-auipc", 5, 12, 9, 0x1000, 0x12000, ADD, 1, 1, 0, 1);     p("4-lui", 5, 12, 10, 0x10C, 0x12345000, ADD, 0, 1, 2, 1)
    p("5-link", 5, 12, 1, 0x200, 0x40, ADD, 0, 1, 1, 1);          p("6-add-rd=rs1", 5, 6, 5, 0x204, 0, ADD, 0, 0, 0, 1)
    p("6b-baca-x5", 5, 6, 0, 0x208, 0, ADD, 0, 0, 0, 0);          p("7-tulis-x0", 5, 6, 0, 0x208, 0, ADD, 0, 0, 0, 1)
    p("7b-baca-x0", 0, 6, 11, 0x20C, 0, ADD, 0, 0, 0, 0);         p("8-wb-ilegal", 5, 6, 13, 0x20C, 0, ADD, 0, 0, 3, 1)
    p("8b-baca-x13", 13, 6, 0, 0x210, 0, ADD, 0, 0, 0, 0);        p("9-a-ilegal", 5, 6, 13, 0x210, 0, ADD, 2, 0, 0, 1)
    p("9b-alu-ilegal", 5, 6, 13, 0x214, 0, 12, 0, 0, 0, 1);       p("10-add-rd=rs2", 5, 6, 6, 0x218, 0, ADD, 0, 0, 0, 1)
    p("10b-baca-x6", 6, 5, 0, 0x21C, 0, ADD, 0, 0, 0, 0);         p("11-addi-negatif", 12, 1, 14, 0x21C, -1, ADD, 0, 1, 0, 1)
    p("12-branch-tanpa-tulis", 5, 6, 13, 0x220, 0x40, ADD, 0, 0, 0, 0)
    for nama, op in KODE.items():
        for k, (a, b, wb, we) in RUTE.items():
            p(f"{nama.lower()}-{k.lower()}", r.randrange(1, 32), r.randrange(1, 32), r.randrange(1, 32), r.getrandbits(30) * 4, r.randrange(-2048, 2048), op, a, b, wb, we)
    return p.j


def tulis_acak(f, seed, n, cov):
    r, p = random.Random(seed), Penulis(f)
    p.init({5: 7, 12: 11, 6: 3}, r)
    p("rute-op", 5, 12, 7, 0x100, 0x55, 0, 0, 0, 0, 1); p("rute-opimm", 5, 12, 7, 0x104, 12, 0, 0, 1, 0, 1); p("rute-auipc", 5, 12, 9, 0x1000, 0x12000, 0, 1, 1, 0, 1)
    p("rute-lui", 5, 12, 10, 0x10C, 0x12345000, 0, 0, 1, 2, 1); p("rute-link", 5, 12, 1, 0x200, 0x40, 0, 0, 1, 1, 1)
    p("alias-rs1", 5, 6, 5, 0x204, 0, 0, 0, 0, 0, 1); p("alias-rs2", 5, 6, 6, 0x204, 0, 0, 0, 0, 0, 1); p("tulis-x0", 5, 6, 0, 0x208, 0, 0, 0, 0, 0, 1); p("baca-x0", 0, 0, 2, 0x208, 0, 0, 0, 0, 0, 0)
    p("wb-ilegal", 5, 6, 13, 0x20C, 0, 0, 0, 0, 3, 1)
    for op, a, b, wb, we in itertools.product(range(10), (0, 1), (0, 1), (0, 1, 2), (0, 1)):
        p("silang", r.randrange(32), r.randrange(32), r.randrange(32), r.getrandbits(30) * 4, r.getrandbits(32), op, a, b, wb, we)
    for _ in range(n):
        s1, s2 = r.randrange(32), r.randrange(32)
        rd = r.choice([0, s1, s2, r.randrange(32), r.randrange(32), r.randrange(32)])
        sah = r.random() < 0.8
        p("acak", s1, s2, rd, r.getrandbits(30) * 4, r.choice([r.randrange(-2048, 2048), r.getrandbits(20) * 4096]), r.randrange(10) if sah else r.randrange(16),
          r.randrange(2) if sah else r.randrange(4), r.randrange(2), r.randrange(3) if sah else r.randrange(4), int(r.random() < 0.7))
    wajib = [("ALU-A", x) for x in ("rs1", "pc", "ilegal")] + [("ALU-B", x) for x in ("rs2", "imm")] + [("WB", x) for x in ("alu", "pc+4", "imm", "ilegal")] + [("alias", x) for x in ("rd=rs1", "rd=rs2", "rd=x0", "beda")] + \
            [("we", 0), ("we", 1), ("ALU", "operasi ilegal"), ("PC + imm", "positif"), ("PC + imm", "bit tanda 1")] + [("A x B", f"{x} x {y}") for x in ("rs1", "pc") for y in ("rs2", "imm")] + \
            [("WB x we", f"{x} x {y}") for x in ("alu", "pc+4", "imm", "ilegal") for y in (0, 1)] + [("alias x WB", f"{x} x {y}") for x in ("rd=rs1", "rd=rs2", "rd=x0", "beda") for y in ("alu", "pc+4", "imm")] + \
            [("operasi x rute", f"{o} x {x},{y}") for o in range(10) for x in ("rs1", "pc") for y in ("rs2", "imm")]
    with open(cov, "w", newline="") as g:
        c = csv.writer(g, lineterminator="\n"); c.writerow(["kelompok", "bin", "jumlah"]); c.writerows([*b, p.kena.get(b, 0)] for b in wajib)
    kosong = [b for b in wajib if not p.kena.get(b)]
    print(f"coverage: {len(wajib) - len(kosong)}/{len(wajib)} bin wajib terisi -> {cov}")
    if kosong:
        sys.exit(f"bin kosong: {kosong}")
    return p.j


if __name__ == "__main__":
    mode, keluar, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with open(keluar, "w", newline="\n") as f:
        j = dict(a=tulis_pilih("a"), b=tulis_pilih("b"), wb=tulis_pilih("wb"), rute=tulis_rute, acak=tulis_acak)[mode](f, seed, n, *(sys.argv[5:6] or [None]))
    print(f"{j} vektor -> {keluar} (seed {seed})")
