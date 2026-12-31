E8 = "evidence/chapter08"
A, B, W, S, D = [f"edurv32_{n}.sv" for n in ("alu_a_select", "alu_b_select", "wb_select", "datapath_select", "single_cycle_datapath")]
M = "python3 CH08/model/datapath_model.py"
DP = ["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", A, B, W, S, D]
RF1 = ".raddr1_i(rs1_addr_i), .rdata1_o(rs1_data_o),"


def pilih(id, judul, mode, f, n, seed, sinyal, mutan, **k):
    t = f[:-3].replace("edurv32_", "tb_")
    return dict(id=id, judul=judul, top=f[:-3], seed=seed, rtl=[f], tb=t + ".sv", gen=f"{M} {mode} {E8}/{id}_vektor.txt {seed} {n}", args=f"+vec={E8}/{id}_vektor.txt",
                gelombang=dict(sinyal=sinyal, lebar=8), mutan=mutan, **k)


def jalur(id, judul, mode, seed, n, mutan, gm, **k):
    return dict(id=id, judul=judul, top=D[:-3], seed=seed, rtl=DP, tb="tb_single_cycle_datapath.sv", gen=f"{M} {mode} {E8}/{id}_vektor.txt {seed} {n} {E8}/{id}_coverage.csv",
                args=f"+vec={E8}/{id}_vektor.txt +id={id}", mutan=mutan,
                gelombang=dict(sinyal=["clk_i", "rs1_addr_i", "rd_addr_i", "rs1_data_o", "alu_a_o", "alu_b_o", "alu_result_o", "wb_sel_i", "wb_data_o", "hw", "illegal_o"], lebar=30, mutan=gm), **k)


TESTS = [
    pilih("RTL8-001", "Selector operand A: rs1 atau PC", "a", A, 300, 8001, ["alu_a_sel_i", "rs1_data_i", "pc_i", "alu_a_o", "h", "illegal_o"],
          [dict(id="M1", nama="arti rs1 dan PC tertukar", file=A, dari="ASEL_RS1 = 2'd0, ASEL_PC = 2'd1", jadi="ASEL_RS1 = 2'd1, ASEL_PC = 2'd0", harap="sel=00"),
           dict(id="M2", nama="kode ilegal diteruskan sebagai PC", file=A, dari="default:  illegal_o = 1'b1;", jadi="default:  alu_a_o = pc_i;", harap="sel=10")]),
    pilih("RTL8-002", "Selector operand B: rs2 atau immediate", "b", B, 1200, 8002, ["alu_b_sel_i", "rs2_data_i", "imm_i", "alu_b_o", "h"],
          [dict(id="M1", nama="selector diabaikan, selalu rs2", file=B, dari="alu_b_sel_i ? imm_i : rs2_data_i", jadi="rs2_data_i", harap="sel=1"),
           dict(id="M2", nama="selector diabaikan, selalu immediate", file=B, dari="alu_b_sel_i ? imm_i : rs2_data_i", jadi="imm_i", harap="sel=0")],
          lint=True, injeksi=[dict(nama="selector bernilai x", args="+injeksi_x", harap="alu_b_sel tidak dikenal")]),
    pilih("RTL8-003", "Selector writeback: ALU, PC+4, immediate", "wb", W, 300, 8003, ["wb_sel_i", "alu_result_i", "pc_i", "imm_i", "wb_data_o", "h", "illegal_o"],
          [dict(id="M1", nama="link memakai hasil ALU", file=W, dari="wb_data_o = pc_i + 32'd4;", jadi="wb_data_o = alu_result_i;", harap="sel=01"),
           dict(id="M2", nama="link berisi PC, bukan PC+4", file=W, dari="wb_data_o = pc_i + 32'd4;", jadi="wb_data_o = pc_i;", harap="sel=01"),
           dict(id="M3", nama="kode 3 diterima diam-diam", file=W, dari="default: illegal_o = 1'b1;", jadi="default: illegal_o = 1'b0;", harap="sel=11")]),
    jalur("RTL8-004", "Register file, selector, dan ALU: rute wajib dan alias", "rute", 8004, 0,
          [dict(id="M1", nama="kabel silang: ALU-B menerima rs2 walau immediate dipilih", file=D, dari=".rs2_data_i(rs2_data_o), .pc_i, .imm_i,", jadi=".rs2_data_i(rs2_data_o), .pc_i, .imm_i(rs2_data_o),", harap="ALU-B|ALU-A|writeback"),
           dict(id="M2", nama="port baca 1 dan 2 tertukar", file=D, dari=".rs1_data_i(rs1_data_o), .rs2_data_i(rs2_data_o)", jadi=".rs1_data_i(rs2_data_o), .rs2_data_i(rs1_data_o)", harap="1-add rute ALU-A"),
           dict(id="M3", nama="hasil ALU tidak sampai ke writeback", file=D, dari=".alu_result_i(alu_result_o)", jadi=".alu_result_i(rs1_data_o)", harap="1-add rute writeback")], "M2"),
    jalur("RTL8-005", "Slice satu siklus terkontrol (mini-project Bab 8)", "acak", 8005, 5000,
          [dict(id="M1", nama="rs1 dan PC tertukar di ALU-A", file=A, dari="ASEL_RS1 = 2'd0, ASEL_PC = 2'd1", jadi="ASEL_RS1 = 2'd1, ASEL_PC = 2'd0", harap="ALU-A"),
           dict(id="M2", nama="ALU-B selalu rs2", file=B, dari="alu_b_sel_i ? imm_i : rs2_data_i", jadi="rs2_data_i", harap="ALU-B"),
           dict(id="M3", nama="ALU-B selalu immediate", file=B, dari="alu_b_sel_i ? imm_i : rs2_data_i", jadi="imm_i", harap="rute-op rute ALU-B"),
           dict(id="M4", nama="LUI menulis hasil ALU", file=W, dari="WB_IMM:  wb_data_o = imm_i;", jadi="WB_IMM:  wb_data_o = alu_result_i;", harap="writeback"),
           dict(id="M5", nama="link berisi PC", file=W, dari="wb_data_o = pc_i + 32'd4;", jadi="wb_data_o = pc_i;", harap="rute-link rute writeback"),
           dict(id="M6", nama="rs2 dipakai sebagai writeback immediate", file=S, dari=".alu_result_i, .pc_i, .imm_i, .wb_sel_i", jadi=".alu_result_i, .pc_i, .imm_i(rs2_data_i), .wb_sel_i", harap="writeback"),
           dict(id="M7", nama="wb_sel 3 tidak dilaporkan", file=W, dari="default: illegal_o = 1'b1;", jadi="default: illegal_o = 1'b0;", harap="wb-ilegal status"),
           dict(id="M8", nama="selector ilegal tetap menulis register", file=D, dari="rf_we_i && !illegal_o", jadi="rf_we_i", harap="wb-ilegal state"),
           dict(id="M9", nama="rd=rs1 menulis terlalu dini (setengah siklus)", file="edurv32_regfile.sv", dari="always_ff @(posedge clk_i)", jadi="always_ff @(negedge clk_i)", harap="alias-rs1 operand|operand sebelum tepi"),
           dict(id="M10", nama="x0 bisa ditulis lewat jalan pintas integrasi", file=D, dari=RF1,
                jadi=".raddr1_i(rs1_addr_i), .rdata1_o(dari_rf),", harap="x0|HILANG")], "M9", sva=["sva_datapath.sv"], sva_mutan="M5"),
]
# M10: jalan pintas x0 ditambahkan di sekitar register file, bukan di dalam blok beku
TESTS[-1]["mutan"][-1].update(dari="  edurv32_regfile u_rf (\n    .clk_i,\n    " + RF1, jadi="""  logic [31:0] dari_rf, x0_salah = '0;
  always_ff @(posedge clk_i) if (tulis && rd_addr_i == 5'd0) x0_salah <= wb_data_o;
  assign rs1_data_o = (rs1_addr_i == 5'd0) ? x0_salah : dari_rf;
  edurv32_regfile u_rf (
    .clk_i,
    .raddr1_i(rs1_addr_i), .rdata1_o(dari_rf),""", harap="baca-x0 operand")
