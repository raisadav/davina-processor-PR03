#!/usr/bin/env python3
"""Gambar potongan VCD di sekitar kegagalan pertama, lengkap dengan anotasinya."""
import argparse, sys
from xml.sax.saxutils import escape

def baca(path):
    nama, data, lebar, t, lingkup = {}, {}, {}, 0, []
    for baris in open(path):
        k = baris.split()
        if not k:
            continue
        if k[0] == "$scope":
            lingkup.append(k[2])
        elif k[0] == "$upscope":
            lingkup.pop()
        elif k[0] == "$var":
            nama[".".join(lingkup + [k[4]])] = k[3]
            data.setdefault(k[3], [])
            lebar[k[3]] = int(k[2])
        elif baris[0] == "#":
            t = int(baris[1:])
        elif baris[0] in "01xzXZ":
            data[baris[1:].strip()].append((t, baris[0].lower()))
        elif baris[0] in "bB":
            v = k[0][1:].lower()          # VCD membuang nol di depan; kembalikan ke lebar aslinya
            data[k[1]].append((t, v.rjust(lebar[k[1]], v[0] if v[0] in "xz" else "0")))
    return nama, data, t

def hexa(v):
    return "x" if set(v) & set("xz") else format(int(v, 2), f"0{(len(v) + 3) // 4}x")


p = argparse.ArgumentParser()
p.add_argument("vcd"); p.add_argument("svg"); p.add_argument("waktu", type=int); p.add_argument("sinyal")
p.add_argument("--judul", default=""); p.add_argument("--pesan", default=""); p.add_argument("--lebar", type=int, default=60)
a = p.parse_args()
nama, data, _ = baca(a.vcd)
t0, t1 = max(0, a.waktu - a.lebar), a.waktu + max(3, a.lebar * 2 // 5)
KIRI, LEBAR, BARIS, ATAS = 170, 900, 34, 62
px = lambda t: KIRI + (t - t0) / (t1 - t0) * LEBAR
el, y = [], ATAS
for s in a.sinyal.split(","):
    # nama terpendek yang berakhiran s, jadi "q_o" memilih sinyal di level teratas
    c = sorted((n for n in nama if n == s or n.endswith("." + s)), key=lambda n: (n.count("."), n))
    if not c:
        sys.exit(f"sinyal {s} tidak ada di {a.vcd}")
    d = data[nama[c[0]]]
    seg = [(t0, v) for t, v in d if t <= t0][-1:]
    for t, v in d:
        if t0 < t <= t1:
            if seg and seg[-1][0] == t:
                seg.pop()
            seg.append((t, v))
    seg.append((t1, None))
    el.append(f'<text x="{KIRI - 10}" y="{y + 16}" text-anchor="end">{escape(s)}</text>')
    satu = all(len(v) == 1 for _, v in d)
    for (ta, v), (tb, vn) in zip(seg, seg[1:]):
        xa, xb = px(ta), px(tb)
        if satu and v in "01":
            h = y + (2 if v == "1" else 22)
            el.append(f'<path d="M{xa:.1f} {h}H{xb:.1f}' + (f"V{y + (2 if vn == '1' else 22)}" if vn in ("0", "1") else "") + '" class="g"/>')
        else:
            el.append(f'<rect x="{xa:.1f}" y="{y + 2}" width="{xb - xa:.1f}" height="20" class="{"x" if set(v) & set("xz") else "b"}"/>')
            if xb - xa > 9 * len(hexa(v)):
                el.append(f'<text x="{(xa + xb) / 2:.1f}" y="{y + 16}" text-anchor="middle">{hexa(v)}</text>')
    y += BARIS
langkah = max(1, (t1 - t0) // 10)
for t in range(t0, t1 + 1, langkah):
    el.append(f'<text x="{px(t):.1f}" y="{y + 14}" text-anchor="middle" class="s">{t}</text>')
xf = px(a.waktu)
el.append(f'<path d="M{xf:.1f} {ATAS - 8}V{y}" class="m"/><text x="{xf - 5:.1f}" y="{ATAS - 12}" text-anchor="end" class="r">gagal pertama, t={a.waktu}</text>')
W, H = KIRI + LEBAR + 30, y + 26
open(a.svg, "w", newline="\n").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="monospace" font-size="13">'
    '<style>.g{fill:none;stroke:#1f5fa8;stroke-width:2}.b{fill:#e4edf7;stroke:#1f5fa8}.x{fill:#f3c9c9;stroke:#c0392b}'
    '.m{stroke:#c0392b;stroke-width:2;stroke-dasharray:6 4}.r{fill:#c0392b}.s{font-size:11px;fill:#555}</style>'
    f'<rect width="{W}" height="{H}" fill="#fff"/><text x="12" y="20" font-weight="bold">{escape(a.judul)}</text>'
    f'<text x="12" y="38" class="s">{escape(a.pesan)}</text>' + "".join(el) + "</svg>\n")
