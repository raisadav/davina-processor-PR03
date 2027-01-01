"""Oracle jadwal fase Bab 13. TERPISAH dari model arsitektur: yang ini tahu FETCH..COMMIT, tetapi tidak memutuskan arti instruksi.

fase(h)     urutan fase menurut Tabel 13.5
sementara() nilai yang harus sudah tertangkap di register sementara; None = tidak dibutuhkan kelas ini
Pakai: python3 CH13/model/jadwal_mc.py program <mode> <berkas> [n] [coverage.csv] | fsm <berkas> | bank <operand|hasil> <berkas> | gerbang <berkas>
"""
import itertools, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "CH11/model"))
import arsitektur as ar
from arsitektur import *

NAMA = {"F": "FETCH", "D": "DECODE", "X": "EXECUTE", "M": "MEMORY", "C": "COMMIT"}


def fase(h):
    if h["status"] in (DEFERRED, ILLEGAL): return "FDC"
    return "FDXMC" if h["jenis"] in ("LOAD", "STORE") else "FDXC"


def sementara(h, k_word):
    """-> a, b, imm, exec, mdr"""
    j, w = h["jenis"], h["w"]
    if h["status"] in (DEFERRED, ILLEGAL): return [None] * 5
    fmt = {"ALU_I": "I", "LUI": "U", "AUIPC": "U", "BRANCH": "B", "JAL": "J", "JALR": "I", "LOAD": "I", "STORE": "S"}.get(j)
    a = h["a"] if j not in ("LUI", "AUIPC", "JAL") else None
    b = h["b"] if j in ("ALU_R", "BRANCH", "STORE") else None
    if j in ("LOAD", "STORE"): ex = h["ea"]
    elif j in ("BRANCH", "JAL", "JALR"): ex = h.get("target", u32(h["pc"] + 4))
    elif j == "LUI": ex = None                                           # LUI mengambil immediate langsung
    else: ex = h["data"] if h["rd_we"] else None                         # hasil ke x0 tidak dicatat model
    return a, b, u32(immediate(w, fmt)) if fmt else None, ex, k_word if h["baca"] else None


def topeng(v): return "".join(str(int(x is not None)) for x in v)        # 1 = nilai dinilai; tidak memakai 'x' karena Verilator hanya mengenal 0 dan 1


def baris_fase(prog):
    """Tag C per baris T: fase, topeng lima bit, a, b, imm, exec, mdr. Word yang dibaca load diambil dengan menjalankan model sekali lagi."""
    def f(j, _):
        k = Keadaan(prog.x, prog.m)
        for h in j:
            kata = k.word(h["ea"]) if h["ea"] is not None else None
            g = langkah(k, h["w"]); assert g["next"] == h["next"]
            v = sementara(h, kata)
            yield f"C {fase(h)} {topeng(v)} {' '.join(f'{x or 0:08x}' for x in v)}\n"
    return f


def coverage_fase(semua):
    b = {}
    for s in "FDXMC": b[f"state {NAMA[s]}"] = 0
    for t in ("FD", "DX", "DC", "XM", "XC", "MC", "CF"): b[f"transisi {NAMA[t[0]]} ke {NAMA[t[1]]}"] = 0
    for n in (3, 4, 5): b[f"jadwal {n} siklus"] = 0
    for t in ("RF saja", "store saja", "PC saja", "PC belok", "tidak ada"): b[f"efek commit: {t}"] = 0
    for s in STATUS: b[f"status {s}"] = 0
    for s, n in ((TARGET, 4), (ACCESS, 5)): b[f"{s} setelah {n} siklus"] = 0
    for j in semua:
        for h in j:
            f = fase(h); b[f"jadwal {len(f)} siklus"] += 1; b[f"status {h['status']}"] += 1
            for s in f: b[f"state {NAMA[s]}"] += 1
            for x, y in zip(f, f[1:] + "F"): b[f"transisi {NAMA[x]} ke {NAMA[y]}"] += 1
            e = "tidak ada" if h["status"] != SUPPORTED else "RF saja" if h["rd_we"] else "store saja" if h["tulis"] else "PC belok" if h["next"] != h["pc"] + 4 else "PC saja"
            b[f"efek commit: {e}"] += 1
            if h["status"] in (TARGET, ACCESS): b[f"{h['status']} setelah {len(f)} siklus"] += 1
    return b


def tulis_fsm(f):
    """Setiap jalur sah dari setiap state, lalu aliran acak. Kolom: is_memory, early, complete, state harap, enable harap (ir op ex mem mdr commit)."""
    r, s, j = random.Random(1301), "F", 0
    en = {"F": "100000", "D": "010000", "X": "001000", "M": "0001", "C": "000001"}
    arah = [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 1), (1, 0, 0)]                     # non-memori, memori, ditolak, ditolak (bit memori menyala), memori belum selesai
    for i in range(1200):
        m, e, c = arah[i // 12 % 5] if i < 120 else (r.randrange(2), r.randrange(2), int(r.random() < .7))
        f.write(f"{m}{e}{c} {'FDXMC'.index(s)} {en[s] + (str(c) + '0' if s == 'M' else '')}\n"); j += 1
        s = {"F": "D", "D": "C" if e else "X", "X": "M" if m else "C", "M": "C" if c else "M", "C": "F"}[s]
    return j


def tulis_bank(f, bagian):
    """Bank register: enable (ir, operand, exec, mdr), 9 sumber, 9 keluaran harapan SESUDAH tepi. Sumber selalu berubah tiap siklus."""
    r, q, j = random.Random(1302 if bagian == "operand" else 1303), [0] * 9, 0
    milik = {0: (0, 1), 1: (2, 3, 4), 2: (5, 6, 7), 3: (8,)}
    for i in range(1500):
        if i < 200: e = [int(x == i % 5) for x in range(4)]                              # urutan fase F D X M C
        else: e = [int(r.random() < .25) for _ in range(4)]
        s = [r.getrandbits(32) for _ in range(9)]; s[6] &= 1; s[7] &= 1
        for g, idx in milik.items():
            if e[g]:
                for n in idx: q[n] = s[n]
        f.write(f"{''.join(map(str, e))} {' '.join(f'{v:x}' for v in s)} {' '.join(f'{v:x}' for v in q)}\n"); j += 1
    return j


def tulis_gerbang(f):
    for c, a, rf, st in itertools.product((0, 1), repeat=4):
        ya = c and a
        f.write(f"{c}{a}{rf}{st} {int(ya and rf)}{int(ya and st)}{int(ya)}\n")
    return 16


if __name__ == "__main__":
    m, s = sys.argv[1], sys.argv[2:]
    if m == "program":
        n = int((s[2:3] or ["0"])[0])
        P = dict(abc=ABC, kampanye=ABC + TERARAH + BERHENTI + [acak_program(x) for x in LIMA_SEED],
                 rilis=ABC + TERARAH + BERHENTI + [DEMO] + [acak_program(x) for x in LIMA_SEED] + [acak_program(20000 + i, salah=i % 3 == 0) for i in range(n)])[s[0]]
        with open(s[1], "w", newline="\n") as f: j = sum(tulis(f, p, baris=baris_fase(p)) for p in P)
        J = [p.jalankan()[0] for p in P]
        print(f"{len(P)} program, {j} instruksi, {sum(len(fase(h)) for x in J for h in x)} siklus menurut model jadwal -> {s[1]}")
        if s[3:]: simpan_coverage({**coverage(J), **coverage_fase(J)}, s[3])
    else:
        ke = s[-1]
        with open(ke, "w", newline="\n") as f: print({"fsm": lambda: tulis_fsm(f), "bank": lambda: tulis_bank(f, s[0]), "gerbang": lambda: tulis_gerbang(f)}[m](), "vektor ->", ke)
