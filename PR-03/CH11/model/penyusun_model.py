"""Oracle penyusun status dan commit Bab 11: bertanya "instruksi macam apa ini?" lalu menjawab satu kategori.
Pakai: python3 CH11/model/penyusun_model.py status|commit <berkas> [csv]"""
import itertools, random, sys

KATEGORI = ["SUPPORTED", "DEFERRED", "ILLEGAL", "ACCESS_MISALIGNED", "TARGET_MISALIGNED"]


def kategori(kelas, cacat_internal, akses_miring, target_miring):
    """kelas: biasa | memori | memori-cacat | sistem | cacat"""
    if kelas in ("cacat", "memori-cacat") or cacat_internal: return "ILLEGAL"
    if kelas == "sistem": return "DEFERRED"
    if kelas == "memori": return "ACCESS_MISALIGNED" if akses_miring else "SUPPORTED"
    return "TARGET_MISALIGNED" if target_miring else "SUPPORTED"


def status(f, _):
    """Kolom masukan: aktif, ch9 sup/def/ill, load, store, mem sup/ill, internal, akses, target."""
    asal = {"biasa": ("100", "00", "00"), "sistem": ("010", "00", "00"), "cacat": ("001", "00", "00"), "memori load": ("010", "10", "10"), "memori store": ("010", "01", "10"), "memori-cacat load": ("010", "10", "01"), "memori-cacat store": ("010", "01", "01")}
    j = 0
    for (nama, (c9, ls, ms)), aktif, internal, akses, target in itertools.product(asal.items(), "10", "01", "01", "01"):
        k = kategori(nama.split()[0], internal == "1", akses == "1", target == "1")
        if aktif == "0" and k == "SUPPORTED": k = None                     # selama reset tidak ada yang diterima
        harap = "".join("1" if k == n else "0" for n in KATEGORI)
        f.write(f"{aktif}{c9}{ls}{ms}{internal}{akses}{target} {harap} {nama.replace(' ', '-')}\n"); j += 1
    return j


def commit(f, csv):
    """Semua 128 kombinasi bit kendali x nilai acak. Kolom: sup/def/ill/akses/target, legacy_we, load, legacy, data load."""
    r, j = random.Random(1102), 0
    g = open(csv, "w", newline="\n") if csv else None
    if g: g.write("raw_supported,deferred,illegal,access_mis,target_mis,legacy_rf_we,load,accept,rf_we,sumber_writeback\n")
    for bit in itertools.product((0, 1), repeat=7):
        terima = bit[0] == 1 and not any(bit[1:5])
        tulis = terima and (bit[5] or bit[6])
        if g: g.write(",".join(map(str, bit)) + f",{int(terima)},{int(tulis)},{'data load' if bit[6] else 'hasil Bab 8'}\n")
        for _ in range(8):
            a, b = r.getrandbits(32), r.getrandbits(32)
            f.write(f"{''.join(map(str, bit))} {a:08x} {b:08x} {int(terima)}{int(tulis)} {b if bit[6] else a:08x}\n"); j += 1
    return j


if __name__ == "__main__":
    with open(sys.argv[2], "w", newline="\n") as f: print(dict(status=status, commit=commit)[sys.argv[1]](f, (sys.argv[3:] or [None])[0]), "vektor")
