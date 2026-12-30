"""Alat bantu notebook: lokasi repo, tabel, CSV, dan pencatat PASS/FAIL."""
import csv, os, pathlib, platform, sys

AKAR = pathlib.Path(__file__).resolve().parent.parent
_bab, _cek = "", []


def siapkan(bab):
    global _bab
    _bab = bab
    os.chdir(AKAR)
    sys.path[:0] = [str(p) for p in sorted(AKAR.glob("CH0*/model"))]
    os.makedirs(f"evidence/chapter{bab[2:]}", exist_ok=True)
    print(f"{bab} | Python {platform.python_version()} | folder kerja = akar repo")


def tabel(judul_kolom, baris, simpan=None):
    baris = [list(map(str, b)) for b in baris]
    lebar = [max(len(str(j)), *(len(b[i]) for b in baris)) for i, j in enumerate(judul_kolom)]
    for b in [list(map(str, judul_kolom)), ["-" * n for n in lebar], *baris]:
        print("  ".join(x.ljust(n) for x, n in zip(b, lebar)).rstrip())
    if simpan:
        with open(f"evidence/chapter{_bab[2:]}/{simpan}", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n"); w.writerow(judul_kolom); w.writerows(baris)
        print(f"-> evidence/chapter{_bab[2:]}/{simpan}")


def cek(nama, dapat, harap=True):
    ok = dapat == harap
    _cek.append((nama, ok))
    print(f"{'PASS' if ok else 'FAIL'}  {nama}" + ("" if ok else f": dapat {dapat!r}, harap {harap!r}"))


def rekap():
    gagal = [n for n, ok in _cek if not ok]
    print(f"{'FAIL' if gagal else 'PASS'} NB {_bab}: {len(_cek) - len(gagal)}/{len(_cek)} pemeriksaan lulus")
    assert not gagal, gagal
