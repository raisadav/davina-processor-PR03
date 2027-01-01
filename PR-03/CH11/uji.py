E11, ARS, PEN = "evidence/chapter11", "python3 CH11/model/arsitektur.py", "python3 CH11/model/penyusun_model.py"
ST, CM, CORE = "edurv32_status_compose.sv", "edurv32_commit_compose.sv", "edurv32_singlecycle_core.sv"
BEKU = ["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", *[f"CH06/rtl/edurv32_{n}.sv" for n in ("instruction_fields", "imm_gen", "alu_decode")], *[f"CH07/rtl/edurv32_{n}.sv" for n in ("branch_compare", "control_flow", "pc")],
        *[f"CH08/rtl/edurv32_{n}.sv" for n in ("alu_a_select", "alu_b_select", "wb_select", "datapath_select")], "CH09/rtl/edurv32_control_unit.sv", *[f"CH10/rtl/edurv32_{n}.sv" for n in ("mem_decode", "load_unit", "store_unit", "mem_path")]]
MODEL = ["edurv32_imem_model.sv", "edurv32_dmem_model.sv"]


def m(i, nama, file, dari, jadi, harap):
    return dict(id=f"M{i}", nama=nama, file=file, dari=dari, jadi=jadi, harap=harap)


def inti(id, judul, mode, mt, gm, n="", args="", **k):
    p = f"build/{id}.txt"
    return dict(id=id, judul=judul, top=CORE[:-3], rtl=BEKU + [ST, CM, CORE], tb="tb_singlecycle_core.sv", tb_tambahan=MODEL, gen=f"{ARS} {mode} {p} {n}".strip(), args=f"+id={id} +prog={p} {args}".strip(), mutan=mt,
                gelombang=dict(sinyal=["clk_i", "rst_ni", "imem_addr_o", "imem_rdata_i", "mem_addr_o", "mem_read_o", "mem_write_o", "mem_wdata_o", "mem_wstrb_o", "commit_rd_addr_o", "commit_rd_data_o", "commit_rd_we_o", "supported_o", "commit_valid_o"], lebar=40, mutan=gm), **k)


PC4 = ("accept ? next_pc_raw : pc;", "accept ? pc + 32'd4 : pc;")
M12 = m(12, "jejak melaporkan PC sesudah pembaruan", CORE, "commit_pc_o      = pc;", "commit_pc_o      = next_pc_commit;", "program=A baris=0 .*field=pc ")
KAMPANYE = [
    m(1, "PC selalu PC+4", CORE, *PC4, "program=C baris=2 .*field=next_pc expected=00000004 actual=0000000c"),
    m(2, "gerbang accept dilepas dari tulis register", CM, "accept_o && (load_i || legacy_rf_we_i)", "(load_i || legacy_rf_we_i)", "program=l[wh]-misaligned .*field=rd_we expected=00000000 actual=00000001|RESET program=A x1"),
    m(3, "gerbang accept dilepas dari tulis memori", CORE, "accept && mem_write_raw", "mem_write_raw", r"RESET program=(lane|store-pertama) mem"),
    m(4, "load memakai kode writeback 3", CORE, ".wb_sel_i(ctl_wb_sel)", ".wb_sel_i(is_load ? 2'd3 : ctl_wb_sel)", "program=B baris=4 .*field=status .*actual=00000004"),
    m(5, "ALU-B tidak dipindah ke immediate untuk load/store", CORE, "mem_supported ? 1'b1 : ctl_b_sel", "ctl_b_sel", "program=B baris=3 .*field=(mem_addr|status)"),
    m(6, "load ke x0 membatalkan pembacaan memori", CORE, "accept && mem_read_raw", "accept && mem_read_raw && rd != 5'd0", "program=B baris=8 .*field=mem_read expected=00000001 actual=00000000"),
    m(7, "store ikut menulis register", CORE, ".legacy_rf_we_i(ctl_rf_we)", ".legacy_rf_we_i(ctl_rf_we || is_store)", "program=(lane|store-imm-rd) .*field=rd_we expected=00000000 actual=00000001"),
    m(8, "target misaligned diabaikan", CORE, ".target_misaligned_i(target_raw)", ".target_misaligned_i(1'b0)", "program=jal-misaligned baris=1 .*field=status"),
    m(9, "store misaligned tetap menulis memori", CORE, "accept && mem_write_raw", "aktif && is_store && mem_supported", "program=sw-misaligned .*field=mem_write expected=00000000 actual=00000001"),
    m(10, "SYSTEM yang ditunda memajukan PC", CORE, *("accept ? next_pc_raw : pc;", "(accept || deferred_o) ? next_pc_raw : pc;"), "program=A baris=5 .*insn=00100073 field=next_pc expected=00000014 actual=00000018"),
    m(11, "opcode asing dianggap ADD", "edurv32_control_unit.sv", "default: illegal_o = 1'b1;", "default: begin supported_o = 1'b1; rf_we_o = 1'b1; end", "program=(kata-nol|opcode-asing) .*field=status expected=00000004 actual=00000010"),
    M12,
    m(13, "instruksi di alamat 0 diterima selama reset", CORE, "assign aktif = rst_ni;", "assign aktif = 1'b1;", "RESET program=A x1 berubah selama reset"),
]
TESTS = [
    dict(id="RTL11-001", judul="Penyusun status seluruh inti", top=ST[:-3], rtl=[ST], tb="tb_status_compose.sv", gen=f"{PEN} status build/CH11_status.txt", args="+vec=build/CH11_status.txt",
         gelombang=dict(sinyal=["aktif_i", "ch9_supported_i", "ch9_deferred_i", "is_load_i", "is_store_i", "mem_supported_i", "mem_illegal_i", "access_misaligned_i", "supported_o", "deferred_o", "illegal_o"], lebar=60, mutan="M1"),
         mutan=[m(1, "LOAD tetap deferred", ST, "kelas_mem           = is_load_i || is_store_i", "kelas_mem           = is_store_i", "memori-load"), m(2, "instruksi memori cacat tidak dilaporkan illegal", ST, "ch9_illegal_i || mem_illegal_i ||", "ch9_illegal_i ||", "memori-cacat-load"),
                m(3, "akses misaligned dicap illegal juga", ST, "mem_illegal_i || internal_illegal_i;", "mem_illegal_i || internal_illegal_i || access_misaligned_i;", "akses|memori"), m(4, "cacat internal diabaikan", ST, " || internal_illegal_i;", ";", "biasa"),
                m(5, "diterima selama reset", ST, "aktif_i && (ch9", "(ch9", "aktif=0")]),
    dict(id="RTL11-002", judul="Penyusun commit akhir", top=CM[:-3], rtl=[CM], tb="tb_commit_compose.sv", gen=f"{PEN} commit build/CH11_commit.txt {E11}/RTL11-002_tabel.csv", args="+vec=build/CH11_commit.txt",
         gelombang=dict(sinyal=["raw_supported_i", "deferred_i", "illegal_i", "access_misaligned_i", "target_misaligned_i", "legacy_rf_we_i", "load_i", "accept_o", "rf_we_o", "legacy_wb_i", "load_data_i", "rf_wdata_o"], lebar=60, mutan="M1"),
         mutan=[m(1, "satu gerbang accept dilepas (misaligned)", CM, " && !access_misaligned_i", "", "a_tahan"), m(2, "data load tidak dipilih", CM, "load_i ? load_data_i : legacy_wb_i", "legacy_wb_i", "sumber data load=1"),
                m(3, "load tidak meminta tulis register", CM, "(load_i || legacy_rf_we_i)", "legacy_rf_we_i", "load=1 dapat accept/we=10"), m(4, "tulis register tanpa accept", CM, "accept_o && (load_i", "(load_i", "a_tahan|sup=0")]),
    inti("RTL11-003", "Integrasi inti, reset, dan program smoke", "smoke", [M12, {**KAMPANYE[12], "id": "M2"}, m(3, "PC tidak maju", CORE, "accept ? next_pc_raw : pc;", "pc;", "program=A baris=0 .*field=next_pc expected=00000004 actual=00000000")], "M12", args=f"+jejak={E11}/RTL11-003_smoke.csv"),
    inti("RTL11-004", "Program A, B, dan C lawan jejak model", "abc", [{**KAMPANYE[0], "id": "M1"}, {**KAMPANYE[5], "id": "M2"}, m(3, "data load bukan hasil unit load", CORE, ".load_data_i(load_data)", ".load_data_i(mem_rdata_i)", "program=B baris=4 .*field=rd_data expected=00000044 actual=11223344")], "M1", args=f"+jejak={E11}/RTL11-004_dut.csv"),
    inti("RTL11-005", "Kampanye mutasi Tabel 11.14", "kampanye", KAMPANYE, "M7", args=f"+jejak={E11}/RTL11-005_dut.csv", sva=["sva_core.sv"], sva_mutan="M7"),
    inti("MP11-CORE", "Mini-project Bab 11: regresi rilis seluruh inti", "rilis", [m(1, "SLTU memakai banding bertanda", "edurv32_alu.sv", "ALU_SLTU: result_o = {31'b0, (a_i < b_i)};", "ALU_SLTU: result_o = {31'b0, ($signed(a_i) < $signed(b_i))};", "field=rd_data"), {**KAMPANYE[8], "id": "M2"}, {**KAMPANYE[11], "id": "M3"}], "M2", n=f"300 {E11}/MP11-CORE_coverage.csv"),
]
