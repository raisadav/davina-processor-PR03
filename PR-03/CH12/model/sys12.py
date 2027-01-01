#!/usr/bin/env python3
"""Bab 12, latihan yang menjalankan sesuatu. Jalankan di container dari akar PR-03, sesudah regresi CH11 dan CH14.

  SYS12-001  ramalan gelombang dari HDS saja (RAMALAN di bawah, ditulis tangan), dibekukan dengan hash, baru disimulasikan
  SYS12-003  satu hasil (RTL11-004) diulang di folder kosong dengan vektor yang dibuat ulang, lalu dibandingkan hash-nya
  SYS12-005  model perilaku SRAM IHP disimulasikan: kapan data bacanya datang?
Pakai: python3 CH12/model/sys12.py
"""
import csv, hashlib, os, pathlib, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

A = pathlib.Path(__file__).resolve().parents[2]
os.chdir(A); sys.path[:0] = [str(A / f"CH{n}/model") for n in (14, 12, 11)]
import arsitektur as ar, jadwal_pl as pl
from dokumen import SRAM, NAMA_SRAM
E = "evidence/chapter12"; os.makedirs(E, exist_ok=True); os.makedirs("build/CH12", exist_ok=True)
sh = lambda c, **k: subprocess.run(c, shell=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **k)
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# Sumber ramalan: HDS-PL-025, 028, 029 dan jadwal lima tahap. Stimulus: token 0 ADDI x10,x1,1; token 1 SW x2,4(x29); token 2 ADDI x11,x3,1.
# x1 = 00000101, x2 = 00000202, x3 = 00000303, x29 = 00002100. Kolom: siklus, valid IF..WB, commit, rf_we, rd, rd_data, mem_write
RAMALAN = """siklus,valid,commit,rf_we,rd,rd_data,mem_write
1,10000,0,0,0,00000000,0
2,11000,0,0,0,00000000,0
3,11100,0,0,0,00000000,0
4,01110,0,0,0,00000000,0
5,00111,1,1,10,00000102,0
6,00011,1,0,0,00000000,1
7,00001,1,1,11,00000304,0
"""


def sys001():
    f = f"{E}/SYS12-001_ramalan.csv"; pathlib.Path(f).write_text(RAMALAN, newline="\n"); h = sha(f)
    p = ar.Program("sys12-store", "addi x10, x1, 1; sw x2, 4(x29); addi x11, x3, 1", pl.Z); assert not pl.periksa_profil(p)
    with open("build/CH12/sys001.txt", "w", newline="\n") as g: ar.tulis(g, p, baris=pl.baris_jadwal(p, None), jejak=pl.jejak_lurus(p))
    c = f"vvp -n build/CH14/RTL14-005/bersih.vvp +id=SYS12-001 +prog=build/CH12/sys001.txt +pipa={E}/SYS12-001_teramati.csv +jejak={E}/SYS12-001_commit.csv +vcd={E}/SYS12-001.vcd"
    r = sh(c); rows = list(csv.DictReader(open(f"{E}/SYS12-001_teramati.csv")))
    amat = [[x["siklus"], x["valid_IF_ID_EX_MEM_WB"], x["commit"], x["rf_we"], x["rd"], x["rd_data"], x["mem_write"]] for x in rows]
    ram = [b.split(",") for b in RAMALAN.splitlines()[1:]]; beda = [(a[0], k, x, y) for a, b in zip(ram, amat) for k, x, y in zip(RAMALAN.splitlines()[0].split(","), a, b) if x != y]
    ok = r.returncode == 0 and not beda and len(ram) == len(amat)
    return ok, ["== SYS12-001 ==", f"ramalan dibekukan: sha256 {h}", f"$ {c}", r.stdout.strip(), f"beda ramalan dan gelombang: {beda or 'tidak ada'}", f"{'PASS' if ok else 'FAIL'} SYS12-001: {len(ram)} siklus x 6 sinyal"]


def sys003():
    log = open("evidence/chapter11/RTL11-004.log", encoding="utf-8").read().splitlines(); d = tempfile.mkdtemp(prefix="sys003_")
    k = next(x[2:] for x in log if x.startswith("$ iverilog") and "bersih.vvp" in x); j = next(x[2:] for x in log if x.startswith("$ vvp") and "bersih.vvp" in x); gen = next(x[2:] for x in log if x.startswith("$ python3"))
    for n in range(4, 12): shutil.copytree(f"CH{n:02}", f"{d}/CH{n:02}", ignore=shutil.ignore_patterns("diagram", "notebook"))
    shutil.copytree("tools", f"{d}/tools"); os.makedirs(f"{d}/build/CH11/RTL11-004"); os.makedirs(f"{d}/evidence/chapter11")
    r = [sh(c, cwd=d) for c in (gen, k, j)]; f = "evidence/chapter11/RTL11-004_dut.csv"; a, b = sha(f), sha(f"{d}/{f}") if os.path.exists(f"{d}/{f}") else "tidak ada"
    lulus = next((x for x in r[2].stdout.splitlines() if x.startswith("PASS")), "tidak ada PASS"); ok = all(x.returncode == 0 for x in r) and a == b; shutil.rmtree(d)
    sumber = sorted(set(re.findall(r"CH\d\d/\S+\.sv", k)))
    return ok, ["== SYS12-003 ==", *sh("iverilog -V | head -1; vvp -V | head -1; python3 --version").stdout.splitlines(), f"$ {gen}", f"$ {k}", f"$ {j}", lulus, *[f"sha256 {sha(s)[:16]}  {s}" for s in sumber], f"jejak tersimpan : {a}", f"jejak ulangan   : {b}", f"{'PASS' if ok else 'FAIL'} SYS12-003: kriteria = jejak commit sama bit demi bit; log boleh berbeda di tanggal"]


TB = """`timescale 1ns/10ps
module tb; reg clk=0, men=0, wen=0, ren=0; reg [7:0] a=0; reg [31:0] d=0, bm=0; wire [31:0] q; integer n=0;
SRAM_1P_behavioral_bm_bist #(.P_DATA_WIDTH(32), .P_ADDR_WIDTH(8)) m(.A_ADDR(a), .A_DIN(d), .A_BM(bm), .A_MEN(men), .A_WEN(wen), .A_REN(ren), .A_CLK(clk), .A_DLY(1'b1), .A_DOUT(q), .A_BIST_EN(1'b0), .A_BIST_ADDR(8'd0), .A_BIST_DIN(32'd0), .A_BIST_BM(32'd0), .A_BIST_MEN(1'b0), .A_BIST_WEN(1'b0), .A_BIST_REN(1'b0), .A_BIST_CLK(1'b0));
always #5 clk=~clk;
initial begin
  @(negedge clk) men=1; wen=1; a=8'd5; d=32'h11223344; bm=32'hFFFFFFFF; @(negedge clk) a=8'd6; d=32'hA1B2C3D4; @(negedge clk) a=8'd5; d=32'h0000AA00; bm=32'h0000FF00;
  @(negedge clk) wen=0; ren=1; a=8'd5; #1 $display("alamat 5 dipasang, sebelum tepi clock : q=%h", q); @(posedge clk) #1 $display("sesudah tepi clock                    : q=%h", q);
  @(negedge clk) a=8'd6; #1 $display("alamat 6 dipasang, sebelum tepi clock : q=%h", q); if (q !== 32'h1122AA44) n=n+1; @(posedge clk) #1 $display("sesudah tepi clock                    : q=%h", q); if (q !== 32'hA1B2C3D4) n=n+1;
  $display("%s SRAM", n==0 ? "PASS" : "FAIL"); $finish; end
endmodule
"""


def sys005():
    pathlib.Path("build/CH12/tb_sram.v").write_text(TB, newline="\n"); s = SRAM / "verilog/RM_IHPSG13_1P_core_behavioral_bm_bist.v"
    c = f"iverilog -g2012 -o build/CH12/sram.vvp {s} build/CH12/tb_sram.v && vvp -n build/CH12/sram.vvp"; r = sh(c); ok = "PASS SRAM" in r.stdout
    doc = (SRAM / f"doc/{NAMA_SRAM}.txt").read_text(encoding="utf-8", errors="ignore"); t = re.search(r"Clock to Data Out \| Delay +\| Rising +\| ([\d.e+]+) +\| ([\d.e+]+) +\| ([\d.e+]+)", doc)
    isi = [[p.relative_to(SRAM).as_posix(), p.stat().st_size, sha(p)[:16]] for p in sorted(SRAM.rglob(f"{NAMA_SRAM}*")) if p.is_file()] + [[s.relative_to(SRAM).as_posix(), s.stat().st_size, sha(s)[:16]]]
    with open(f"{E}/SYS12-005_inventaris.csv", "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(["berkas", "byte", "sha256_16"]); w.writerows(isi)
    return ok and bool(t), ["== SYS12-005 ==", f"paket: {SRAM} ({NAMA_SRAM}), Copyright 2025 IHP PDK Authors, Apache-2.0", f"$ {c}", r.stdout.strip(), f"datasheet, clock ke data: {float(t[1])} ns (1,08 V 125C), {float(t[3])} ns (1,20 V 25C), {float(t[2])} ns (1,32 V -55C)", f"{'PASS' if ok else 'FAIL'} SYS12-005: data baca baru berganti sesudah tepi clock, jadi bukan memori zero-wait"]


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as t: h = list(t.map(lambda f: f(), (sys001, sys003, sys005)))
    for n, (ok, l) in zip(("SYS12-001", "SYS12-003", "SYS12-005"), h): open(f"{E}/{n}.log", "w", newline="\n").write("\n".join(l) + "\n"); print("\n".join(l[-4:]))
    sys.exit(not all(ok for ok, _ in h))
