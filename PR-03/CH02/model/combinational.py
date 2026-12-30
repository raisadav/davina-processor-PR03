"""Model Bab 2: ditulis dari kontrak (daftar, kamus, relasi), bukan dari bentuk case di RTL."""
import random, sys


def mux(values, select):
    if not 0 <= select < len(values):
        raise ValueError("select di luar jangkauan")
    return values[select]


def decode(index, width, enable=True):
    if width <= 0:
        raise ValueError("width harus positif")
    if not 0 <= index < 2 ** width:
        raise ValueError("index di luar jangkauan")
    return 2 ** index if enable else 0


def priority(request, width=8):
    aktif = [i for i in range(width) if request >> i & 1]
    return (max(aktif), 1) if aktif else (0, 0)


FIELD = {"rs1": (19, 15), "rs2": (24, 20), "rd": (11, 7)}


def ambil(word, hi, lo):
    return int(format(word, "032b")[31 - hi:32 - lo], 2)     # lewat string, bukan geser dan mask


def router(rs1, rs2, rd, sel):
    try:
        f = mux([rs1, rs2, rd], sel)
    except ValueError:
        return 0, 0, 1
    return f, decode(f, 5), 0


SAMPEL = [0x003100B3, 0x00012083, 0x00112223, 0x00000013, 0x00C283B3, 0x40C283B3]


def vektor(seed):
    r = random.Random(seed)
    tiga = [tuple(ambil(w, *FIELD[k]) for k in ("rs1", "rs2", "rd")) for w in SAMPEL]
    tiga += [(i, (i + 11) % 32, (i + 21) % 32) for i in range(32)]
    tiga += [tuple(r.randrange(32) for _ in range(3)) for _ in range(100)]
    for t in tiga:
        for sel in range(4):
            yield (*t, sel, *router(*t, sel))


if __name__ == "__main__":
    n = 0
    with open(sys.argv[1], "w", newline="\n") as f:
        for rs1, rs2, rd, sel, fld, hot, ill in vektor(int(sys.argv[2])):
            f.write(f"{rs1:02x} {rs2:02x} {rd:02x} {sel:x} {fld:02x} {hot:08x} {ill}\n")
            n += 1
    print(f"{n} vektor -> {sys.argv[1]} (seed {sys.argv[2]})")
