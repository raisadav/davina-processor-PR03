"""Model acuan register file: menyimpan RIWAYAT tulis, bukan larik 32 register seperti RTL.

Nilai register = data dari tulis terakhir ke alamat itu; None bila belum pernah ditulis.
Dengan begitu kesalahan indeks, enable, atau pewaktuan pada larik RTL tidak ditiru model.
"""
import pathlib, random, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "CH04/model"))
from alu_model import alu_model, KODE, OPS   # model beku Bab 4


class RegfileModel:
    def __init__(self, lindungi_x0=True):
        self.x0, self.riwayat = lindungi_x0, []

    def baca(self, alamat):
        if self.x0 and alamat == 0:
            return 0
        return next((d for a, d in reversed(self.riwayat) if a == alamat), None)

    def tepi(self, we, alamat, data):
        if we:
            self.riwayat.append((alamat, data))


def siklus(m, we, wa, wd, r1, r2):
    """Satu siklus: nilai kedua port sebelum tepi, lalu sesudah tepi."""
    sebelum = m.baca(r1), m.baca(r2)
    m.tepi(we, wa, wd)
    return sebelum + (m.baca(r1), m.baca(r2))


def rangsangan(seed, n):
    r = random.Random(seed)
    pola = lambda i: (0x01010101 * i) ^ 0xA5A50000
    yield 0, 0, 0, 1, 31, "belum-ditulis"
    for i in range(32):                                   # tabrakan: alamat baca = alamat tulis
        yield 1, i, pola(i), i, i, "inisialisasi"
    for i in range(32):
        yield 0, 0, 0, i, 31 - i, "baca-semua"
    yield 0, 0, 0, 5, 12, "dua-port"
    yield 0, 0, 0, 12, 5, "dua-port"
    yield 0, 0, 0, 7, 7, "alamat-sama"
    yield 1, 0, 0xDEADBEEF, 0, 0, "tulis-x0"
    yield 0, 0, 0, 0, 0, "x0-sesudah-tulis"
    yield 1, 5, 0x11111111, 5, 6, "tulis"
    yield 0, 5, 0xBAD0BAD0, 5, 6, "we-mati"
    yield 1, 5, 0x22222222, 5, 5, "tabrakan"
    yield 1, 31, 0xFFFFFFFF, 31, 1, "tabrakan"
    akhir = 1
    for _ in range(n):
        a = lambda: akhir if r.random() < 0.3 else r.randrange(32)
        we, wa, wd, r1, r2 = int(r.random() < 0.6), r.randrange(32), r.getrandbits(32), a(), a()
        if r.random() < 0.2: r1 = wa
        if r.random() < 0.2: r2 = wa
        if r.random() < 0.1: r2 = r1
        akhir = wa
        yield we, wa, wd, r1, r2, "acak"


INIT = {1: 5, 2: 3, 3: 0xFFFFFFFF, 4: 0x80000000, 10: 0x20, 11: 4}      # nilai mini-project buku


def rangsangan_slice(seed, n):
    """(we, wa, wd, rs1, rs2, op, kelas)"""
    r = random.Random(seed)
    for i, d in INIT.items():
        yield 1, i, d, 0, 0, 0, "init"
    kelas = {"aritmetika": ("ADD", "SUB"), "logika": ("AND", "OR", "XOR"), "geser": ("SLL", "SRL", "SRA"), "banding": ("SLT", "SLTU")}
    for k, ops in kelas.items():
        for op in ops:
            for a in INIT:
                for b in INIT:
                    yield 0, 0, 0, a, b, KODE[op], k
    for op in range(10):
        yield 0, 0, 0, 0, 1, op, "x0-rs1"
        yield 0, 0, 0, 1, 0, op, "x0-rs2"
        yield 1, 0, 0xDEADBEEF, 0, 0, op, "x0-tulis"
    for op in range(10, 16):
        yield 0, 0, 0, 3, 1, op, "ilegal"
    for i in range(1, 32):
        yield 1, i, INIT.get(i, r.getrandbits(32)), 0, 0, 0, "init"
    for _ in range(n):
        wa = r.randrange(32)
        yield int(r.random() < 0.5), wa, r.getrandbits(32), r.randrange(32), wa if r.random() < 0.3 else r.randrange(32), r.randrange(16), "acak"


if __name__ == "__main__":
    mode, keluar, seed, n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    hitung = {}
    with open(keluar, "w", newline="\n") as f:
        if mode == "slice":
            m = RegfileModel()
            for we, wa, wd, r1, r2, op, k in rangsangan_slice(seed, n):
                a, b = m.baca(r1), m.baca(r2)
                h = alu_model(a, b, op)
                f.write(f"{we} {wa:02x} {wd:08x} {r1:02x} {r2:02x} {op:x} {a:08x} {b:08x} {h['result']:08x} "
                        f"{h['zero']}{h['negative']}{h['carry']}{h['overflow']}{h['illegal']} {k}\n")
                m.tepi(we, wa, wd)
                hitung[k] = hitung.get(k, 0) + 1
        else:                                             # satu | mentah | x0
            m = RegfileModel(mode == "x0")
            for we, wa, wd, r1, r2, k in rangsangan(seed, n):
                if mode == "satu":
                    r2 = r1
                v = siklus(m, we, wa, wd, r1, r2)
                f.write(f"{we} {wa:02x} {wd:08x} {r1:02x} {r2:02x} {''.join(str(int(x is not None)) for x in v)} "
                        + " ".join(f"{x or 0:08x}" for x in v) + f" {k}\n")
                hitung[k] = hitung.get(k, 0) + 1
    print(f"{sum(hitung.values())} siklus -> {keluar} (seed {seed}):", ", ".join(f"{k}={v}" for k, v in hitung.items()))
