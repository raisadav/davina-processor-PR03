"""Cek setiap angka di final/PEMBAHASAN_HARI1.md dengan model Bab 4 sampai 6. Jalankan dari folder PR-03."""
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(AKAR / "CH06/model"))
from decode_model import alu_model, decode_aritmetika, enc_r, fields

teks = (AKAR / "final/PEMBAHASAN_HARI1.md").read_text(encoding="utf-8")
n = 0


def cek(nama, dapat, harap, *tertulis):
    """Nilai harus benar dan memang tertulis di dokumen."""
    global n
    n += 1
    if dapat != harap:
        sys.exit(f"FAIL {nama}: dapat={dapat} harap={harap}")
    for t in tertulis:
        if t not in teks:
            sys.exit(f"FAIL {nama}: '{t}' tidak ada di dokumen")


def dekode(w):
    f = fields(w)
    op, _, valid, ilegal = decode_aritmetika(f["opcode"], f["funct3"], f["funct7"])
    return op, f["rd"], f["rs1"], f["rs2"], valid, ilegal


def alu(a, b, op):
    r = alu_model(a, b, op)
    return f"{r['result']:08X}", r["carry"], r["overflow"]


def enc_i(rd, rs1, imm):
    return (imm & 0xFFF) << 20 | rs1 << 15 | rd << 7 | 0x13


# Lima latihan
cek("kasus 1", dekode(0x4062D1B3)[:4], ("SRA", 3, 5, 6), "`sra x3, x5, x6`")
cek("kasus 2", enc_r("XOR", 10, 11, 12), 0x00C5C533, "`0x00C5C533`")
cek("kasus 3", alu(0x80000000, 1, 1), ("7FFFFFFF", 1, 1), "`7FFFFFFF`")


def gagal_pertama(rusak):
    """Putar vektor RTL5-004 pada register file yang dirusak; kembalikan titik gagal pertama."""
    reg = {}
    for baris in (AKAR / "evidence/chapter05/RTL5-004_vektor.txt").read_text().splitlines():
        k = baris.split()
        if len(k) != 11:
            continue
        we, wa, wd, r1, r2 = int(k[0]), int(k[1], 16), k[2].lower(), int(k[3], 16), int(k[4], 16)
        kenal, harap, tahap = k[5], [h.lower() for h in k[6:10]], k[10]
        baca = lambda r: "0" * 8 if r == 0 else reg.get(r, "x" * 8)
        for i, r in enumerate((r1, r2, r1, r2)):
            if i == 2 and we and wa != 0 and rusak != "we0":
                reg[(wa + 1) % 32 if rusak == "geser" else wa] = wd
            if kenal[i] == "1" and baca(r) != harap[i]:
                return tahap, i % 2 + 1, "sebelum" if i < 2 else "sesudah", wa, baca(r), harap[i]
    return None


cek("kasus 4, RTL benar", gagal_pertama(None), None)
titik = ("inisialisasi", 1, "sesudah", 1, "x" * 8, "a4a40101")
cek("kasus 4, pembanding M4 di log", gagal_pertama("geser"), titik)
cek("kasus 4, we_i = 0", gagal_pertama("we0"), titik, "wa=1  dapat=xxxxxxxx  harap=a4a40101")

# Soal per bab
cek("-6", f"{-6 & 0xFF:08b}", "11111010", "`11111010`")
cek("9 + 8", ((9 + 8) & 15, (9 + 8) >> 4, (9 - 16) + (8 - 16)), (1, 1, -15), "-15")
cek("rentang 6 bit", (2**6 - 1, -2**5, 2**5 - 1), (63, -32, 31), "0 sampai 63", "-32 sampai 31")
cek("noise margin", (round(0.8 - 0.4, 3), round(2.4 - 2.0, 3)), (0.4, 0.4))
cek("prioritas", 0b00101100.bit_length() - 1, 5, "index 5, valid 1")
cek("one-hot", f"{1 << 9:08X}", "00000200", "`00000200`")
cek("SLT, SLTU", (alu(0xFFFFFFFF, 1, 8)[0], alu(0xFFFFFFFF, 1, 9)[0]), ("00000001", "00000000"))
q, jejak = None, []
for d, en in ((3, 1), (7, 0), (7, 1), (1, 0)):
    q = d if en else q
    jejak.append(q)
cek("enable", jejak, [3, 3, 7, 7], "q = 3, 3, 7, 7")
cek("periode", 100 + 2100 + 80 + 120, 2400, "2400 ps")
cek("80000000 x2", alu(0x80000000, 0x80000000, 0), ("00000000", 1, 1))
cek("5 - 7", alu(5, 7, 1), ("FFFFFFFE", 0, 0), "`FFFFFFFE`")
cek("geser", (alu(0xF0000000, 4, 6)[0], alu(0xF0000000, 4, 7)[0]), ("0F000000", "FF000000"), "`0F000000`", "`FF000000`")
cek("addi", enc_i(5, 6, -1), 0xFFF30293, "`0xFFF30293`")
cek("addi sah", dekode(0xFFF30293)[::4], ("ADD", 1))
cek("sub", enc_r("SUB", 3, 4, 5), 0x405201B3, "`0x405201B3`")
cek("sw", (fields(0x00512423)["opcode"], dekode(0x00512423)[4:]), (0b0100011, (0, 0)), "`0x00512423`")
cek("funct7 salah", (fields(0x025281B3)["funct7"], dekode(0x025281B3)[4:]), (1, (0, 1)), "`0x025281B3`")
print(f"PASS PEMBAHASAN: {n} pemeriksaan, 0 kegagalan")
