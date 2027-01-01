E14, J = "evidence/chapter14", "python3 CH14/model/jadwal_pl.py"
PKG, PR, FR, BK, GT, CORE = (f"edurv32_{n}.sv" for n in ("pipe_pkg", "pipe_reg", "pl_front", "pl_back", "pl_commit_gate", "pipeline_core"))
DEKODE = [*[f"CH06/rtl/edurv32_{n}.sv" for n in ("instruction_fields", "imm_gen", "alu_decode")], "CH09/rtl/edurv32_control_unit.sv", "CH10/rtl/edurv32_mem_decode.sv"]
MEMORI = [*[f"CH10/rtl/edurv32_{n}.sv" for n in ("load_unit", "store_unit", "mem_path")], "CH11/rtl/edurv32_status_compose.sv"]
LAIN = ["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", *[f"CH07/rtl/edurv32_{n}.sv" for n in ("branch_compare", "control_flow", "pc")], *[f"CH08/rtl/edurv32_{n}.sv" for n in ("alu_a_select", "alu_b_select", "wb_select", "datapath_select")]]
MODEL = ["CH11/tb/edurv32_imem_model.sv", "CH11/tb/edurv32_dmem_model.sv"]


def m(i, nama, file, dari, jadi, harap):
    return dict(id=f"M{i}", nama=nama, file=file, dari=dari, jadi=jadi, harap=harap)


def inti(id, judul, mode, mt, gm, n="", args="", **k):
    p = f"build/{id}.txt"
    return dict(id=id, judul=judul, top=CORE[:-3], rtl=[PKG] + LAIN + DEKODE + MEMORI + [PR, FR, BK, GT, CORE], tb="tb_pipeline_core.sv", tb_tambahan=MODEL, gen=f"{J} program {mode} {p} {n}".strip(), args=f"+id={id} +prog={p} {args}".strip(), mutan=mt,
                gelombang=dict(sinyal=["clk_i", "imem_addr_o", "imem_rdata_i", "occupancy_o", "id_ex_rd", "ex_mem_result", "mem_wb_rd", "mem_wb_data", "retire_o", "commit_rd_addr_o", "commit_rd_data_o", "commit_rd_we_o", "mem_write_o"], lebar=60, mutan=gm), **k)


WBV = "(.clk_i, .rst_ni(rst_ni), .en_i, .valid_i(ex_mem_valid_o), .payload_i(mem_wb_d), .valid_o(mem_wb_valid_o), .payload_o(mem_wb_o));"
RDW = "mem_wb_d.rd          = ex_mem_o.rd;"
KAMPANYE = [
    m(1, "valid IF/ID tidak ikut direset", FR, "u_if_id (.clk_i, .rst_ni(rst_ni)", "u_if_id (.clk_i, .rst_ni(1'b1)", "RESET DALAM program=lima-alu .*occupancy=01000|TOKEN BASI"),
    m(2, "rd di ID/EX tertahan dari token sebelumnya", FR, "id_ex_d.rd            = rd;", "id_ex_d.rd            = id_ex_o.rd;", "program=golden-addi baris=0 .*field=(rd|rd_we) "),
    m(3, "kendali EX/MEM dilewati: niat tulis dari token yang lebih muda", BK, "mem_wb_d.rf_we       = ex_mem_o.rf_we;", "mem_wb_d.rf_we       = ex_mem_i.rf_we;", "field=rd_we"),
    m(4, "valid MEM/WB terlambat satu siklus", BK, "edurv32_pipe_reg #(.W($bits(mem_wb_t))) u_mem_wb " + WBV, "logic telat_q;\n  always_ff @(posedge clk_i) telat_q <= ex_mem_valid_o;\n  edurv32_pipe_reg #(.W($bits(mem_wb_t))) u_mem_wb (.clk_i, .rst_ni(rst_ni), .en_i, .valid_i(telat_q), .payload_i(mem_wb_d), .valid_o(mem_wb_valid_o), .payload_o(mem_wb_o));", "JADWAL program=golden-addi siklus=5 .*expected=00111 actual=00110"),
    m(5, "slot WB kosong tetap menulis register", GT, "rf_we_o  = accept_o && rf_we_i", "rf_we_o  = (status_i == 5'b10000) && !berhenti_i && rf_we_i", "EFEK TANPA COMMIT"),
    m(6, "strobe store memakai ukuran token lain", BK, ".size_i(ex_mem_o.mem_size), .mem_wdata_o(wdata)", ".size_i(ex_mem_i.mem_size), .mem_wdata_o(wdata)", "program=store-bebas .*field=mem_wstrb"),
    m(7, "identitas commit tertukar dengan token di MEM", CORE, "commit_pc_o       = mem_wb.pc;", "commit_pc_o       = ex_mem.pc;", "program=golden-addi baris=0 .*field=pc expected=00001000 actual=00001004"),
    m(8, "status misaligned hilang di EX/MEM", CORE, "ex_mem_d.target_mis    = cf_mis;", "ex_mem_d.target_mis    = 1'b0;", "program=ditolak-jal-misaligned .*field=status expected=00000001 actual=00000010"),
    m(9, "rd MEM/WB diambil dari token di EX", BK, RDW, "mem_wb_d.rd          = ex_mem_i.rd;", "program=golden-addi baris=0 .*field=rd expected=00000005 actual=00000009"),
    m(10, "rd MEM/WB diambil dari token di ID", BK, RDW, "mem_wb_d.rd          = edurv32_pipeline_core.if_id.insn[11:7];", "program=golden-addi baris=0 .*field=rd expected=00000005 actual=0000000c"),
    m(11, "instruksi muda tetap commit sesudah ada yang ditolak", CORE, ".berhenti_i(berhenti_q)", ".berhenti_i(1'b0)", "WAKTU COMMIT program=ditolak-fence"),
    m(12, "store dilepas di MEM, satu siklus terlalu cepat", CORE, ".store_i(mem_wb.store)", ".store_i(ex_mem_valid && ex_mem.is_store)", "program=(store-bebas|campur) "),
]
TESTS = [
    dict(id="RTL14-001", judul="Register tahap: valid dan payload", top=PR[:-3], rtl=[PR], tb="tb_pipe_reg.sv", gen=f"{J} pipa build/CH14_pipa.txt", args="+vec=build/CH14_pipa.txt",
         gelombang=dict(sinyal=["clk_i", "rst_ni", "en_i", "valid_i", "payload_i", "valid_o", "payload_o", "h_valid", "h_payload"], lebar=60, mutan="M1"),
         mutan=[m(1, "valid berubah walau enable mati", PR, "end else if (en_i) begin", "end else if (!en_i) valid_o <= valid_i;\n    else begin", "tahan: "), m(2, "reset tidak mencabut valid", PR, "valid_o   <= 1'b0;", "", "reset: valid"), m(3, "payload tidak ikut ditahan", PR, "      payload_o <= payload_i;\n    end", "    end\n    if (rst_ni) payload_o <= payload_i;", "tahan: ")]),
    dict(id="RTL14-002", judul="Batas IF/ID dan ID/EX", top=FR[:-3], rtl=[PKG] + DEKODE + [PR, FR], tb="tb_pl_front.sv", gen=f"{J} depan build/CH14_depan.txt", args="+vec=build/CH14_depan.txt",
         gelombang=dict(sinyal=["clk_i", "en_i", "if_valid_i", "if_pc_i", "if_insn_i", "if_id_valid_o", "id_ex_valid_o", "d_pc", "d_insn", "d_rd", "h_rd", "d_r1", "d_imm"], lebar=50, mutan="M1"),
         mutan=[m(1, "rd di ID/EX dari token sebelumnya", FR, "id_ex_d.rd            = rd;", "id_ex_d.rd            = id_ex_o.rd;", "ID/EX rd"), m(2, "PC di ID/EX diambil dari tahap IF", FR, "id_ex_d.pc            = if_id_o.pc;", "id_ex_d.pc            = if_pc_i;", "ID/EX pc"),
                m(3, "immediate dari instruksi yang baru di-fetch", FR, "u_imm        (.instruction_i(if_id_o.insn)", "u_imm        (.instruction_i(if_insn_i)", "ID/EX imm"), m(4, "load kehilangan niat tulis rd", FR, "rf_we || (is_load && mem_supported)", "rf_we", "ID/EX niat rf_we")]),
    dict(id="RTL14-003", judul="Batas EX/MEM dan MEM/WB", top=BK[:-3], rtl=[PKG] + MEMORI + [PR, BK], tb="tb_pl_back.sv", gen=f"{J} belakang build/CH14_belakang.txt", args="+vec=build/CH14_belakang.txt",
         gelombang=dict(sinyal=["clk_i", "en_i", "ex_valid_i", "v_pc", "v_rd", "v_res", "ex_mem_valid_o", "mem_rdata_i", "mem_wb_valid_o", "d_rd", "h_rd", "d_data", "h_data"], lebar=50, mutan="M1"),
         mutan=[m(1, "rd tertukar dengan token berikutnya", BK, RDW, "mem_wb_d.rd          = ex_mem_i.rd;", "MEM/WB rd"), m(2, "strobe store memakai ukuran token lain", BK, ".size_i(ex_mem_o.mem_size), .mem_wdata_o(wdata)", ".size_i(ex_mem_i.mem_size), .mem_wdata_o(wdata)", "MEM/WB store_w(data|strb)"),
                m(3, "status target misaligned hilang", BK, ".target_misaligned_i(ex_mem_o.target_mis)", ".target_misaligned_i(1'b0)", "MEM/WB status"), m(4, "load meminta memori walau slot kosong", BK, "ex_mem_valid_o && read_raw", "read_raw", "permintaan load harap=0")]),
    dict(id="RTL14-004", judul="Gerbang WB/COMMIT", top=GT[:-3], rtl=[GT], tb="tb_pl_commit_gate.sv", gen=f"{J} gerbang build/CH14_gerbang.txt", args="+vec=build/CH14_gerbang.txt",
         gelombang=dict(sinyal=["valid_i", "berhenti_i", "status_i", "rf_we_i", "rd_i", "store_i", "retire_o", "accept_o", "rf_we_o", "mem_we_o"], lebar=70, mutan="M1"),
         mutan=[m(1, "token tidak valid tidak ditahan", GT, "valid_i && !berhenti_i", "!berhenti_i", "valid=0 berhenti=0 .*harap=0000 dapat=1000"), m(2, "status diabaikan", GT, "retire_o && (status_i == 5'b10000)", "retire_o", "valid=1 berhenti=0 status=00000 .*harap=1000 dapat=1100"), m(3, "aturan berhenti diabaikan", GT, "valid_i && !berhenti_i", "valid_i", "valid=1 berhenti=1 .*harap=0000 dapat=1000"), m(4, "rd x0 tetap meminta tulis", GT, " && (rd_i != 5'd0)", "", "a_x0")]),
    inti("HDS14-001", "Golden trace ADDI x5,x2,7 untuk HDS-PL-026", "emas", [{**KAMPANYE[8], "id": "M1"}, {**KAMPANYE[9], "id": "M2"}], "M2", args=f"+pipa={E14}/HDS14-001_pipa.csv +jejak={E14}/HDS14-001_commit.csv"),
    inti("RTL14-005", "Pipeline terintegrasi, mutan Tabel 14.23", "kampanye", KAMPANYE, "M9", args=f"+reset_dalam +pipa={E14}/RTL14-005_pipa.csv +jejak={E14}/RTL14-005_commit.csv", sva=["sva_pl.sv"], sva_mutan="M5"),
    inti("RTL14-RILIS", "Regresi acak bebas hazard", "rilis", [{**KAMPANYE[2], "id": "M1"}, {**KAMPANYE[5], "id": "M2", "harap": "mem_w(strb|data)"}], "M1", n=f"300 {E14}/RTL14-RILIS_coverage.csv"),
]
