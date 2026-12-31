E10 = "evidence/chapter10"
M = "python3 CH10/model/memori_model.py"
DEC, LU, SU, MPA, CMP, SL = (f"edurv32_{n}.sv" for n in ("mem_decode", "load_unit", "store_unit", "mem_path", "mem_compose", "mem_slice"))
FULL = ["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", *[f"CH06/rtl/edurv32_{n}.sv" for n in ("instruction_fields", "imm_gen", "alu_decode")],
        *[f"CH08/rtl/edurv32_{n}.sv" for n in ("alu_a_select", "alu_b_select", "wb_select", "datapath_select")], "CH09/rtl/edurv32_control_unit.sv",
        *[f"CH07/rtl/edurv32_{n}.sv" for n in ("branch_compare", "control_flow", "pc")], DEC, LU, SU, MPA, CMP, SL]


def m(i, nama, file, dari, jadi, harap):
    return dict(id=f"M{i}", nama=nama, file=file, dari=dari, jadi=jadi, harap=harap)


NOL_EXT = (".pc_i(pc_o), .imm_i(imm_o), .alu_result_i", ".pc_i(pc_o), .imm_i(is_load_o || is_store_o ? {20'd0, imm_o[11:0]} : imm_o), .alu_result_i")
TB, TBU = "tanda_b = geser[7]  && !unsigned_i", "tanda_h = geser[15] && !unsigned_i"
STRB = "mem_wstrb_o = (size_i == 2'd2) ? jalur : jalur << byte_offset_i;"
RATA = "2'd2:    rata = (effective_addr_i[1:0] == 2'b00);"


def slice_(id, judul, mode, seed, n, mt, gm, args="", **k):
    d = f"{E10}/{id}"
    return dict(id=id, judul=judul, top=SL[:-3], seed=seed, rtl=FULL, tb="tb_mem_slice.sv", gen=f"{M} {mode} {d}_vektor.txt {seed} {n} {d}", args=f"+vec={d}_vektor.txt +id={id} +data={d} {args}".strip(), mutan=mt,
                gelombang=dict(sinyal=["clk_i", "instruction_i", "pc_o", "alu_result_o", "mem_addr_o", "mem_read_o", "mem_write_o", "mem_wdata_o", "mem_wstrb_o", "mem_rdata_i", "wb_data_o", "rf_we_o", "commit_o"], lebar=30, mutan=gm), **k)


TESTS = [
    dict(id="RTL10-001", judul="Decode instruksi memori", top=DEC[:-3], rtl=[DEC], tb="tb_mem_decode.sv", gen=f"{M} decode build/CH10_decode.txt 0 0", args="+vec=build/CH10_decode.txt",
         gelombang=dict(sinyal=["opcode_i", "funct3_i", "is_load_o", "is_store_o", "size_o", "load_unsigned_o", "supported_o", "illegal_o"], lebar=8, mutan="M1"),
         mutan=[m(1, "funct3 110 (LWU) diterima", DEC, "lebar_sah && (funct3_i != 3'b110)", "lebar_sah", "LOAD. .*f3=110"), m(2, "store menerima funct3 bertanda unsigned", DEC, "lebar_sah && !funct3_i[2]", "lebar_sah", "STORE. .*f3=100"),
                m(3, "LBU/LHU dianggap bertanda", DEC, "supported_o && is_load_o && funct3_i[2]", "1'b0", "LBU")]),
    dict(id="RTL10-002", judul="Unit load: ambil dan perluas", top=LU[:-3], rtl=[LU], tb="tb_load_unit.sv", gen=f"{M} muat build/CH10_muat.txt 10002 120", args=f"+vec=build/CH10_muat.txt +csv={E10}/RTL10-002_tabel.csv",
         gelombang=dict(sinyal=["mem_rdata_i", "byte_offset_i", "size_i", "unsigned_i", "load_data_o", "h"], lebar=8, mutan="M1"),
         mutan=[m(1, "LB mengisi nol", LU, TB, "tanda_b = 1'b0", "LB "), m(2, "LBU menyalin tanda", LU, TB, "tanda_b = geser[7]", "LBU"), m(3, "LH/LHU memakai bit offset yang salah", LU, "{byte_offset_i, 3'b000}", "{size_i == 2'd1 ? {1'b0, byte_offset_i[0]} : byte_offset_i, 3'b000}", "LHU? .*offset=2"),
                m(4, "urutan byte big-endian", LU, "{byte_offset_i, 3'b000}", "{~byte_offset_i, 3'b000}", "LB .*offset=0"), m(5, "LHU menyalin tanda", LU, TBU, "tanda_h = geser[15]", "LHU")]),
    dict(id="RTL10-003", judul="Unit store: jalur byte dan strobe", top=SU[:-3], rtl=[SU], tb="tb_store_unit.sv", gen=f"{M} simpan build/CH10_simpan.txt 10003 120", args=f"+vec=build/CH10_simpan.txt +csv={E10}/RTL10-003_jalur.csv",
         gelombang=dict(sinyal=["rs2_data_i", "byte_offset_i", "size_i", "mem_wdata_o", "mem_wstrb_o", "h_data", "h_strb"], lebar=8, mutan="M1"),
         mutan=[m(1, "strobe SB tidak bergeser", SU, STRB, "mem_wstrb_o = jalur;", "SB wstrb: .*offset=1"), m(2, "SH hanya menulis jalur rendah", SU, "2'd1: begin isi = {16'd0, rs2_data_i[15:0]}; jalur = 4'b0011;", "2'd1: begin isi = {16'd0, rs2_data_i[15:0]}; jalur = byte_offset_i[1] ? 4'b0000 : 4'b0011;", "SH wstrb: .*offset=2"),
                m(3, "strobe SW 0011", SU, "jalur = 4'b1111", "jalur = 4'b0011", "SW wstrb"), m(4, "data tidak bergeser, strobe benar", SU, "isi << {byte_offset_i, 3'b000}", "isi", "SB wdata: .*offset=1")]),
    dict(id="RTL10-004", judul="Alignment dan komposer port memori", top=MPA[:-3], rtl=[MPA], tb="tb_mem_path.sv", tb_tambahan=["mem_path_invariants.sv"], gen=f"{M} port build/CH10_port.txt 10004 40", args=f"+vec=build/CH10_port.txt +csv={E10}/RTL10-004_matriks.csv",
         gelombang=dict(sinyal=["effective_addr_i", "is_load_i", "is_store_i", "supported_i", "size_i", "mem_addr_o", "mem_read_o", "mem_write_o", "access_misaligned_o"], lebar=8, mutan="M1"),
         mutan=[m(1, "word boleh di offset 2", MPA, RATA, "2'd2:    rata = !effective_addr_i[0];", "p_word"), m(2, "permintaan tidak ditahan saat misaligned", MPA, "is_load_i  && rata", "is_load_i", "p_tahan"), m(3, "alamat port tidak diratakan", MPA, "{effective_addr_i[31:2], 2'b00}", "effective_addr_i", "p_alamat"),
                m(4, "byte ikut ditolak di alamat ganjil", MPA, "2'd0:    rata = 1'b1;", "2'd0:    rata = !effective_addr_i[0];", "p_byte")]),
    slice_("RTL10-005", "Slice memori terintegrasi, aliran acak", "acak", 10005, 6000,
           [m(1, "alamat memakai offset tanpa tanda", SL, *NOL_EXT, "offset-negatif-lw alamat"), m(2, "LB mengisi nol", LU, TB, "tanda_b = 1'b0", "lb-lane3 writeback"), m(3, "LBU menyalin tanda", LU, TB, "tanda_b = geser[7]", "lbu-lane3 writeback"),
            m(4, "LH memakai bit offset yang salah", LU, "{byte_offset_i, 3'b000}", "{size_i == 2'd1 ? {1'b0, byte_offset_i[0]} : byte_offset_i, 3'b000}", "lh-tinggi writeback"), m(5, "strobe SB tidak bergeser", SU, STRB, "mem_wstrb_o = jalur;", "sb-lane1 store"),
            m(6, "SH hanya menulis jalur rendah", SU, "2'd1: begin isi = {16'd0, rs2_data_i[15:0]}; jalur = 4'b0011;", "2'd1: begin isi = {16'd0, rs2_data_i[15:0]}; jalur = byte_offset_i[1] ? 4'b0000 : 4'b0011;", "sh-tinggi store"), m(7, "strobe SW 0011", SU, "jalur = 4'b1111", "jalur = 4'b0011", "sw store"),
            m(8, "LW misaligned tetap membaca", MPA, "is_load_i  && rata", "is_load_i", "lw-misaligned-1 permintaan"), m(9, "load ke x0 membatalkan permintaan baca", SL, ".supported_i(mem_sah), .size_i(size_o)", ".supported_i(mem_sah && !(is_load_o && rd == 5'd0)), .size_i(size_o)", "lw-ke-x0 permintaan"),
            m(10, "memori memakai kode writeback 3", SL, "wb_sel_o    = wb_sel;", "wb_sel_o    = is_load_o ? 2'd3 : wb_sel;", "kode writeback 3"), m(11, "store ikut menulis register", CMP, "(ch9_rf_we_i || load_commit_o)", "(ch9_rf_we_i || mem_diterima)", "sb-lane1 state|sb-lane2 state|store|state")],
           "M9", args="+hanya_state", sva=["sva_mem.sv"], sva_mutan="M9"),
    slice_("MP10-PROGRAM", "Mini-project Bab 10: program load/store", "program", 10100, 0,
           [m(1, "LBU menyalin tanda", LU, TB, "tanda_b = geser[7]", "lbu_x7"), m(2, "strobe SB tidak bergeser", SU, STRB, "mem_wstrb_o = jalur;", "sb_x6"), m(3, "misaligned tetap maju", CMP, "mem_supported_i && !access_misaligned_i", "mem_supported_i", "lw_x18")], "M2", args=f"+rom +csv={E10}/MP10-PROGRAM_jejak.csv"),
]
