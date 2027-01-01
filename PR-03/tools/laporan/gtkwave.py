"""Tangkapan GTKWave untuk laporan. Pemakaian: adegan.py [nama ...]"""
import concurrent.futures as cf, math, os, re, subprocess, sys, time
from PIL import ImageGrab
K = "/tmp/gw"; OUT = "/foss/designs/build/lap"; os.makedirs(OUT, exist_ok=True)
E = "/foss/designs/evidence"

def baca(p):
    ids, d, t, dalam, top = {}, {}, 0, 0, None
    for l in open(p):
        k = l.split()
        if not k: continue
        if k[0] == "$scope":
            dalam += 1; top = top or k[2]
        elif k[0] == "$upscope": dalam -= 1
        elif k[0] == "$var" and dalam == 1:
            ids.setdefault(k[3], []).append((k[4], k[5] if k[5] != "$end" else "", int(k[2]))); d[k[3]] = []
        elif l[0] == "#": t = int(l[1:])
        elif l[0] in "01xz" and l[1:].strip() in d: d[l[1:].strip()].append((t, l[0]))
        elif l[0] == "b" and k[1] in d: d[k[1]].append((t, k[0][1:]))
    return top, {n: (r, w, d[i]) for i, v in ids.items() for n, r, w in v}, t

def cari(sig, syarat, mulai=0):
    """waktu pertama saat semua sinyal bernilai seperti syarat"""
    ts = sorted({t for n in syarat for t, _ in sig[n][2] if True})
    def nilai(n, t):
        v = [x for tt, x in sig[n][2] if tt <= t]
        return None if not v or set(v[-1]) & set("xz") else int(v[-1], 2)
    for t in ts:
        if t >= mulai and all(nilai(n, t) == v for n, v in syarat.items()): return t
    raise SystemExit(f"tidak ditemukan {syarat}")

# nama: (vcd, sinyal, awal, lama, penanda)
A = {
 "00_and": ("CH00-AND", "a b y", 0, 5, None),
 "01_logic": ("RTL01-001", "a_i b_i and_o or_o xor_o not_a_o nand_o nor_o xnor_o", 0, 5, None),
 "01_mask": ("RTL01-002", "op_i a_i b_i result_o harap", dict(a_i=0xAAAAAAAA, b_i=0x55555555), 8, None),
 "02_lib": ("LIB02", "en idx hot sel d0 d1 y eq lt gt", 4, 13, None),
 "02_decoder": ("RTL02-002", "enable_i index_i onehot_o", dict(index_i=27), 10, None),
 "02_priority": ("RTL02-003", "request_i index_o valid_o", 0, 12, None),
 "02_router": ("MP02-ROUTER", "sel_i rs1_i rs2_i rd_i field_o onehot_o illegal_o", 0, 10, None),
 "03_gambar31": ("NP3-GAMBAR31", "clk_i d_i q_o", 0, 88, None),
 "03_reg": ("RTL3-002", "clk_i reset_i enable_i d q32", 18, 82, None),
 "03_counter": ("RTL3-003", "clk_i reset_i enable_i count4", dict(count4=13), 100, None),
 "03_updown": ("RTL3-004", "clk_i reset_i enable_i up_i count_o", 8, 104, None),
 "03_sync": ("RTL3-006", "clk_i async_i s1 sync_o", 0, 90, None),
 "03_seq": ("MP03-SEQUENCER", "clk_i reset_i start_i load_complete_i execute_complete_i state_o load_enable_o execute_enable_o done_o", 28, 110, None),
 "04_status": ("RTL4-005", "operation_i a_i b_i result_o zero_o negative_o carry_o overflow_o illegal_o", dict(operation_i=0, a_i=0x7FFFFFFF, b_i=0), 13, None),
 "04_ilegal": ("RTL4-005", "operation_i a_i b_i result_o zero_o illegal_o", dict(operation_i=10), 12, None),
 "05_tabrakan": ("RTL5-004", "clk_i we_i waddr_i wdata_i raddr1_i rdata1_o raddr2_i rdata2_o", None, 60, None),
 "05_x0": ("RTL5-004", "clk_i we_i waddr_i wdata_i raddr1_i rdata1_o raddr2_i rdata2_o", None, 60, None),
 "05_slice": ("RTL5-005", "clk_i rs1_addr_i rs2_addr_i operation_i rs1_data_o rs2_data_o result_o", 78, 110, None),
 "06_field": ("RTL6-001", "instruction_i opcode_o rd_o funct3_o rs1_o rs2_o funct7_o", 0, 10, None),
 "06_imm": ("RTL6-002", "imm_kind_i instruction_i imm_o h", 872, 15, None),
 "06_slice": ("RTL6-005", "clk_i instruction_i rd_o rs1_o rs2_o rs1_data_o rs2_data_o alu_operation_o rtype_valid_o result_o", 338, 104, None),
 "07_reset": ("RTL7-001", "clk_i rst_ni next_pc_i pc_o", 0, 70, None),
 "07_pc": ("RTL7-005", "clk_i pc_o instruction_i branch_taken_o redirect_o next_pc_o link_o pc_commit_o", dict(pc_o=4, rst_ni=1, rf_we_i=0), 76, None),
 "08_datapath": ("RTL8-004", "clk_i rs1_data_o rs2_data_o alu_a_sel_i alu_a_o alu_b_sel_i alu_b_o alu_result_o wb_sel_i wb_data_o rf_we_i", dict(alu_a_o=7, alu_b_o=11, rf_we_i=1), 76, None),
 "09_program": ("MP09-PROGRAM", "clk_i pc_o instruction_i is_branch_o is_jal_o branch_taken_o rf_we_o wb_data_o next_pc_o deferred_o commit_o", dict(pc_o=0x18), 76, None),
 "09_deferred": ("MP09-PROGRAM", "clk_i pc_o instruction_i supported_o deferred_o rf_we_o next_pc_o commit_o", dict(pc_o=0x54), 46, None),
 "10_program": ("MP10-PROGRAM", "clk_i pc_o instruction_i alu_result_o mem_addr_o mem_read_o mem_write_o mem_wdata_o mem_wstrb_o mem_rdata_i load_data_o wb_data_o commit_o", dict(mem_write_o=1, mem_wstrb_o=2), 76, None),
 "10_misaligned": ("MP10-PROGRAM", "clk_i pc_o instruction_i alu_result_o mem_read_o access_misaligned_o rf_we_o commit_o", dict(pc_o=0x58), 46, None),
 "11_program": ("RTL11-004", "clk_i rst_ni imem_addr_o imem_rdata_i commit_rd_we_o commit_rd_addr_o commit_rd_data_o commit_valid_o", 0, 76, None),
 "11_berhenti": ("RTL11-005", "clk_i imem_addr_o imem_rdata_i supported_o deferred_o commit_rd_we_o mem_write_o commit_valid_o", dict(deferred_o=1, rst_ni=1), 56, 0),
 "13_fase": ("RTL13-005", "clk_i state_o imem_addr_o commit_valid_o commit_rd_we_o commit_rd_addr_o commit_rd_data_o", dict(rst_ni=1), 92, None),
 "13_store": ("RTL13-005", "clk_i state_o imem_addr_o mem_addr_o mem_write_o mem_wdata_o mem_wstrb_o commit_valid_o", "store", 62, None),
 "14_golden": ("HDS14-001", "clk_i occupancy_o imem_addr_o retire_o commit_pc_o commit_rd_we_o commit_rd_addr_o commit_rd_data_o", dict(imem_addr_o=0x1000, rst_ni=1), 84, None),
 "14_store": ("SYS12-001", "clk_i occupancy_o retire_o commit_pc_o commit_rd_we_o commit_rd_addr_o mem_write_o mem_addr_o mem_wdata_o", dict(rst_ni=1), 84, None),
}
import glob, gzip
def siapkan(i):
    """VCD Hari 3 diambil dari evidence, tidak disimulasikan ulang."""
    p = f"{K}/{i}.vcd"; os.makedirs(K, exist_ok=True)
    if not os.path.exists(p):
        s = (glob.glob(f"{E}/chapter*/{i}_benar.vcd*") + glob.glob(f"{E}/chapter*/{i}.vcd"))[0]
        open(p, "wb").write((gzip.open if s.endswith(".gz") else open)(s, "rb").read())
    return p
LEBAR, LAYAR = 920, 560

def rekam(nama, slot):
    vcd, sin, awal, lama, tanda = A[nama]
    p = siapkan(vcd); top, sig, akhir = baca(p)
    if nama.startswith("05_") and awal is None:
        cocok = None
        for l in open(f"{E}/chapter05/RTL5-004_vektor.txt"): pass
        # tabrakan: tulis x5 sambil membaca x5; x0: tulis bukan nol ke x0 sambil membaca x0
        w = sig["waddr_i"][2]; r = 0 if nama == "05_x0" else None
        for t in sorted({t for n in ("we_i", "waddr_i", "raddr1_i", "wdata_i") for t, _ in sig[n][2] if t > 660}):
            v = {n: next((x for tt, x in reversed(sig[n][2]) if tt <= t), "0") for n in ("we_i", "waddr_i", "raddr1_i", "wdata_i")}
            if v["we_i"] == "1" and v["waddr_i"] == v["raddr1_i"] and int(v["wdata_i"], 2) and (int(v["waddr_i"], 2) == 0) == (r == 0): cocok = t; break
        awal = max(0, cocok - 12); tanda = cocok
    if awal == "store": awal = next(t for t, v in sig["mem_write_o"][2] if v == "1" and t > 100) - 40
    if isinstance(awal, dict):
        t = cari(sig, awal); awal = max(0, t - 1); tanda = t if tanda == 0 else tanda
    lama = min(lama, max(akhir - awal, 4))
    s = sin.split(); lw = max(len(n + sig[n][0]) for n in s) * 8 + 78 + (70 if tanda is not None else 0)
    z = math.log2((LEBAR - lw - 60) / lama / 207)
    g = [f'[dumpfile] "{p}"', f"[timestart] {awal}", f"[size] {LEBAR} {LAYAR}", "[pos] 0 0", f"*{z:.6f} {-1 if tanda is None else tanda}" + " -1" * 26, "[sst_expanded] 0", f"[signals_width] {lw}"]
    for n in s:
        r, w, _ = sig[n]
        g += ["@28" if w <= 4 and n not in ("operation_i", "alu_operation_o", "count4", "count_o", "state_o", "sel_i", "index_o", "imm_kind_i", "idx", "mem_wstrb_o", "alu_a_sel_i", "wb_sel_i") else "@24" if n in ("count4", "count_o", "state_o", "index_i", "index_o", "sel_i", "idx", "rd_o", "rs1_o", "rs2_o", "waddr_i", "raddr1_i", "raddr2_i", "rs1_addr_i", "rs2_addr_i", "rs1_i", "rs2_i", "rd_i", "commit_rd_addr_o", "field_o", "imm_kind_i", "alu_a_sel_i", "wb_sel_i") else "@22", f"{top}.{n}{r}"]
        if n == "state_o" and nama[:2] == "13": g[-2:] = ["@2022", f"^1 {K}/fase.txt", f"{top}.{n}{r}"]
        if n == "occupancy_o": g[-2] = "@28"
    sv = f"{K}/{nama}.gtkw"; open(sv, "w").write("\n".join(g) + "\n")
    L = f":{80 + slot}"; env = dict(os.environ, DISPLAY=L)
    h = subprocess.Popen(["gtkwave", p, sv], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        lama_im = None
        for _ in range(14):
            time.sleep(0.6); im = ImageGrab.grab(xdisplay=L).convert("RGB")
            hijau = sum(n for n, x in (im.getcolors(1 << 20) or []) if x[1] > 120 and x[0] < 90 and x[2] < 90)
            if hijau > 120 and lama_im is not None and im.tobytes() == lama_im: break
            lama_im = im.tobytes()
        else: return f"{nama} TIDAK STABIL {hijau}"
    finally:
        h.kill(); h.wait()
    im = im.crop((0, 0, LEBAR, 92 + 21 * len(s))); im.resize((im.width * 2, im.height * 2), 0).save(f"{OUT}/{nama}.png")
    return f"{nama} t={awal}..{awal + lama}"

if __name__ == "__main__":
    os.makedirs(K, exist_ok=True); open(f"{K}/fase.txt", "w").write("0 FETCH\n1 DECODE\n2 EXECUTE\n3 MEMORY\n4 COMMIT\n")
    pilih = sys.argv[1:] or list(A); N = 3
    X = [subprocess.Popen(["Xvfb", f":{80 + i}", "-screen", "0", f"{LEBAR}x{LAYAR}x24"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for i in range(N)]
    time.sleep(1.5)
    def jalur(i):
        for n in pilih[i::N]:
            try: print(rekam(n, i), flush=True)
            except BaseException as e: print(n, "GALAT", repr(e)[:150], flush=True)
    with cf.ThreadPoolExecutor(N) as ex: list(ex.map(jalur, range(N)))
    for x in X: x.kill()
