"""Model Bab 1. Representasi internal: integer Python (alasan: ADR-CH01-001)."""
import random, sys


def mask(width):
    if width <= 0:
        raise ValueError("width harus positif")
    return (1 << width) - 1


def to_bits(value, width):
    """Pola bit fixed-width; bit paling kiri adalah MSB."""
    return format(value & mask(width), f"0{width}b")


def as_unsigned(value, width):
    return value & mask(width)


def as_signed(pattern, width):
    """MSB berbobot negatif: jumlahkan bobot tiap bit, tidak memakai rumus ambang."""
    bits = to_bits(pattern, width)
    return -int(bits[0]) * (1 << (width - 1)) + sum(int(b) << i for i, b in enumerate(reversed(bits[1:])))


def field(word, hi, lo):
    if not 31 >= hi >= lo >= 0:
        raise ValueError(f"field [{hi}:{lo}] tidak sah")
    return (word >> lo) & mask(hi - lo + 1)


STANDAR = [(31, 25), (24, 20), (19, 15), (14, 12), (11, 7), (6, 0)]


def inspect(teks, slices=STANDAR):
    word = int(teks, 16)
    if not 0 <= word <= mask(32):
        raise ValueError("word harus muat 32 bit")
    nilai = {s: field(word, *s) for s in slices}
    ulang = 0
    for (hi, lo), v in nilai.items():
        ulang |= v << lo
    penuh = sorted(slices, reverse=True)
    utuh = penuh[0][0] == 31 and penuh[-1][1] == 0 and all(a[1] == b[0] + 1 for a, b in zip(penuh, penuh[1:]))
    return {"hex": f"0x{word:08X}", "bin": to_bits(word, 32), "unsigned": word,
            "signed": as_signed(word, 32), "fields": nilai, "rekonstruksi": ulang, "slice_utuh": utuh}


SAMPEL = [0x003100B3, 0xFFF28293, 0x00000013, 0x00012083, 0x00112223, 0xFFFFFFFF, 0x00000000, 0x80000000]


def vektor(seed, n):
    r = random.Random(seed)
    pasang = [(w, 0x7F) for w in SAMPEL] + [(0xFFFFFFFF, 1 << i) for i in range(32)]
    pasang += [(r.getrandbits(32), r.getrandbits(32)) for _ in range(n)]
    for w, m in pasang:
        # harapan dihitung bit demi bit dari string, bukan dengan operator & seperti RTL
        h = "".join("1" if x == y == "1" else "0" for x, y in zip(to_bits(w, 32), to_bits(m, 32)))
        yield w, m, int(h, 2), int("1" in h)


if __name__ == "__main__":
    keluar, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    with open(keluar, "w", newline="\n") as f:
        k = [f.write(f"{w:08x} {m:08x} {h:08x} {z}\n") for w, m, h, z in vektor(seed, n)]
    print(f"{len(k)} vektor -> {keluar} (seed {seed})")
