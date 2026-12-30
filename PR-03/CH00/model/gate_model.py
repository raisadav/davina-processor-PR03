#!/usr/bin/env python3
"""Model acuan Bab 0, terpisah dari RTL. Jalankan dari akar PR-03.

Nilai harapan dihitung secara aritmetika (1 hanya jika jumlah masukan = 2), bukan dengan operator & seperti
di RTL. Model lalu dibandingkan dengan waveform mentah: RTL benar harus cocok di keempat kombinasi, dan
mutan OR harus menyimpang pertama kali pada a=0 b=1.
"""
import sys

B = "evidence/chapter00/"
ACUAN = {(a, b): int(a + b == 2) for a in (0, 1) for b in (0, 1)}

def sampel(berkas):
    """[(waktu, a, b, y)] dari sinyal tingkat testbench, nilai mapan di akhir tiap satuan waktu."""
    kode, nilai, hasil, dalam, t = {}, {}, [], 0, None
    def simpan():
        if t is not None and all(nilai.get(kode[s]) in ("0", "1") for s in "aby"):
            hasil.append((t, *(int(nilai[kode[s]]) for s in "aby")))
    for baris in open(berkas):
        k = baris.split()
        if not k: continue
        if k[0] == "$scope": dalam += 1
        elif k[0] == "$upscope": dalam -= 1
        elif k[0] == "$var" and dalam == 1 and k[4] in "aby": kode[k[4]] = k[3]
        elif k[0][0] == "#": simpan(); t = int(k[0][1:])
        elif k[0][0] in "01xz" and len(k) == 1: nilai[k[0][1:]] = k[0][0]
    simpan()
    return hasil

def periksa(berkas):
    s = sampel(berkas)
    return s, [x for x in s if x[3] != ACUAN[x[1], x[2]]]

benar, beda = periksa(B + "CH00-AND_benar.vcd")
_, beda_m = periksa(B + "CH00-AND_M1.vcd")
kombinasi = {x[1:3] for x in benar}
o = ["Model acuan Bab 0 terhadap waveform mentah", "", "a b | model | RTL benar"]
o += [f"{a} {b} |   {ACUAN[a, b]}   |   {next(x[3] for x in benar if x[1:3] == (a, b))}" for a, b in sorted(kombinasi)]
o += ["", f"RTL benar : {len(kombinasi)} dari 4 kombinasi, {len(beda)} perbedaan",
      f"Mutan OR  : perbedaan pertama a={beda_m[0][1]} b={beda_m[0][2]} y={beda_m[0][3]}, model={ACUAN[beda_m[0][1:3]]}" if beda_m else "Mutan OR  : tidak terdeteksi"]
lulus = len(kombinasi) == 4 and not beda and bool(beda_m) and beda_m[0][1:3] == (0, 1)
o.append("PASS MODEL-CH00" if lulus else "FAIL MODEL-CH00")
open(B + "MODEL_CH00.txt", "w", newline="\n").write("\n".join(o) + "\n")
print("\n".join(o)); sys.exit(not lulus)
