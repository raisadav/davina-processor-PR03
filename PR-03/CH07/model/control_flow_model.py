"""Model alur kontrol Bab 7, diturunkan dari arti instruksi di spesifikasi RV32I dan HDS-CF.

Predikat dihitung dari nilai bilangan bulat (signed dibaca lewat komplemen dua), alamat lewat modulo 2**32.
Tidak ada mux atau urutan prioritas yang disalin dari RTL.

Pakai: python3 CH07/model/control_flow_model.py <mode> <berkas> <seed> <n>
       mode: pc | banding | alur | slice | jejak
"""
import operator, pathlib, random, sys

sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH06/model", "CH05/model", "CH04/model")]
from decode_model import enc_r, enc_i, enc_b, enc_u, enc_j, fields, immediate, BRANCH, JAL, JALR, LUI, LOAD, STORE, OP
from regfile_model import RegfileModel

M = 2 ** 32
BATAS = [0, 1, 2, 0x7FFFFFFF, 0x80000000, 0x80000001, 0xFFFFFFFE, 0xFFFFFFFF]
CABANG = {0: ("BEQ", False, operator.eq), 1: ("BNE", False, operator.ne), 4: ("BLT", True, operator.lt),
          5: ("BGE", True, operator.ge), 6: ("BLTU", False, operator.lt), 7: ("BGEU", False, operator.ge)}


def signed(x):
    return x - M if x >= M // 2 else x


def cabang(a, b, f3):
    """-> (diambil, ilegal)"""
    if f3 not in CABANG:
        return False, True
    _, bertanda, relasi = CABANG[f3]
    return (relasi(signed(a), signed(b)) if bertanda else relasi(a, b)), False


def alur(pc, a, b, imm, f3, br, jal, jalr):
    """Satu keputusan next PC. Kelas yang diminta harus nol atau satu."""
    r = dict(link=(pc + 4) % M, next=(pc + 4) % M, taken=0, redirect=0, misaligned=0, illegal=0)
    diambil, f3_salah = cabang(a, b, f3)
    if br + jal + jalr > 1 or (br and f3_salah) or (jalr and f3):
        return r | dict(illegal=1)
    if jalr:
        jumlah = (a + imm) % M
        target = jumlah - jumlah % 2            # bit 0 dinolkan, dinyatakan sebagai pembulatan ke genap
    elif jal or (br and diambil):
        target = (pc + imm) % M
    else:
        return r
    return r | dict(next=target, redirect=1, taken=int(br), misaligned=int(target % 4 != 0))


def instruksi(w, pc, m):
    """Kata instruksi + PC + register -> semua keluaran slice Bab 7."""
    x = fields(w)
    br, jal, jalr = (int(x["opcode"] == o) for o in (BRANCH, JAL, JALR))
    imm = immediate(w, "B" if br else "J" if jal else "I") % M
    a, b = m.baca(x["rs1"]), m.baca(x["rs2"])
    r = alur(pc, a, b, imm, x["funct3"], br, jal, jalr)
    commit = int(not r["illegal"] and not r["misaligned"])
    return dict(rs1=x["rs1"], rs2=x["rs2"], a=a, b=b, imm=imm, commit=commit, baru=r["next"] if commit else pc, **r)


# ---- vektor ---------------------------------------------------------------------------------
def tulis_pc(f, seed, n):
    r, pc, j = random.Random(seed), 0, 0
    nilai = [4, 8, 12, 0x100, 0x104, 0xFFFFFFFC, 0, 0x80000000, 0x2000, 0x55555554, 0xAAAAAAA8] + [r.getrandbits(30) * 4 for _ in range(n)]
    for v in nilai:
        f.write(f"{v:08x}\n"); j += 1
    return j


def tulis_banding(f, seed, n):
    r = random.Random(seed)
    pasangan = [(a, b, "batas") for a in BATAS for b in BATAS]
    for _ in range(n):
        a = r.getrandbits(32)
        pasangan.append((a, r.choice([a, a ^ 1, a ^ 2 ** 31, r.getrandbits(32)]), "acak"))
    j = 0
    for a, b, k in pasangan:
        for f3 in range(8):
            t, i = cabang(a, b, f3)
            f.write(f"{a:08x} {b:08x} {f3} {int(t)}{int(i)} {CABANG[f3][0] if f3 in CABANG else 'ilegal'}-{k}\n"); j += 1
    return j


ACUAN = [("urut", 0x100, 0, 0, 0, 0, 0, 0, 0), ("beq-mundur", 0x100, 7, 7, -8, 0, 1, 0, 0), ("beq-tidak", 0x100, 7, 8, -8, 0, 1, 0, 0),
         ("jal", 0x200, 0, 0, 0x20, 0, 0, 1, 0), ("jalr-ganjil", 0x300, 0x1001, 0, 4, 0, 0, 0, 1), ("bungkus", 0xFFFFFFFC, 0, 0, 0, 0, 0, 0, 0),
         ("blt-tanda", 0x400, 0xFFFFFFFF, 1, 16, 4, 1, 0, 0), ("bltu-tanda", 0x400, 0xFFFFFFFF, 1, 16, 6, 1, 0, 0),
         ("jal-misaligned", 0x200, 0, 0, 0x22, 0, 0, 1, 0), ("jalr-misaligned", 0x300, 0x1003, 0, 0, 0, 0, 0, 1), ("beq-misaligned", 0x100, 1, 1, 6, 0, 1, 0, 0),
         ("beq-misaligned-tidak-diambil", 0x100, 1, 2, 6, 0, 1, 0, 0), ("jalr-imm-nol", 0x300, 0x2000, 0, 0, 0, 0, 0, 1),
         ("f3-cabang-010", 0x100, 1, 1, 8, 2, 1, 0, 0), ("f3-cabang-011", 0x100, 1, 1, 8, 3, 1, 0, 0), ("jalr-f3", 0x300, 0x1000, 0, 4, 1, 0, 0, 1),
         ("ganda-br-jal", 0x100, 7, 7, 8, 0, 1, 1, 0), ("ganda-br-jalr", 0x100, 7, 7, 8, 0, 1, 0, 1), ("ganda-jal-jalr", 0x100, 7, 7, 8, 0, 0, 1, 1), ("ganda-tiga", 0x100, 7, 7, 8, 0, 1, 1, 1)]


def tulis_alur(f, seed, n):
    r, j = random.Random(seed), 0

    def baris(k, pc, a, b, imm, f3, br, jal, jalr):
        nonlocal j
        h = alur(pc, a, b, imm % M, f3, br, jal, jalr)
        f.write(f"{pc:08x} {a:08x} {b:08x} {imm % M:08x} {f3} {br}{jal}{jalr} {h['next']:08x} {h['link']:08x} {h['taken']}{h['redirect']}{h['misaligned']}{h['illegal']} {k}\n"); j += 1

    for v in ACUAN:
        baris(*v)
    for f3 in range(8):                                   # tiap relasi: diambil dan tidak, maju dan mundur
        for a, b in ((5, 5), (5, 6), (6, 5), (0xFFFFFFFF, 1), (1, 0xFFFFFFFF)):
            for imm in (-4096, -8, 8, 4092):
                baris(f"f3-{f3}", 0x4000, a, b, imm, f3, 1, 0, 0)
    for _ in range(n):
        a = r.choice(BATAS + [r.getrandbits(32)] * 4); b = r.choice([a, r.choice(BATAS), r.getrandbits(32)])
        br, jal, jalr = r.choice([(0, 0, 0), (1, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), tuple(r.randrange(2) for _ in range(3))])
        imm = r.randrange(-2048, 2048) if jalr else r.randrange(-4096, 4096, 2) if br else r.randrange(-2 ** 20, 2 ** 20, 2)
        baris("acak", r.getrandbits(30) * 4, a, b, imm, r.choice([0, 0, r.randrange(8)]), br, jal, jalr)
    return j


def _penulis(f):
    m, pc, j = RegfileModel(), 0, 0

    def baris(we, wa, wd, w, k):
        nonlocal pc, j
        h = instruksi(w, pc, m)
        n8 = lambda v: "xxxxxxxx" if v is None else f"{v:08x}"
        f.write(f"{we} {wa:02x} {wd:08x} {w:08x} {pc:08x} {h['rs1']:02x} {h['rs2']:02x} {n8(h['a'])} {n8(h['b'])} {h['imm']:08x} {h['next']:08x} {h['link']:08x} "
                f"{h['taken']}{h['redirect']}{h['misaligned']}{h['illegal']}{h['commit']} {k}\n")
        pc = h["baru"]; m.tepi(we, wa, wd); j += 1
        return h

    return m, baris, lambda: pc, lambda: j


NOP = enc_i(0)


def tulis_slice(f, seed, n):
    r = random.Random(seed); m, baris, pc, j = _penulis(f)
    for i in range(1, 32):
        baris(1, i, {5: 7, 12: 7, 6: 8, 7: 0xFFFFFFFF, 8: 1, 9: 0x1001, 10: 0x2000}.get(i, r.getrandbits(32)), NOP, "init")
    for f3, (nama, *_) in CABANG.items():
        for a, b in ((5, 12), (5, 6), (6, 5), (7, 8), (8, 7)):
            baris(0, 0, 0, enc_b(64, a, b, f3), f"{nama.lower()}-x{a}-x{b}")
            baris(0, 0, 0, enc_b(-32, a, b, f3), f"{nama.lower()}-mundur-x{a}-x{b}")
    baris(0, 0, 0, enc_j(2048, 1), "jal"); baris(0, 0, 0, enc_j(-1024, 0), "jal-rd-x0"); baris(0, 0, 0, enc_i(4, 1, 9, 0, JALR), "jalr-ganjil"); baris(0, 0, 0, enc_i(0, 0, 10, 0, JALR), "jalr-imm-nol")
    baris(0, 0, 0, enc_b(8, 5, 12, 2), "cabang-f3-010"); baris(0, 0, 0, enc_i(0, 1, 10, 1, JALR), "jalr-f3-001")
    for _ in range(n):
        w = r.choice([lambda: enc_b(r.randrange(-4096, 4096, 4), r.randrange(32), r.randrange(32), r.choice(list(CABANG))), lambda: enc_j(r.randrange(-2 ** 20, 2 ** 20, 4), r.randrange(32)),
                      lambda: enc_i(r.randrange(-2048, 2048), r.randrange(32), r.randrange(32), 0, JALR), lambda: enc_b(r.randrange(-4096, 4096, 2), r.randrange(32), r.randrange(32), r.randrange(8)),
                      lambda: r.getrandbits(25) * 128 + r.choice([OP, LUI, LOAD, STORE])])()
        baris(int(r.random() < 0.3), r.randrange(32), r.choice([r.getrandbits(32), r.getrandbits(30) * 4, r.choice(BATAS)]), w, "acak")
    return j()


def tulis_jejak(f, seed, n):
    """Mini-project: skenario buku halaman 256, satu instruksi per langkah, lalu urutan campuran acak."""
    r = random.Random(seed); m, baris, pc, j = _penulis(f)
    isi = {5: 3, 6: 3, 7: 0, 8: 0xFFFFFFFF, 9: 1, 10: 0x1001, 11: 0x1003, 12: 2}
    for i in range(1, 32):
        baris(1, i, isi.get(i, 4 * i), enc_j(0, 0), "init")            # jal x0, 0: PC diam di 0 selama inisialisasi
    langkah = [(enc_i(3, 5), "1a-urut"), (enc_i(3, 6), "1b-urut"), (enc_i(0, 7), "1c-urut"), (enc_b(16, 5, 6), "2-beq-diambil"), (enc_b(16, 5, 12), "3-beq-tidak"),
               (enc_i(1, 7, 7), "4a-badan-loop"), (enc_b(-4, 5, 9, 1), "4b-bne-mundur"), (enc_i(1, 7, 7), "4c-badan-loop"), (enc_b(-4, 5, 6, 1), "4d-bne-selesai"),
               (enc_b(12, 8, 9, 4), "5a-blt"), (enc_b(12, 8, 9, 6), "5b-bltu"), (enc_j(64, 1), "6-jal-link"), (enc_i(4, 1, 10, 0, JALR), "7-jalr-bit0"),
               (enc_i(0, 1, 11, 0, JALR), "8a-jalr-misaligned"), (enc_j(6, 1), "8b-jal-misaligned"), (NOP, "9-urut-lagi")]
    for w, k in langkah:
        baris(0, 0, 0, w, k)
    for _ in range(n):
        w = r.choice([lambda: enc_i(r.randrange(-2048, 2048), r.randrange(32), r.randrange(32)), lambda: enc_b(r.randrange(-4096, 4096, 4), r.randrange(32), r.randrange(32), r.choice(list(CABANG))),
                      lambda: enc_j(r.randrange(-2 ** 20, 2 ** 20, 4), r.randrange(32)), lambda: enc_i(r.randrange(-2048, 2048), r.randrange(32), r.randrange(32), 0, JALR)])()
        baris(int(r.random() < 0.5), r.randrange(1, 32), r.choice([r.getrandbits(30) * 4, r.choice(BATAS), r.getrandbits(32)]), w, "acak")
    return j()


if __name__ == "__main__":
    mode, keluar, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with open(keluar, "w", newline="\n") as f:
        j = dict(pc=tulis_pc, banding=tulis_banding, alur=tulis_alur, slice=tulis_slice, jejak=tulis_jejak)[mode](f, seed, n)
    print(f"{j} vektor -> {keluar} (seed {seed})")
