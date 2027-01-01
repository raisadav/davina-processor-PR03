#!/usr/bin/env python3
"""Regresi PASS -> mutan FAIL -> repair PASS untuk semua latihan RTL.

Pakai (di dalam lab):
    python3 tools/regresi.py                 semua bab yang punya uji.py
    python3 tools/regresi.py CH04            satu bab
    python3 tools/regresi.py --id RTL4-005   satu latihan
    python3 tools/regresi.py --sva            hanya assertion temporal di Verilator (berat, satu per satu)

Tiap latihan didaftarkan di CHxx/uji.py. Mutan dibuat dengan mengganti satu potong
teks pada SALINAN RTL di build/, jadi RTL asli tidak pernah disentuh. "Repair" berarti
menjalankan kembali RTL asli; hash-nya dicatat supaya terbukti sama.
"""
import argparse, concurrent.futures as cf, csv, datetime, hashlib, importlib.util
import os, pathlib, re, shutil, subprocess, sys, time

AKAR = pathlib.Path(__file__).resolve().parent.parent
os.chdir(AKAR)
os.makedirs("/tmp/verilator", exist_ok=True)
os.environ.setdefault("CCACHE_DIR", "/tmp/ccache")


def jalan(cmd, batas=170):
    try:
        p = subprocess.run(cmd, shell=True, text=True, timeout=batas,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return p.returncode, p.stdout.strip()
    except subprocess.TimeoutExpired:
        return 124, "TIMEOUT"


def lint(top, berkas):
    c = f"verilator --lint-only -Wall -Itools --top-module {top} " + " ".join(berkas)
    rc, out = jalan(c)
    return c, rc, "\n".join(l for l in out.splitlines() if not l.startswith("- "))


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def versi():
    b = lambda c: jalan(c)[1].splitlines()[0]
    return {"iverilog": b("iverilog -V"), "verilator": b("verilator --version"),
            "yosys": b("yosys -V"), "python": b("python3 --version")}


def cari(bab, nama):
    """Berkas dicari di bab sendiri dulu; path berisi '/' dihitung dari akar repo."""
    if "/" in nama:
        return nama
    for d in ("rtl", "tb", "assertions"):
        if (AKAR / bab / d / nama).exists():
            return f"{bab}/{d}/{nama}"
    raise FileNotFoundError(f"{bab}: {nama}")


class Latihan:
    def __init__(self, bab, t, sva):
        if sva:                                                          # berkas sendiri, supaya boleh berjalan bersamaan dengan regresi biasa
            os.makedirs("build/sva", exist_ok=True)
            pisah = lambda s: re.sub(r"evidence/chapter\d+/", "build/sva/", re.sub(r"\bbuild/", "build/sva/", s))
            t = {**t, **{k: pisah(t[k]) for k in ("gen", "args") if k in t}}
        self.bab, self.t, self.sva = bab, t, sva
        self.id = t["id"]
        self.kerja = f"build/{bab}/{self.id}{'_sva' if sva else ''}"
        self.bukti = f"evidence/chapter{bab[2:]}"
        self.log, self.hasil, self.salah = [], [], []
        shutil.rmtree(self.kerja, ignore_errors=True)
        os.makedirs(self.kerja, exist_ok=True)
        os.makedirs(self.bukti, exist_ok=True)
        self.rtl = [cari(bab, f) for f in t["rtl"]]
        self.tb = [cari(bab, f) for f in t.get("tb_tambahan", [])] + [cari(bab, t["tb"])]
        self.top = pathlib.Path(t["tb"]).stem
        self.args = " ".join([f"+seed={t['seed']}"] if "seed" in t else []) + " " + t.get("args", "")

    def tulis(self, *baris):
        self.log += baris

    def cek(self, syarat, nama, rinci=""):
        self.hasil.append((nama, "OK" if syarat else "SALAH", rinci))
        if not syarat:
            self.salah.append(nama)
        return syarat

    def icarus(self, tag, rtl, vcd=None):
        sim = f"{self.kerja}/{tag}.vvp"
        c1 = f"iverilog -g2012 -Wall -Itools -s {self.top} -o {sim} " + " ".join(rtl + self.tb)
        rc, out = jalan(c1)
        self.tulis(f"$ {c1}")
        out = "\n".join(l for l in out.splitlines() if "timescale" not in l)
        if out:
            self.tulis(out)
        if rc:
            return "ERROR-KOMPILASI", out
        c2 = f"vvp -n {sim} {self.args}" + (f" +vcd={vcd}" if vcd else "")
        rc, out = jalan(c2)
        out = "\n".join(l for l in out.splitlines() if not l.startswith("VCD info"))
        self.tulis(f"$ {c2.strip()}", out, f"[kode keluar {rc}]")
        if rc == 0 and re.search(r"^PASS ", out, re.M):
            return "PASS", out
        return ("FAIL" if re.search(r"^FAIL ", out, re.M) else "ERROR"), out

    def verilator(self, tag, rtl, args=""):
        d = f"/tmp/verilator/{self.id}_{tag}"        # disk internal container, jauh lebih cepat dari folder Windows
        sva = [cari(self.bab, f) for f in self.t.get("sva", [])]
        c1 = (f"verilator --binary --timing --assert -Wno-fatal -Wno-lint -Wno-style -j 1 "
              f"-MAKEFLAGS 'OPT_FAST=-O0 OPT_SLOW=-O0 OPT_GLOBAL=-O0' -Itools --top-module {self.top} --prefix Vsim --Mdir {d} -o sim "
              + " ".join(rtl + sva + self.tb))
        rc, out = jalan(c1)
        self.tulis(f"$ {c1}")
        if rc:
            self.tulis(out[-3000:])
            return "ERROR-KOMPILASI", out
        rc, out = jalan(f"{d}/sim {self.args} {args}")
        out = "\n".join(l for l in out.splitlines() if not l.startswith("- "))
        self.tulis(f"$ {d}/sim {self.args} {args}", out, f"[kode keluar {rc}]")
        return ("PASS" if rc == 0 and re.search(r"^PASS ", out, re.M) else "FAIL"), out

    def yosys(self, tag, rtl, top):
        slang = any("_pkg" in r for r in rtl)                            # struct dan package dibaca lewat slang
        baca = f"read_slang {' '.join(rtl)} --top {top}" if slang else f"read_verilog -sv {' '.join(rtl)}"
        s = (f"{baca}; hierarchy -check -top {top}; proc; "
             f"check -assert; select -assert-none t:$dlatch t:$adlatch; synth -top {top}; "
             f"check -assert; select -assert-none t:$_DLATCH_*; tee -o {self.kerja}/{tag}.stat stat")
        cmd = f"yosys {'-m slang ' if slang else ''}-p '{s}'"
        rc, out = jalan(cmd)
        self.tulis(f"$ {cmd}", *([out[-1500:]] if rc else []))
        return rc, out

    def mutasi(self, m):
        """Salin RTL ke build/ lalu ganti tepat satu potong teks."""
        d = f"{self.kerja}/{m['id']}"
        os.makedirs(d, exist_ok=True)
        keluar = []
        for f in self.rtl:
            if pathlib.Path(f).name == m["file"]:
                teks = pathlib.Path(f).read_text()
                n = teks.count(m["dari"])
                if n != 1:
                    raise ValueError(f"{self.id}/{m['id']}: potongan ditemukan {n}x di {f}")
                baru = f"{d}/{m['file']}"
                pathlib.Path(baru).write_text(teks.replace(m["dari"], m["jadi"]))
                keluar.append(baru)
            else:
                keluar.append(f)
        return keluar

    def utama(self):
        t = self.t
        if "gen" in t:
            rc, out = jalan(t["gen"])
            self.tulis("== 0. VEKTOR DARI MODEL INDEPENDEN ==", f"$ {t['gen']}", out, "")
            self.cek(rc == 0, "vektor")
        self.tulis("== 1. RTL BERSIH, harus PASS ==")
        st, out = self.icarus("bersih", self.rtl)
        self.cek(st == "PASS", "PASS awal", next((l for l in out.splitlines() if l.startswith("PASS")), st))
        if t.get("lint", True):
            c, rc, out = lint(t["top"], self.rtl)
            self.tulis("", "== 2. LINT ==", f"$ {c}", out or "(tidak ada peringatan)")
            self.cek(rc == 0 and not out, "lint")
        if t.get("sintesis", True):
            self.tulis("", "== 3. SINTESIS GENERIK (cek latch dan loop) ==")
            rc, out = self.yosys("sintesis", self.rtl, t["top"])
            stat = pathlib.Path(f"{self.kerja}/sintesis.stat")
            self.tulis(stat.read_text().strip() if rc == 0 else out[-2500:])
            self.cek(rc == 0, "sintesis")
        for e in t.get("elab_tolak", []):
            self.tulis("", "== KONFIGURASI TERLARANG, elaborasi harus ditolak ==")
            c = f"iverilog -g2012 {e['opsi']} -s {e['top']} -o {self.kerja}/tolak.vvp " + " ".join(self.rtl + [cari(self.bab, e["tb"])])
            rc, out = jalan(c)
            self.tulis(f"$ {c}", out, f"[kode keluar {rc}]")
            self.cek(rc != 0 and re.search(e["harap"], out), f"elaborasi ditolak {e['opsi']}")
        for m in t.get("mutan", []):
            self.tulis("", f"== MUTAN {m['id']}: {m['nama']} ==", f"berkas  : {m['file']}",
                       f"semula  : {m['dari'].strip()}", f"menjadi : {m['jadi'].strip() or '(dihapus)'}")
            berkas = self.mutasi(m)
            gb = t.get("gelombang")
            vcd = f"{self.kerja}/{m['id']}.vcd" if gb and gb.get("mutan", t["mutan"][0]["id"]) == m["id"] else None
            st, out = self.icarus(m["id"], berkas, vcd)
            pertama = next((l for l in out.splitlines() if l.startswith("FAIL")), "")
            ok = st == "FAIL" and re.search(m.get("harap", "."), pertama)
            self.cek(ok, f"mutan {m['id']} FAIL", f"{m['nama']} | {pertama or st}")
            if m.get("lint"):
                c, rc, out = lint(t["top"], berkas)
                self.tulis(f"$ {c}", out[:1500] or "(lint TIDAK memberi peringatan)")
            if m.get("yosys"):
                rc, out = self.yosys(m["id"], berkas, t["top"])
                cocok = [l for l in out.splitlines() if re.search(m["yosys"], l)]
                self.tulis(*cocok[:3])
                self.cek(rc != 0 and cocok, f"mutan {m['id']} ditolak Yosys", cocok[0].strip() if cocok else "")
            if vcd and pertama:
                svg = f"{self.bukti}/{self.id}_{m['id']}_gelombang.svg"
                waktu = re.search(r"t=(\d+)", pertama).group(1)
                sinyal = ",".join(gb["sinyal"])
                rc, out = jalan(f"python3 tools/gelombang.py {vcd} {svg} {waktu} {sinyal} "
                                f"--judul '{self.id} mutan {m['id']}: {m['nama']}' --pesan '{pertama}' --lebar {gb.get('lebar', 60)}")
                shutil.copy(vcd, f"{self.bukti}/{self.id}_{m['id']}.vcd") if os.path.getsize(vcd) < 200_000 else None
                self.tulis(f"gelombang: {svg} {out}".strip())
                self.cek(rc == 0, "gelombang", svg)
        for j in t.get("injeksi", []):
            self.tulis("", f"== INJEKSI STIMULUS: {j['nama']}, assertion harus menolak ==")
            c = f"vvp -n {self.kerja}/bersih.vvp {self.args} {j['args']}"
            rc, out = jalan(c)
            pertama = next((l for l in out.splitlines() if l.startswith("FAIL")), "")
            self.tulis(f"$ {c}", out, f"[kode keluar {rc}]")
            self.cek(rc != 0 and re.search(j["harap"], pertama), "injeksi ditolak", pertama)
        self.tulis("", "== REPAIR: RTL asli dijalankan ulang, harus PASS ==")
        st, out = self.icarus("repair", self.rtl)
        self.cek(st == "PASS", "PASS setelah repair", next((l for l in out.splitlines() if l.startswith("PASS")), st))
        return self

    def assertion(self):
        t = self.t
        if "gen" in t:
            rc, out = jalan(t["gen"])
            self.tulis("", "== VEKTOR DARI MODEL INDEPENDEN ==", f"$ {t['gen']}", out)
            self.cek(rc == 0, "vektor")
        self.tulis("", "== SIMULATOR KEDUA + ASSERTION TEMPORAL (Verilator) ==")
        st, out = self.verilator("bersih", self.rtl)
        self.cek(st == "PASS", "Verilator+SVA PASS", st)
        m = next(x for x in t["mutan"] if x["id"] == t["sva_mutan"])
        self.tulis(f"-- mutan {m['id']} dengan pemeriksaan testbench dimatikan (+hanya_sva) --")
        st, out = self.verilator(m["id"], self.mutasi(m), "+hanya_sva")
        kena = next((l for l in out.splitlines() if re.search("SVA|invariant", l)), "")
        self.cek(st == "FAIL" and kena, f"SVA menangkap {m['id']}", kena.strip())
        return self

    def simpan(self, ver, tgl):
        kepala = [f"LATIHAN  : {self.id} - {self.t['judul']}", f"TANGGAL  : {tgl}",
                  *[f"ALAT     : {v}" for v in ver.values()],
                  f"SEED     : {self.t.get('seed', 'tidak memakai angka acak')}",
                  *[f"SHA256   : {sha(f)}  {f}" for f in self.rtl + self.tb], "",
                  "RINGKASAN"] + [f"  [{s:5}] {n}" + (f" -> {r}" if r else "") for n, s, r in self.hasil]
        kepala += [f"STATUS   : {'LULUS' if not self.salah else 'GAGAL: ' + ', '.join(self.salah)}", ""]
        pathlib.Path(f"{self.bukti}/{self.id}{'_sva' if self.sva else ''}.log").write_text("\n".join(kepala + self.log) + "\n", newline="\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bab", nargs="*")
    ap.add_argument("--id")
    ap.add_argument("--sva", action="store_true")
    ap.add_argument("-j", type=int, default=4)
    a = ap.parse_args()
    t0, ver = time.time(), versi()
    tgl = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    daftar = []
    for f in sorted(AKAR.glob("CH*/uji.py")):
        bab = f.parent.name
        if a.bab and bab not in a.bab:
            continue
        sp = importlib.util.spec_from_file_location(bab, f)
        mod = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(mod)
        daftar += [(bab, t) for t in mod.TESTS if (not a.id or t["id"] == a.id) and (not a.sva or "sva" in t)]
    if not daftar:
        sys.exit("Tidak ada latihan yang cocok.")
    semua = []

    def satu(x):
        lat = Latihan(*x, a.sva)
        return lat.assertion() if a.sva else lat.utama()
    with cf.ThreadPoolExecutor(1 if a.sva else a.j) as ex:
        for lat in ex.map(satu, daftar):
            lat.simpan(ver, tgl)
            n = sum(1 for h in lat.hasil if "mutan" in h[0] and h[0].endswith("FAIL") and h[1] == "OK")
            ket = "SVA lulus dan menangkap mutan" if a.sva and not lat.salah else f"{n} mutan tertangkap"
            print(f"{'LULUS' if not lat.salah else 'GAGAL'}  {lat.id:14} {ket}  {lat.t['judul']}"
                  + (f"  <- {lat.salah}" if lat.salah else ""), flush=True)
            semua.append(lat)
    for bab in {l.bab for l in semua}:
        if a.id:
            continue
        with open(f"evidence/chapter{bab[2:]}/manifest{'_sva' if a.sva else ''}.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["latihan", "pemeriksaan", "hasil", "rincian"])
            for l in semua:
                if l.bab == bab:
                    w.writerows([l.id, *h] for h in [(n, s, r) for n, s, r in l.hasil])
    buruk = [l.id for l in semua if l.salah]
    print(f"\n{len(semua) - len(buruk)}/{len(semua)} latihan lulus dalam {time.time() - t0:.0f} detik")
    sys.exit(1 if buruk else 0)


if __name__ == "__main__":
    main()
