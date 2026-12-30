"""Model acuan ALU, diturunkan dari kontrak Tabel 4.8.

Sengaja berbeda bentuk dari RTL: overflow = hasil matematis di luar jangkauan signed,
borrow = perbandingan a >= b, geser = perkalian/pembagian pangkat dua. RTL memakai XOR bit tanda,
~b + 1, dan operator geser, jadi kesalahan rumus tidak otomatis muncul di kedua sisi.
"""
import random, sys

OPS = ["ADD", "SUB", "AND", "OR", "XOR", "SLL", "SRL", "SRA", "SLT", "SLTU"]
KODE = {n: i for i, n in enumerate(OPS)}
MOD = 2 ** 32


def s32(x):
    return x - MOD if x >= MOD // 2 else x


def aritmetika(a, b, kurang, lebar=32):
    """Hasil, carry, dan overflow untuk lebar berapa pun."""
    m = 2 ** lebar
    tanda = lambda x: x - m if x >= m // 2 else x
    tepat = tanda(a) - tanda(b) if kurang else tanda(a) + tanda(b)
    carry = int(a >= b) if kurang else int(a + b >= m)
    return tepat % m, carry, int(not -(m // 2) <= tepat < m // 2)


def alu_model(a, b, op):
    a, b, n = a % MOD, b % MOD, b % 32
    carry = overflow = illegal = 0
    nama = OPS[op] if 0 <= op < len(OPS) else None
    if nama in ("ADD", "SUB"):
        hasil, carry, overflow = aritmetika(a, b, nama == "SUB")
    elif nama in ("AND", "OR", "XOR"):
        f = {"AND": lambda x, y: x * y, "OR": lambda x, y: max(x, y), "XOR": lambda x, y: (x + y) % 2}[nama]
        hasil = sum(f(a // 2 ** i % 2, b // 2 ** i % 2) * 2 ** i for i in range(32))
    elif nama == "SLL":
        hasil = a * 2 ** n % MOD
    elif nama == "SRL":
        hasil = a // 2 ** n
    elif nama == "SRA":
        hasil = s32(a) // 2 ** n % MOD          # pembagian Python membulatkan ke bawah = isi bit tanda
    elif nama == "SLT":
        hasil = int(s32(a) < s32(b))
    elif nama == "SLTU":
        hasil = int(a < b)
    else:
        hasil, illegal = 0, 1
    return dict(result=hasil, zero=int(hasil == 0), negative=int(hasil >= MOD // 2),
                carry=carry, overflow=overflow, illegal=illegal)


BATAS = [0x00000000, 0x00000001, 0x00000002, 0x7FFFFFFF, 0x80000000, 0xFFFFFFFE, 0xFFFFFFFF, 0xAAAAAAAA, 0x55555555]


def vektor(seed, n_acak):
    r = random.Random(seed)
    for op in range(16):
        for a in BATAS:
            for b in BATAS:
                yield a, b, op
        for _ in range(n_acak):
            yield r.getrandbits(32), r.getrandbits(32), op
    for a in (0x80000000, 0x7FFFFFFF, 0xA5A55A5A):
        for n in range(32):
            for op in (5, 6, 7):
                yield a, n, op
                yield a, 0xFFFFFFE0 | n, op


if __name__ == "__main__":
    n = 0
    with open(sys.argv[1], "w", newline="\n") as f:
        for a, b, op in vektor(int(sys.argv[2]), int(sys.argv[3])):
            m = alu_model(a, b, op)
            f.write(f"{a:08x} {b:08x} {op:x} {m['result']:08x} {m['zero']} {m['negative']} {m['carry']} {m['overflow']} {m['illegal']}\n")
            n += 1
    print(f"{n} vektor -> {sys.argv[1]} (seed {sys.argv[2]})")
