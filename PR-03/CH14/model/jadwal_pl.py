"""Bab 14: model jadwal lima tahap, pemeriksa profil bebas hazard, dan generator programnya.

Model jadwal hanya tahu KAPAN setiap token ada di IF..WB. Arti instruksi tetap milik CH11/model/arsitektur.py.
Pakai: python3 CH14/model/jadwal_pl.py program <mode> <berkas> [n] [coverage.csv] | pipa <berkas> | depan <berkas> | belakang <berkas> | gerbang <berkas>
"""
import itertools, pathlib, random, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / d) for d in ("CH11/model", "CH04/model")]
from arsitektur import *
from alu_model import KODE

TAHAP = ["IF", "ID", "EX", "MEM", "WB"]
JARAK = 3                                                                # instruksi muda masih di belakang bila jaraknya 1..3


def maju(slot, baru=None):
    """Listing 14.2: setiap token pindah satu tahap."""
    return dict(WB=slot["MEM"], MEM=slot["EX"], EX=slot["ID"], ID=slot["IF"], IF=baru)


def jadwal(n, pola=None, berhenti=None):
    """Isi tiap tahap per siklus untuk n token. pola: daftar 1/0 = ada fetch atau gelembung. berhenti: token yang ditolak;
    sejak siklus sesudah ia di WB tidak ada fetch baru dan tidak ada commit lagi. -> [(slot, commit atau None)]"""
    kosong, keluar, i, siklus, setop = dict.fromkeys(TAHAP), [], 0, 0, False
    s = kosong
    while True:
        fetch = i < n and not setop and (pola is None or siklus >= len(pola) or pola[siklus])
        s = maju(s, i if fetch else None); i += fetch; siklus += 1
        if not any(v is not None for v in s.values()) and (i >= n or setop): return keluar
        keluar.append((s, s["WB"] if not setop else None))
        setop |= berhenti is not None and s["WB"] == berhenti


# ---------------------------------------------------------------- profil bebas hazard
def baca_tulis(w):
    """-> (himpunan register yang dibaca, register yang ditulis atau None), menurut format instruksi."""
    j, _ = decode(w); rd, r1, r2 = w >> 7 & 31, w >> 15 & 31, w >> 20 & 31
    baca = {"ALU_R": {r1, r2}, "BRANCH": {r1, r2}, "STORE": {r1, r2}, "ALU_I": {r1}, "JALR": {r1}, "LOAD": {r1}}.get(j, set())
    return baca - {0}, rd if rd and j in ("ALU_R", "ALU_I", "LUI", "AUIPC", "JAL", "JALR", "LOAD") else None


def periksa_profil(prog):
    """Daftar pelanggaran (jenis, indeks tua, indeks muda, keterangan, bab pemilik). Kosong = boleh dijalankan di Bab 14."""
    k, keluar, kata = Keadaan(prog.x, prog.m, prog.pc0), [], [w for _, w in prog.asm]
    for i, w in enumerate(kata):                                         # jalur fetch selalu berurutan, tanpa belok
        baca, _ = baca_tulis(w)
        for j in range(max(0, i - JARAK), i):
            rd = baca_tulis(kata[j])[1]
            if rd in baca and rd is not None: keluar.append(("RAW" if decode(kata[j])[0] != "LOAD" else "LOAD-USE", j, i, f"x{rd} ditulis instruksi {j}, dibaca instruksi {i}, jarak {i - j}", "Bab 15"))
        if i and decode(w)[0] == "LOAD" and decode(kata[i - 1])[0] == "STORE": keluar.append(("PORT MEMORI", i - 1, i, "store di WB dan load di MEM memakai port yang sama", "Bab 15"))
    for i, w in enumerate(kata):
        k.pc = prog.pc0 + 4 * i; h = langkah(k, w)
        if h["status"] != SUPPORTED: break
        if h["next"] != h["pc"] + 4 and i + 1 < len(kata): keluar.append(("BELOK", i, i + 1, f"{h['nama']} ke {h['next']:#x}, {min(len(kata) - i - 1, 4)} instruksi muda terlanjur diambil", "Bab 16")); break
    return keluar


def jejak_lurus(prog):
    """Model arsitektur sepanjang program; berhenti di akhir program atau di instruksi yang ditolak."""
    k, j = Keadaan(prog.x, prog.m, prog.pc0), []
    for _, w in prog.asm:
        j.append(langkah(k, w))
        if j[-1]["status"] != SUPPORTED: break
    return j, k


Z = {i: 0x100 * i + i for i in range(1, 32)} | {28: 0x2000, 29: 0x2100}
DATA = {0x2000: 0x80FF7F01, 0x2004: 0x12345678, 0x2100: 0xA1B2C3D4, 0x2104: 0x0000FFFF}
EMAS = Program("golden-addi", "addi x5, x2, 7; xor x9, x6, x7; ori x12, x10, 3", {**Z, 2: 10}, pc0=0x1000, ket="Golden Worked Trace 14.7: HDS-PL-026")
TUNGGAL = Program("tunggal-add", "add x3, x1, x2", Z)
TIGA = Program("tiga-alu", "add x3, x1, x2; sub x6, x4, x5; xor x9, x7, x8", Z)
DELAPAN = Program("delapan-alu", "add x10, x1, x2; sub x11, x3, x4; xori x12, x5, 0x55; sll x13, x6, x1; slti x14, x7, -1; lui x15, 0xABCDE; sra x16, x8, x2; ori x17, x9, 0x0F; andi x18, x1, 1; auipc x19, 1", Z)
MUAT = Program("load-dan-alu", "lw x10, 0(x28); add x11, x1, x2; lb x12, 3(x28); sub x13, x3, x4; lbu x14, 3(x28); xor x15, x5, x6; lh x16, 2(x28); lhu x17, 2(x28); addi x18, x7, 1", Z, DATA)
SIMPAN = Program("store-bebas", "sb x1, 0(x29); sh x2, 6(x29); sw x3, 8(x29); sb x4, 13(x29); sb x5, 18(x29); sh x6, 20(x29); sb x7, 27(x29)", {**Z, 3: 0xCAFEF00D}, DATA)
CAMPUR = Program("campur", "sw x1, 16(x28); add x10, x2, x3; lw x11, 16(x28); beq x4, x5, .+8; addi x12, x6, 3; bne x7, x7, .+8; lw x0, 4(x28); sb x8, 0(x29); or x13, x9, x1; lbu x14, 0(x29)", Z, DATA)
PENUH = Program("lima-alu", "addi x10, x1, 1; addi x11, x2, 2; addi x12, x3, 3; addi x13, x4, 4; addi x14, x5, 5", Z)
DUAPULUH = Program("dua-puluh-alu", "; ".join(f"addi x{10 + i % 16}, x{1 + i % 8}, {i * 7 - 50}" for i in range(20)), Z)
AKHIR = [Program("jal-terakhir", "addi x10, x1, 1; jal x11, .+32", Z), Program("jalr-terakhir", "addi x10, x1, 1; jalr x11, 264(x28)", Z), Program("jalr-x0", "jalr x0, 256(x28)", Z), Program("jal-x0", "addi x10, x1, 1; jal x0, .+16", Z),
         *[Program(f"{n}-diambil", f"addi x10, x1, 1; {n} {a}, {b}, .+16", {**Z, 8: 0x80000000}) for n, a, b in (("beq", "x3", "x3"), ("bne", "x3", "x4"), ("blt", "x8", "x1"), ("bge", "x1", "x8"), ("bltu", "x1", "x8"), ("bgeu", "x8", "x1"))]]
TOLAK = [Program(f"ditolak-{n}", f"addi x10, x1, 1; {a}; addi x12, x2, 2; sw x3, 0(x29); add x13, x4, x5; addi x14, x6, 6", {**Z, 27: 0x1002}, DATA)
         for n, a in (("fence", "fence"), ("ecall", "ecall"), ("illegal", ".word 0x02C585B3"), ("lw-misaligned", "lw x11, 1(x28)"), ("sw-misaligned", "sw x1, 2(x28)"), ("jal-misaligned", "jal x11, .+6"), ("jalr-misaligned", "jalr x11, 0(x27)"))]
TERARAH = [EMAS, TUNGGAL, TIGA, PENUH, DELAPAN, MUAT, SIMPAN, CAMPUR, DUAPULUH, *AKHIR, *TOLAK]
RAW = Program("raw-sengaja", "addi x5, x0, 9; add x6, x5, x5; addi x7, x1, 1", {**Z, 5: 1000})
LOAD_USE = Program("load-use", "lw x5, 0(x28); add x6, x5, x1", Z, DATA)
JEDA = Program("raw-berjarak", "addi x5, x0, 9; addi x10, x1, 1; addi x11, x2, 2; addi x12, x3, 3; add x6, x5, x5", {**Z, 5: 1000})
BELOK = Program("branch-diambil", "beq x1, x1, tujuan; addi x10, x2, 1; addi x11, x3, 1; addi x12, x4, 1; tujuan: addi x13, x5, 1", Z)
PORT = Program("store-lalu-load", "sw x1, 0(x28); lw x10, 0(x28)", Z, DATA)
LANGGAR = [RAW, LOAD_USE, BELOK, PORT]


def acak_bebas(seed, n=None, salah=False, akhir_belok=False):
    """Program lurus bebas hazard. Register yang baru ditulis tiga instruksi terakhir tidak dipakai sebagai sumber."""
    r = random.Random(seed); n = n or r.randrange(5, 41)
    x = {i: r.choice([r.getrandbits(32), r.getrandbits(8), 0, M - 1, 2 ** 31, 2 ** 31 - 1]) for i in range(1, 32)} | {28: 0x2000, 29: 0x2100}
    m = {a: r.getrandbits(32) for a in [*range(0x2000, 0x2020, 4), *range(0x2100, 0x2120, 4)]}
    k, asm, tunda = Keadaan(x, m), [], []
    while len(asm) < n:
        aman = [i for i in range(28) if i not in tunda[-JARAK:] or i == 0]
        s, d, q = lambda: r.choice(aman), r.randrange(28), r.random()
        if q < .30: t = f"{r.choice(list(R.values()))} x{d}, x{s()}, x{s()}"
        elif q < .52:
            o = r.choice([*I.values(), "slli", "srli", "srai"]); t = f"{o} x{d}, x{s()}, {r.randrange(32) if o in ('slli', 'srli', 'srai') else r.randrange(-2048, 2048)}"
        elif q < .60: t = f"{r.choice(['lui', 'auipc'])} x{d}, {r.randrange(2 ** 20)}"
        elif q < .76:
            if asm and decode(asm[-1][1])[0] == "STORE": continue
            o, lb = r.choice([(a, b) for a, b, _ in L.values()]); t = f"{o} x{d}, {r.randrange(0, 32, lb)}(x{r.choice([28, 29])})"
        elif q < .90: o, lb = r.choice(list(S.values())); t = f"{o} x{s()}, {r.randrange(0, 32, lb)}(x{r.choice([28, 29])})"
        else: t = f"{r.choice([v[0] for v in B.values()])} x{s()}, x{s()}, .+8"
        if salah and len(asm) == n // 2: t = r.choice(["fence", "ecall", "ebreak", ".word 0xFFFFFFFF", "sw x28, 3(x29)", "jal x9, .+10"] + ["lh x9, 1(x28)"] * (decode(asm[-1][1])[0] != "STORE"))
        if akhir_belok and len(asm) == n - 1: t = r.choice([f"jal x{d}, .+{r.randrange(4, 64, 4)}", f"jalr x{d}, {r.randrange(256, 512, 4)}(x28)", f"beq x{s()}, x0, .+12", "beq x28, x28, .+20"])
        b = rakit(t)[0]; c = Keadaan(); c.x[:], c.m[:], c.pc = k.x, k.m, k.pc
        h = langkah(c, b[1])
        if h["status"] == SUPPORTED and h["next"] != h["pc"] + 4 and len(asm) < n - 1: continue      # branch yang diambil hanya boleh terakhir
        asm.append(b); tunda.append(baca_tulis(b[1])[1]); k = c; k.pc = 4 * len(asm)
    return Program(f"bebas-{seed}", asm, x, m)


def pola_gelembung(seed, n):
    r = random.Random(seed)
    return [1 if r.random() < .7 else 0 for _ in range(3 * n)]


def baris_jadwal(prog, pola):
    """Tag G = PC awal. Tag S per siklus: fetch_valid, valid lima tahap, PC lima tahap, ada commit atau tidak."""
    def f(j, _):
        n = len(prog.asm); henti = len(j) - 1 if j[-1]["status"] != SUPPORTED else None
        yield f"G {prog.pc0:08x}\n"
        for c, (s, com) in enumerate(jadwal(n, pola, henti)):
            v = [s[t] for t in TAHAP]
            yield f"S {int(v[0] is not None)} {''.join(str(int(i is not None)) for i in v)} {' '.join(f'{prog.pc0 + 4 * (i or 0):08x}' for i in v)} {int(com is not None)}\n"
    return f


def coverage_pl(semua):
    """semua: [(jejak, jumlah instruksi, pola)]"""
    b = {f"occupancy {i}": 0 for i in range(6)} | {f"{t} {v}": 0 for t in TAHAP for v in ("valid", "kosong")} | {f"kelas {k} di {t}": 0 for k in ("ALU", "LOAD", "STORE", "BRANCH", "JUMP") for t in ("EX", "MEM", "WB")}
    b |= {"commit berturut-turut": 0, "commit berjarak": 0} | {f"status {s} di WB": 0 for s in STATUS}
    b["occupancy 0"] = len(semua)                                        # setiap program mulai dari pipa kosong sesudah reset
    for j, n, pola in semua:
        henti, dulu = len(j) - 1 if j[-1]["status"] != SUPPORTED else None, None
        for c, (s, com) in enumerate(jadwal(n, pola, henti)):
            b[f"occupancy {sum(v is not None for v in s.values())}"] += 1
            for t in TAHAP:
                b[f"{t} {'kosong' if s[t] is None else 'valid'}"] += 1
                if t in ("EX", "MEM", "WB") and s[t] is not None and s[t] < len(j):
                    k = {"LOAD": "LOAD", "STORE": "STORE", "BRANCH": "BRANCH", "JAL": "JUMP", "JALR": "JUMP"}.get(j[s[t]]["jenis"], "ALU" if j[s[t]]["jenis"] not in (ILLEGAL, DEFERRED) else None)
                    if k: b[f"kelas {k} di {t}"] += 1
            if com is not None:
                b[f"status {j[com]['status']} di WB"] += 1
                if dulu is not None: b["commit berturut-turut" if c - dulu == 1 else "commit berjarak"] += 1
                dulu = c
    return b


# ---------------------------------------------------------------- vektor blok
def tulis_pipa(f):
    r, v, p, j = random.Random(1401), 0, 0, 0
    for i in range(2000):
        rst = int(r.random() < .04); en, vi, pi = int(r.random() < .6), r.randrange(2), r.getrandbits(40)
        if rst: v, p = 0, 0
        elif en: v, p = vi, pi
        f.write(f"{rst}{en}{vi} {pi:010x} {v} {p:010x}\n"); j += 1
    return j


KELAS_TULIS = ("ALU_R", "ALU_I", "LUI", "AUIPC", "JAL", "JALR", "LOAD")
def op_alu(w):
    j, n = decode(w)
    if j == "ALU_R": return KODE[n.upper()]
    if j == "ALU_I": return KODE[{"slti": "SLT", "sltiu": "SLTU", "slli": "SLL", "srli": "SRL", "srai": "SRA"}.get(n, n[:-1].upper())]
    return 0


def tulis_depan(f):
    """Setiap siklus instruksi dan data register berganti; sesekali ditahan. Harapan: isi ID/EX adalah potret satu instruksi."""
    r, ifid, idex, j = random.Random(1402), (0, 0, 0), None, 0
    asm = [w for p in TERARAH for _, w in p.asm] + [w for s in range(40) for _, w in acak_bebas(s, salah=s % 4 == 0, akhir_belok=s % 3 == 0).asm]
    for i, w in enumerate(asm):
        en, v, pc = int(i < 40 or r.random() < .8), int(r.random() < .85), r.getrandbits(30) * 4
        r1, r2 = r.getrandbits(32), r.getrandbits(32)                     # isi register yang dibaca instruksi di ID pada siklus ini
        if en:
            vv, pp, ww = ifid
            jn, _ = decode(ww)
            fmt = {"STORE": "S", "BRANCH": "B", "LUI": "U", "AUIPC": "U", "JAL": "J"}.get(jn, "I")
            if ww & 127 == STORE: fmt = "S"
            if ww & 127 == BRANCH: fmt = "B"
            idex = (vv, pp, ww, r1, r2, u32(immediate(ww, fmt)), ww >> 7 & 31, op_alu(ww), int(jn in KELAS_TULIS), int(ww & 127 == LOAD), int(ww & 127 == STORE), int(jn == ILLEGAL))
            ifid = (v, pc, w)
        e = idex
        f.write(f"{en}{v} {pc:08x} {w:08x} {r1:08x} {r2:08x} {ifid[0]} {ifid[1]:08x} {ifid[2]:08x} {e[0]} {e[1]:08x} {e[2]:08x} {e[3]:08x} {e[4]:08x} {e[5]:08x} {e[6]:02x} {e[7]:x} {e[8]}{e[9]}{e[10]}{e[11]}\n"); j += 1
    return j


def tulis_belakang(f):
    """Token berbeda berurutan masuk ke EX/MEM. Harapan EX/MEM dan MEM/WB dihitung dari pemilik token, bukan dari posisinya."""
    r, exm, wb, j = random.Random(1403), None, None, 0
    kosong = dict(v=0, pc=0, insn=0, res=0, wbd=0, sd=0, nx=0, rd=0, we=0, k="ALU", sz=0, un=0, st="S", tm=0)
    exm, wbx = kosong, (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    for i in range(1500):
        k = r.choice(["ALU", "ALU", "LOAD", "LOAD", "STORE", "STORE", "JAL", "DEF", "ILL"]); sz = r.randrange(3)
        lb = 1 << sz; res = r.getrandbits(32); res -= res % lb if r.random() < .8 else 0
        t = dict(v=int(r.random() < .85), pc=r.getrandbits(30) * 4, insn=r.getrandbits(32), res=res, wbd=r.getrandbits(32), sd=r.getrandbits(32), nx=r.getrandbits(30) * 4, rd=r.randrange(32), we=int(k in ("ALU", "LOAD", "JAL")), k=k, sz=sz, un=r.randrange(2) if sz < 2 else 0,
                 tm=int(k == "JAL" and r.random() < .3))
        en, rdata = int(i < 30 or r.random() < .85), r.getrandbits(32)
        baca = int(exm["v"] and exm["k"] == "LOAD" and exm["res"] % (1 << exm["sz"]) == 0)   # permintaan load datang dari isi EX/MEM sebelum tepi
        alamat = exm["res"] // 4 * 4
        if en:
            o, lebar, off = exm, 1 << exm["sz"], exm["res"] % 4; rata = exm["res"] % lebar == 0
            st = {"ALU": 16, "JAL": 1 if o["tm"] else 16, "DEF": 8, "ILL": 4}.get(o["k"], 16 if rata else 2)
            data = o["wbd"]
            if o["k"] == "LOAD": data = u32(int.from_bytes((rdata.to_bytes(4, "little") + bytes(4))[off:off + lebar], "little", signed=not o["un"]))
            simpan = int(o["k"] == "STORE" and rata); isi = o["sd"] % 2 ** (8 * lebar)
            wbx = (o["v"], o["pc"], o["insn"], o["rd"], data, o["we"], o["nx"], st, int(o["k"] == "LOAD" and rata), simpan, u32(isi << 8 * off) if simpan else 0, (2 ** lebar - 1 << off) % 16 if simpan else 0, int(o["k"] != "LOAD" or rata), alamat)
            exm = t
        w = wbx if len(wbx) == 14 else wbx + (1, 0)
        f.write(f"{en}{t['v']} {t['pc']:08x} {t['insn']:08x} {t['res']:08x} {t['wbd']:08x} {t['sd']:08x} {t['nx']:08x} {t['rd']:02x} {t['we']}{int(k == 'LOAD')}{int(k == 'STORE')}{t['sz']:02b}{t['un']}{int(k in ('ALU', 'JAL'))}{int(k in ('DEF', 'LOAD', 'STORE'))}{int(k == 'ILL')}{t['tm']} {rdata:08x} "
                f"{baca} {alamat:08x} {exm['v']} {exm['rd']:02x} {exm['res']:08x} {w[0]} {w[1]:08x} {w[2]:08x} {w[3]:02x} {w[4]:08x} {w[5]} {w[6]:08x} {w[7]:02x} {w[8]}{w[9]} {w[13]:08x} {w[10]:08x} {w[11]:x} {w[12]}\n"); j += 1
    return j


def tulis_gerbang(f):
    j = 0
    for v, h, st, we, rd, s in itertools.product((0, 1), (0, 1), range(32), (0, 1), (0, 1, 31), (0, 1)):
        ret = v and not h; ok = ret and st == 16
        f.write(f"{v}{h} {st:05b} {we} {rd:02x} {s} {int(ret)}{int(ok)}{int(bool(ok and we and rd))}{int(ok and s)}\n"); j += 1
    return j


LIMA = [14001, 14002, 14003, 14004, 14005]


def daftar(mode, n=0):
    """-> [(program, pola fetch)]"""
    P = [(p, None) for p in TERARAH]
    if mode == "emas": return [(EMAS, None)]
    if mode in ("kampanye", "rilis"): P += [(p, pola_gelembung(7 + i, len(p.asm))) for i, p in enumerate(TERARAH)] + [(acak_bebas(s), None) for s in LIMA]
    if mode == "rilis":
        for i in range(n): p = acak_bebas(30000 + i, salah=i % 4 == 0, akhir_belok=i % 3 == 0); P.append((p, pola_gelembung(i, len(p.asm)) if i % 2 else None))
    return P


if __name__ == "__main__":
    m, s = sys.argv[1], sys.argv[2:]
    if m == "program":
        P = daftar(s[0], int((s[2:3] or ["0"])[0])); J = [(jejak_lurus(p), p, g) for p, g in P]
        for _, p, _ in J: assert not periksa_profil(p), f"{p.nama} di luar profil: {periksa_profil(p)}"
        with open(s[1], "w", newline="\n") as f: j = sum(tulis(f, p, baris=baris_jadwal(p, g), jejak=jk) for jk, p, g in J)
        print(f"{len(P)} program bebas hazard, {j} instruksi, {sum(len(jadwal(len(p.asm), g, len(jk[0]) - 1 if jk[0][-1]['status'] != SUPPORTED else None)) for jk, p, g in J)} siklus menurut model jadwal -> {s[1]}")
        if s[3:]:
            a = coverage([jk[0] for jk, _, _ in J]); [a.pop(x) for x in ("belok mundur",)]
            simpan_coverage({**a, **coverage_pl([(jk[0], len(p.asm), g) for jk, p, g in J])}, s[3])
    else:
        with open(s[0], "w", newline="\n") as f: print(dict(pipa=tulis_pipa, depan=tulis_depan, belakang=tulis_belakang, gerbang=tulis_gerbang)[m](f), "vektor ->", s[0])
