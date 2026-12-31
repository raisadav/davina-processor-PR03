"""Oracle load/store Bab 10. Memori dipandang sebagai deretan BYTE; word hanya cara port melihatnya.

Tidak memakai geseran atau topeng seperti RTL: load = potong beberapa byte lalu baca little-endian,
store = tulis beberapa byte lalu lihat byte mana yang berubah.

Pakai: python3 CH10/model/memori_model.py <mode> <berkas> <seed> <n> [awalan]
       mode: decode | muat | simpan | port | acak | program
       acak dan program juga menulis <awalan>_awal.hex dan <awalan>_akhir.hex (4096 word), program menulis <awalan>_rom.hex
"""
import pathlib, random, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH09/model", "CH08/model", "CH07/model", "CH06/model", "CH05/model", "CH04/model")]
from inti_model import *
import inti_model

MUAT = {0: ("LB", 1, True), 1: ("LH", 2, True), 2: ("LW", 4, True), 4: ("LBU", 1, False), 5: ("LHU", 2, False)}
SIMPAN = {0: ("SB", 1), 1: ("SH", 2), 2: ("SW", 4)}
F3M = {n: k for k, (n, *_) in {**MUAT}.items()} | {n: k for k, (n, _) in SIMPAN.items()}
LEBAR = {0: 1, 1: 2, 2: 4}
UKURAN = 2 ** 14                       # memori pengajaran 16 KiB; alamat di atasnya berulang


def alamat_efektif(rs1, imm):
    return (rs1 + imm) % M


def rata(alamat, lebar):
    return alamat % lebar == 0


def muat_byte(word, offset, lebar, bertanda):
    """word sebagai 4 byte little-endian; byte di luar word dianggap nol (hanya terjadi pada akses yang ditolak)."""
    b = word.to_bytes(4, "little") + bytes(4)
    return int.from_bytes(b[offset:offset + lebar], "little", signed=bertanda) % M


def simpan_byte(rs2, offset, lebar):
    """-> (wdata, wstrb) yang menaruh `lebar` byte rendah rs2 mulai dari jalur `offset`."""
    jalur, isi = [0] * 4, [0] * 4
    for i, b in enumerate(rs2.to_bytes(4, "little")[:lebar]):
        if offset + i < 4:
            isi[offset + i], jalur[offset + i] = b, 1
    return int.from_bytes(bytes(isi), "little"), sum(j << i for i, j in enumerate(jalur))


def decode_memori(opcode, f3):
    """-> is_load, is_store, size, unsigned, supported, illegal"""
    if opcode == LOAD:
        k = MUAT.get(f3)
        return (1, 0, {1: 0, 2: 1, 4: 2}[k[1]], int(not k[2] and k[1] < 4), 1, 0) if k else (1, 0, 0, 0, 0, 1)
    if opcode == STORE:
        k = SIMPAN.get(f3)
        return (0, 1, {1: 0, 2: 1, 4: 2}[k[1]], 0, 1, 0) if k else (0, 1, 0, 0, 0, 1)
    return 0, 0, 0, 0, 0, 0


class IntiMemori(Inti):
    """Inti Bab 9 ditambah memori byte. Instruksi non-memori memakai Inti.langkah() apa adanya."""

    def __init__(self, awal=None, pc=0):
        super().__init__(pc)
        self.m = bytearray(awal) if awal else bytearray(UKURAN)

    def word(self, a):
        a = a % UKURAN // 4 * 4
        return int.from_bytes(self.m[a:a + 4], "little")

    def langkah(self, w):
        x = fields(w)
        ld, st, size, uns, sah, cacat = decode_memori(x["opcode"], x["funct3"])
        tahu1, tahu2, d1, d2, pc = x["rs1"] in self.r, x["rs2"] in self.r, self.baca(x["rs1"]), self.baca(x["rs2"]), self.pc
        diam = dict(ld=ld, st=st, size=size, tolak=0, baca=0, tulis_mem=0, addr=0, wdata=0, wstrb=0, rdata=0)
        if not (ld or st):
            h = super().langkah(w)
            h.update(diam, tahu1=tahu1, tahu2=tahu2, sup=int(h["k"]["supported"] and not h["ilegal"]), dfr=h["k"]["deferred"], ill=h["ilegal"], addr=h["alu"] // 4 * 4)
            return h
        k, kelas = kontrol(x["opcode"], x["funct3"])                    # Bab 9 harus tetap menjawab "deferred"
        assert k["deferred"] and not k["rf_we"]
        imm = immediate(w, "I" if ld else "S")
        ea, lebar = alamat_efektif(d1, imm), LEBAR[size]
        lurus = rata(ea, lebar)
        boleh = bool(sah and lurus)
        h = dict(w=w, pc=pc, kelas=kelas, k=k, imm=imm % M, rs1=x["rs1"], rs2=x["rs2"], rd=x["rd"], d1=d1, d2=d2, a=d1, b=imm % M, alu=ea, wb=ea, next=(pc + 4) % M, taken=0, redirect=0,
                 misaligned=0, ilegal=cacat, commit=int(boleh), tulis=0, tahu1=tahu1, tahu2=tahu2, sup=int(boleh), dfr=0, ill=cacat)
        h.update(diam, tolak=int(sah and not lurus), addr=ea // 4 * 4)
        if boleh and ld:
            v = muat_byte(self.word(ea), ea % 4, lebar, not uns)
            assert v == int.from_bytes(bytes(self.m[(ea + i) % UKURAN] for i in range(lebar)), "little", signed=not uns) % M
            h.update(baca=1, rdata=self.word(ea), wb=v)
            if x["rd"]:
                self.r[x["rd"]] = v; h["tulis"] = 1
        if boleh and st:
            wd, sb = simpan_byte(d2, ea % 4, lebar)
            lama = self.word(ea)
            for i in range(lebar):
                self.m[(ea + i) % UKURAN] = d2 >> 8 * i & 255
            campur = sum((wd if sb >> i & 1 else lama) & 255 << 8 * i for i in range(4))
            assert campur == self.word(ea)                              # wdata+wstrb harus setara dengan menulis byte satu per satu
            h.update(tulis_mem=1, wdata=wd, wstrb=sb)
        if boleh:
            self.pc = h["next"]
        return h


def baris_mem(h, nama, c):
    k = h["k"]; mem = h["ld"] or h["st"]
    tak = dict(d1=not h["tahu1"], d2=not h["tahu2"], a=not h["tahu1"] and not k["alu_a_sel"], b=not h["tahu2"] and not k["alu_b_sel"] and not mem)
    tak["alu"] = tak["a"] or tak["b"]; tak["wb"] = tak["alu"] and not k["wb_sel"]
    assert not (tak["wb"] and h["tulis"]) and not (mem and tak["alu"]) and not (h["tulis_mem"] and tak["d2"]), "register yang belum diisi dipakai program"
    d1, d2, a, b, alu_, wb = ("x" * 8 if tak[n] else f"{h[n]:08x}" for n in ("d1", "d2", "a", "b", "alu", "wb"))
    return (f"{h['w']:08x} {h['pc']:08x} {kemas(k):05x} {h['imm']:08x} {d1} {d2} {a} {b} {alu_} {wb} {h['next']:08x} {h['taken']}{h['redirect']}{h['misaligned']}{h['commit']}{h['tulis']} "
            f"{h['sup']}{h['dfr']}{h['ill']}{h['tolak']}{h['baca']}{h['tulis_mem']} {h['addr']:08x} {h['wdata']:08x} {h['wstrb']:04b} {c.word(h['addr']):08x} {nama}\n")


def tulis_decode(f, *_):
    for opc in range(128):
        for f3 in range(8):
            ld, st, sz, u, s, i = decode_memori(opc, f3)
            n = (MUAT.get(f3, ("LOAD?",))[0] if ld else SIMPAN.get(f3, ("STORE?",))[0] if st else "lain")
            f.write(f"{opc:02x} {f3} {ld}{st} {sz} {u}{s}{i} {n}\n")
    return 1024


def tulis_muat(f, seed, n, _):
    r, j = random.Random(seed), 0
    kata = [0xA1B2C3D4, 0x0000007F, 0x80000000, 0x00000080, 0x00007FFF, 0x80000000, 0x00008000, 0x7FFF0000, 0x89ABCDEF, 0xFFFFFFFF, 0, 0x807F7F80] + [r.getrandbits(32) for _ in range(n)]
    for w in kata:
        for sz in range(4):
            for u in (0, 1):
                for off in range(4):
                    v = muat_byte(w, off, LEBAR[sz], not u) if sz < 3 else 0
                    if sz == 2: v = w
                    sah = sz < 3 and not (sz == 2 and u) and rata(off, LEBAR[sz])
                    n_ = next(k for k, l, t in MUAT.values() if l == LEBAR[sz] and t == (not u)) if sah else "ditolak"
                    f.write(f"{w:08x} {off} {sz} {u} {v:08x} {n_}\n"); j += 1
    return j


def tulis_simpan(f, seed, n, _):
    r, j = random.Random(seed), 0
    for d in [0xA1B2C3D4, 0x11223344, 0x000000D4, 0xFFFFFFFF, 0, 0x80000001] + [r.getrandbits(32) for _ in range(n)]:
        for sz in range(4):
            for off in range(4):
                wd, sb = simpan_byte(d, 0 if sz == 2 else off, LEBAR[sz]) if sz < 3 else (0, 0)
                f.write(f"{d:08x} {off} {sz} {wd:08x} {sb:04b} {SIMPAN[sz][0] if sz < 3 and rata(off, LEBAR[sz]) else 'ditolak'}\n"); j += 1
    return j


def tulis_port(f, seed, n, _):
    r, j = random.Random(seed), 0
    for atas in [0, 0x2000, 0xFFFFFFFC, 0x7FFFFFFC] + [r.getrandbits(30) * 4 for _ in range(n)]:
        for ld, st in ((1, 0), (0, 1), (0, 0)):
            for s in (0, 1):
                for sz in range(4):
                    for off in range(4):
                        lurus = sz < 3 and rata(off, LEBAR[sz]); akses = s and (ld or st)
                        f.write(f"{atas + off:08x} {ld}{st}{s} {sz} {atas:08x} {int(akses and ld and lurus)}{int(akses and st and lurus)}{int(akses and not lurus)}\n"); j += 1
    return j


def citra(m):
    return "".join(f"{int.from_bytes(m[i:i + 4], 'little'):08x}\n" for i in range(0, UKURAN, 4))


DATA = 0x2000
ISI = {5: DATA, 6: 0xA1B2C3D4, 7: 0xFFFFFFFC, 8: 4, 9: DATA + 0x100, 12: 11, 13: DATA + 1, 14: DATA + 2, 15: DATA + 3, 16: DATA + 0x7FC, 17: 0x80}
WORD_AWAL = {0x2000: 0x8000007F, 0x2004: 0x80007FFF, 0x2008: 0x89ABCDEF, 0x200C: 0xA1B2C3D4}


def l(n, rd, off, rs1): return enc_i(off, rd, rs1, F3M[n], LOAD)
def s(n, rs2, off, rs1): return enc_s(off, rs1, rs2, F3M[n])


TERARAH = [("lb-lane0", l("LB", 10, 0, 5)), ("lb-lane3", l("LB", 10, 3, 5)), ("lbu-lane3", l("LBU", 11, 3, 5)), ("lb-lane1", l("LB", 10, 13, 5)), ("lb-lane2", l("LB", 10, 14, 5)), ("lbu-lane0", l("LBU", 11, 12, 5)), ("lbu-lane1", l("LBU", 11, 13, 5)),
           ("lbu-lane2", l("LBU", 11, 14, 5)), ("lh-rendah", l("LH", 10, 4, 5)), ("lh-tinggi", l("LH", 10, 6, 5)), ("lhu-tinggi", l("LHU", 11, 6, 5)), ("lhu-rendah", l("LHU", 11, 12, 5)), ("lw", l("LW", 10, 8, 5)),
           ("lw-misaligned-1", l("LW", 10, 1, 5)), ("lw-misaligned-2", l("LW", 10, 2, 5)), ("lw-misaligned-3", l("LW", 10, 3, 5)), ("lh-misaligned-1", l("LH", 10, 1, 5)), ("lhu-misaligned-3", l("LHU", 10, 3, 5)), ("lw-ke-x0", l("LW", 0, 8, 5)), ("lb-ke-x0", l("LB", 0, 3, 5)),
           ("sb-lane0", s("SB", 6, 0, 9)), ("sb-lane1", s("SB", 6, 1, 9)), ("sb-lane2", s("SB", 6, 2, 9)), ("sb-lane3", s("SB", 6, 3, 9)), ("lw-baca-ulang-sb", l("LW", 10, 0, 9)), ("sh-rendah", s("SH", 6, 4, 9)), ("sh-tinggi", s("SH", 6, 6, 9)), ("lw-baca-ulang-sh", l("LW", 10, 4, 9)),
           ("sw", s("SW", 6, 8, 9)), ("lw-baca-ulang-sw", l("LW", 10, 8, 9)), ("sw-misaligned-2", s("SW", 6, 2, 9)), ("sh-misaligned-1", s("SH", 6, 1, 9)), ("lw-sesudah-ditolak", l("LW", 10, 0, 9)),
           ("offset-negatif-lw", l("LW", 10, -0x100, 9)), ("offset-negatif-sw", s("SW", 12, -4, 9)), ("offset--2048", l("LBU", 11, -2048, 9)), ("offset-+2047", s("SB", 6, 2047, 9)), ("wrap-maju", s("SW", 6, 8, 7)), ("wrap-mundur", l("LW", 10, -8, 8)), ("wrap-baca", l("LW", 10, 4, 0)),
           ("load-f3-011", l("LW", 10, 0, 5) | 0x1000), ("load-f3-110", enc_i(0, 10, 5, 6, LOAD)), ("load-f3-111", enc_i(0, 10, 5, 7, LOAD)), *[(f"store-f3-{x:03b}", enc_s(0, 5, 6, x)) for x in range(3, 8)],
           ("fence", FENCE), ("ecall", ECALL), ("add", enc_r("ADD", 18, 5, 12)), ("jal", enc_j(0x40, 19)), ("branch", enc_b(0x20, 5, 12, 1)), ("load-rd=rs1", l("LW", 14, 0, 5)), ("load-lalu-pakai", enc_i(1, 20, 14))]


def acak_memori(r, c, panas):
    n = r.choice(["LB", "LH", "LW", "LBU", "LHU", "SB", "SH", "SW", "SB", "SH", "SW"])
    lebar = {"B": 1, "H": 2, "W": 4}[n[1]]
    a, off = r.randrange(32), r.randrange(-2048, 2048)
    if panas and r.random() < .5:                                       # kejar alamat yang baru ditulis supaya load membaca hasil store
        t = r.choice(panas) + r.choice([0, 0, 1, 2, 3])
        for coba in r.sample(range(32), 32):
            d = (t - c.baca(coba) + UKURAN // 2) % UKURAN - UKURAN // 2
            if -2048 <= d < 2048: a, off = coba, d; break
    if r.random() < .8:
        off -= (c.baca(a) + off) % lebar
        if off < -2048: off += lebar
    if n[0] == "L": return l(n, r.choice([0, a, r.randrange(32), r.randrange(32), r.randrange(32)]), off, a)
    return s(n, r.randrange(32), off, a)


def tulis_acak(f, seed, n, awalan):
    r = random.Random(seed)
    m = bytearray(r.choice([r.getrandbits(8), r.getrandbits(8), 0x7F, 0x80, 0xFF, 0]) for _ in range(UKURAN))
    for a, v in WORD_AWAL.items(): m[a:a + 4] = v.to_bytes(4, "little")
    open(f"{awalan}_awal.hex", "w", newline="\n").write(citra(m))
    c = IntiMemori(m); j = 0; panas = []; bin_ = {}
    for i in range(1, 32):
        for w in muat(i, ISI.get(i, r.choice([r.getrandbits(32), r.choice(BATAS)]))):
            f.write(baris_mem(c.langkah(w), "init", c)); j += 1
    for i in range(len(TERARAH) + n):
        if i < len(TERARAH): k, w = TERARAH[i]
        else: k, w = "acak", acak_memori(r, c, panas) if r.random() < .55 else r.choice([enc_i(r.randrange(-2048, 2048), r.randrange(32), r.randrange(32), r.choice([3, 6, 7]), LOAD), enc_s(0, 5, 6, r.randrange(3, 8))]) if r.random() < .06 else acak_instruksi(r)
        h = c.langkah(w)
        if h["tulis_mem"]: panas = (panas + [h["addr"]])[-8:]
        catat(bin_, h)
        f.write(baris_mem(h, k, c)); j += 1
    open(f"{awalan}_akhir.hex", "w", newline="\n").write(citra(c.m))
    simpan_coverage(bin_, f"{awalan}_coverage.csv")
    return j


WAJIB = [*[f"{n} offset {o}" for n in ("LB", "LBU", "SB") for o in range(4)], *[f"{n} offset {o}" for n in ("LH", "LHU", "SH") for o in (0, 2)], "LW offset 0", "SW offset 0", *[f"{n} ditolak offset {o}" for n in ("LH", "LHU", "SH") for o in (1, 3)],
         *[f"{n} ditolak offset {o}" for n in ("LW", "SW") for o in (1, 2, 3)], *[f"{n} bit tanda {b}" for n in ("LB", "LBU", "LH", "LHU") for b in (0, 1)], "offset negatif", "offset positif", "alamat melewati 2^32", "load ke x0", "load rd=rs1", "LOAD funct3 ilegal", "STORE funct3 ilegal",
         *[f"kelas {k}" for k in ("OP", "OP-IMM", "LUI", "AUIPC", "JAL", "JALR", "BRANCH", "MISC-MEM", "SYSTEM")], "status supported", "status deferred", "status illegal", "status misaligned"]


def catat(b, h):
    def t(n): b[n] = b.get(n, 0) + 1
    if h["ld"] or h["st"]:
        n = (MUAT if h["ld"] else SIMPAN).get(fields(h["w"])["funct3"], (None,))[0]
        if n is None: t(("LOAD" if h["ld"] else "STORE") + " funct3 ilegal")
        else:
            t(f"{n} {'ditolak ' if h['tolak'] else ''}offset {h['alu'] % 4}")
            if n in ("LB", "LBU", "LH", "LHU") and h["baca"]: t(f"{n} bit tanda {h['rdata'] >> (8 * (h['alu'] % 4) + (7 if n[1] == 'B' else 15)) & 1}")
            t("offset negatif" if h["imm"] >> 31 else "offset positif")
            if h["d1"] + signed(h["imm"]) not in range(M): t("alamat melewati 2^32")
            if h["baca"] and h["rd"] == 0: t("load ke x0")
            if h["baca"] and h["rd"] == h["rs1"]: t("load rd=rs1")
    else: t(f"kelas {h['kelas']}")
    t("status " + ("supported" if h["sup"] else "deferred" if h["dfr"] else "illegal" if h["ill"] else "misaligned"))


def simpan_coverage(b, ke):
    kosong = [n for n in WAJIB if not b.get(n)]
    with open(ke, "w", newline="\n") as f:
        f.write("bin,jumlah,wajib\n" + "".join(f"{n},{b.get(n, 0)},ya\n" for n in WAJIB))
    assert not kosong, f"coverage belum lengkap: {kosong}"
    print(f"{len(WAJIB)} bin coverage wajib terisi -> {ke}")


PROGRAM_MEM = [("lui x5, 0x2", enc_u(DATA, 5)), ("addi x6, x0, -128", enc_i(-128, 6)), ("sb x6, 1(x5)", s("SB", 6, 1, 5)), ("lbu x7, 1(x5)", l("LBU", 7, 1, 5)), ("lb x8, 1(x5)", l("LB", 8, 1, 5)), ("addi x9, x0, 0x34", enc_i(0x34, 9)),
               ("sh x9, 2(x5)", s("SH", 9, 2, 5)), ("lhu x10, 2(x5)", l("LHU", 10, 2, 5)), ("lui x3, 0xA1B2C", enc_u(0xA1B2C000, 3)), ("addi x3, x3, 0x3D4", enc_i(0x3D4, 3, 3)), ("sw x3, 4(x5)", s("SW", 3, 4, 5)), ("lw x11, 4(x5)", l("LW", 11, 4, 5)),
               ("lh x12, 6(x5)", l("LH", 12, 6, 5)), ("lw x0, 4(x5)", l("LW", 0, 4, 5)), ("bne x11, x3, .+36", enc_b(36, 11, 3, 1)), ("addi x13, x0, 0", enc_i(0, 13)), ("addi x14, x5, 4", enc_i(4, 14, 5)), ("addi x15, x5, 8", enc_i(8, 15, 5)),
               ("lbu x16, 0(x14)", l("LBU", 16, 0, 14)), ("add x13, x13, x16", enc_r("ADD", 13, 13, 16)), ("addi x14, x14, 1", enc_i(1, 14, 14)), ("bltu x14, x15, .-12", enc_b(-12, 14, 15, 6)), ("sw x13, -4(x15)", s("SW", 13, -4, 15)),
               ("lw x17, 4(x5)", l("LW", 17, 4, 5)), ("lw x18, 2(x5)", l("LW", 18, 2, 5))]


def jalankan_memori(prog=None, pc=0, batas=200):
    prog = prog or PROGRAM_MEM; c = IntiMemori(pc=pc)
    while (c.pc - pc) // 4 < len(prog) and batas:
        teks, w = prog[(c.pc - pc) // 4]
        h = c.langkah(w); batas -= 1
        yield teks, h, c
        if not h["commit"]: return


def tulis_program(f, seed, n, awalan):
    open(f"{awalan}_rom.hex", "w", newline="\n").write("".join(f"{w:08x}\n" for _, w in PROGRAM_MEM))
    open(f"{awalan}_awal.hex", "w", newline="\n").write(citra(bytearray(UKURAN))); j = 0
    for teks, h, c in jalankan_memori():
        f.write(baris_mem(h, teks.replace(" ", "_"), c)); j += 1
    open(f"{awalan}_akhir.hex", "w", newline="\n").write(citra(c.m))
    return j


if __name__ == "__main__":
    mode, keluar, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with open(keluar, "w", newline="\n") as f:
        j = dict(decode=tulis_decode, muat=tulis_muat, simpan=tulis_simpan, port=tulis_port, acak=tulis_acak, program=tulis_program)[mode](f, seed, n, *(sys.argv[5:6] or [None]))
    print(f"{j} vektor -> {keluar} (seed {seed})")
