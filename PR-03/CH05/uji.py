E5 = "evidence/chapter05"
F = "edurv32_regfile.sv"
P = ["rf_kendali_dikenal.sv", "rf_penguji.sv"]
SINYAL = ["clk_i", "we_i", "waddr_i", "wdata_i", "raddr1_i", "raddr2_i", "rdata1_o", "rdata2_o"]


def bank(id, judul, top, rtl, tb, mode, seed, mutan, **k):
    v = f"{E5}/{id}_vektor.txt"
    return dict(id=id, judul=judul, top=top, rtl=rtl, tb=tb, tb_tambahan=P, seed=seed, args=f"+vec={v}",
                gen=f"python3 CH05/model/regfile_model.py {mode} {v} {seed} 1000",
                gelombang=dict(sinyal=SINYAL, lebar=40), mutan=mutan, **k)


TESTS = [
    bank("RTL5-001", "Bank satu tulis satu baca", "edurv32_rf_1w1r", ["edurv32_rf_1w1r.sv"], "tb_rf_1w1r.sv", "satu", 501,
         [dict(id="M1", nama="we_i diabaikan", file="edurv32_rf_1w1r.sv", dari="if (we_i) regs_q", jadi="regs_q", harap="register belum ditulis|we=0"),
          dict(id="M2", nama="tulis pada tepi turun", file="edurv32_rf_1w1r.sv", dari="@(posedge clk_i)", jadi="@(negedge clk_i)", harap="belum ditulis|tepi")]),
    bank("RTL5-002", "Bank dengan dua port baca", "edurv32_rf_1w2r", ["edurv32_rf_1w2r.sv"], "tb_rf_1w2r.sv", "mentah", 502,
         [dict(id="M1", nama="port 2 memakai alamat port 1", file="edurv32_rf_1w2r.sv", dari="regs_q[raddr2_i]", jadi="regs_q[raddr1_i]", harap="baca-semua port2")]),
    bank("RTL5-003", "Perlindungan x0 di sekeliling bank mentah", "edurv32_rf_x0", ["edurv32_rf_1w2r.sv", "edurv32_rf_x0.sv"], "tb_rf_x0.sv", "x0", 503,
         [dict(id="M1", nama="x0 menjadi penyimpanan biasa (kedua lapis pelindung hilang)", file="edurv32_rf_x0.sv",
               dari="assign we_aman  = we_i && (waddr_i != 5'd0);\n  assign rdata1_o = (raddr1_i == 5'd0) ? 32'b0 : mentah1;\n  assign rdata2_o = (raddr2_i == 5'd0) ? 32'b0 : mentah2;",
               jadi="assign we_aman  = we_i;\n  assign rdata1_o = mentah1;\n  assign rdata2_o = mentah2;", harap="ra[12]=0")],
         sva=["sva_regfile.sv"], sva_mutan="M1"),
    bank("RTL5-004", "Register file EduRV-32 lengkap", "edurv32_regfile", [F], "tb_regfile.sv", "x0", 5504,
         [dict(id="M1", nama="x0 menjadi penyimpanan biasa", file=F,
               dari="""    if (we_i && (waddr_i != 5'd0))
      regs_q[waddr_i] <= wdata_i;
  end

  always_comb begin
    if (raddr1_i == 5'd0) rdata1_o = 32'b0;
    else                  rdata1_o = regs_q[raddr1_i];""",
               jadi="""    if (we_i)
      regs_q[waddr_i] <= wdata_i;
  end

  always_comb begin
    rdata1_o = regs_q[raddr1_i];""", harap="port1.*ra1=0"),
          dict(id="M2", nama="port 2 memakai raddr1_i", file=F, dari="regs_q[raddr2_i]", jadi="regs_q[raddr1_i]", harap="port2"),
          dict(id="M3", nama="we_i diabaikan", file=F, dari="if (we_i && (waddr_i != 5'd0))", jadi="if (waddr_i != 5'd0)", harap="we=0"),
          dict(id="M4", nama="indeks tulis bergeser satu", file=F, dari="regs_q[waddr_i] <=", jadi="regs_q[waddr_i + 5'd1] <="),
          dict(id="M5", nama="semantik tabrakan salah: write-through sebelum tepi", file=F,
               dari="rdata1_o = regs_q[raddr1_i];", jadi="rdata1_o = (we_i && waddr_i == raddr1_i) ? wdata_i : regs_q[raddr1_i];", harap="sebelum tepi"),
          dict(id="M6", nama="alamat tak dikenal disamarkan menjadi nol", file=F,
               dari="if (raddr1_i == 5'd0) rdata1_o", jadi="if (raddr1_i == 5'd0 || $isunknown(raddr1_i)) rdata1_o", harap="disamarkan"),
          dict(id="M7", nama="baca port 1 menjadi sinkron", file=F, dari="""  always_comb begin
    if (raddr1_i == 5'd0) rdata1_o = 32'b0;
    else                  rdata1_o = regs_q[raddr1_i];""", jadi="""  always_ff @(posedge clk_i) begin
    if (raddr1_i == 5'd0) rdata1_o <= 32'b0;
    else                  rdata1_o <= regs_q[raddr1_i];""", harap="port1")],
         sva=["sva_regfile.sv"], sva_mutan="M1",
         injeksi=[dict(nama="we_i = x pada tepi aktif", args="+injeksi_x", harap="kendali tidak dikenal: we=x")]),
    dict(id="RTL5-005", judul="Integrasi register file dan ALU (mini-project Bab 5)", top="edurv32_rf_alu_slice", seed=5505,
         rtl=["CH04/rtl/edurv32_alu.sv", F, "edurv32_rf_alu_slice.sv"], tb="tb_rf_alu_slice.sv",
         gen=f"python3 CH05/model/regfile_model.py slice {E5}/RTL5-005_vektor.txt 5505 1000", args=f"+vec={E5}/RTL5-005_vektor.txt",
         gelombang=dict(sinyal=["clk_i", "rs1_addr_i", "rs2_addr_i", "operation_i", "rs1_data_o", "rs2_data_o", "result_o", "hr"], lebar=40),
         mutan=[dict(id="M1", nama="defect register file: port 2 memakai raddr1_i", file=F, dari="regs_q[raddr2_i]", jadi="regs_q[raddr1_i]", harap="aritmetika operand"),
                dict(id="M2", nama="operand ALU tertukar", file="edurv32_rf_alu_slice.sv",
                     dari=".a_i (rs1_data_o),\n    .b_i (rs2_data_o)", jadi=".a_i (rs2_data_o),\n    .b_i (rs1_data_o)", harap="hasil: op=1"),
                dict(id="M3", nama="defect ALU: SLT unsigned, terlihat lewat integrasi", file="edurv32_alu.sv",
                     dari="($signed(a_i) < $signed(b_i))", jadi="(a_i < b_i)", harap="banding hasil: op=8")]),
]
