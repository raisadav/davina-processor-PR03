E9 = "evidence/chapter09"
CU, CDP, EX = "edurv32_control_unit.sv", "edurv32_control_datapath_slice.sv", "edurv32_exec_slice.sv"
M = "python3 CH09/model/inti_model.py"
C8 = [f"CH08/rtl/edurv32_{n}.sv" for n in ("alu_a_select", "alu_b_select", "wb_select", "datapath_select", "single_cycle_datapath")]
DP = ["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", *[f"CH06/rtl/edurv32_{n}.sv" for n in ("instruction_fields", "imm_gen", "alu_decode")], *C8, CU, CDP]
FULL = DP[:-1] + [f"CH07/rtl/edurv32_{n}.sv" for n in ("branch_compare", "control_flow", "pc")] + [CDP, EX]
OPIMM = "alu_b_sel_o = 1'b1;                                          // B = immediate I"
LUI = "imm_kind_o = IMM_U; wb_sel_o = WB_IMM;"
AUIPC = "alu_a_sel_o = ASEL_PC;"
JAL = "is_jal_o = 1'b1; wb_sel_o = WB_LINK;"
JALR = "if (funct3_i == 3'b000) begin"
BR = "imm_kind_o  = IMM_B;"
LOAD = "OPC_LOAD:  deferred_o = 1'b1; "
LAIN = "default: illegal_o = 1'b1;"


def mutan(*daftar):
    semua = {"opimm": ("OP-IMM memakai rs2", OPIMM, "alu_b_sel_o = 1'b0;"), "lui": ("LUI menulis hasil ALU", LUI, "imm_kind_o = IMM_U; wb_sel_o = WB_ALU;"),
             "auipc": ("AUIPC memakai rs1", AUIPC, "alu_a_sel_o = ASEL_RS1;"), "jal": ("JAL tidak menulis PC+4", JAL, "is_jal_o = 1'b1; wb_sel_o = WB_ALU;"),
             "branch": ("BRANCH menulis rd", BR, "imm_kind_o  = IMM_B; rf_we_o = 1'b1;"), "jalr": ("JALR menerima funct3 apa pun", JALR, "if (1'b1) begin"),
             "load": ("LOAD dianggap ilegal", LOAD, "OPC_LOAD:  illegal_o = 1'b1; "), "lain": ("opcode tak dikenal dianggap deferred", LAIN, "default: deferred_o = 1'b1;"),
             "add": ("kode ALU ADD dinomori ulang", "ALU_ADD = 4'h0", "ALU_ADD = 4'h1")}
    return [dict(id=f"M{i + 1}", nama=semua[k][0], file=CU, dari=semua[k][1], jadi=semua[k][2], harap=h) for i, (k, h) in enumerate(daftar)]


def slice_(id, judul, mode, seed, n, top, rtl, tb, mt, gm, args="", **k):
    s = ["clk_i", "instruction_i", "alu_a_o", "alu_b_o", "wb_data_o", "hw", "rf_we_o", "supported_o", "deferred_o"] + (["pc_o", "next_pc_o", "commit_o"] if top == EX[:-3] else [])
    return dict(id=id, judul=judul, top=top, seed=seed, rtl=rtl, tb=tb, gen=f"{M} {mode} {E9}/{id}_vektor.txt {seed} {n}" + (f" {E9}/{id}_rom.hex" if mode == "program" else ""),
                args=f"+vec={E9}/{id}_vektor.txt +id={id} {args}".strip(), mutan=mt, gelombang=dict(sinyal=s, lebar=30, mutan=gm), **k)


TESTS = [
    dict(id="RTL9-001", judul="Unit kontrol per kelas instruksi", top=CU[:-3], rtl=[CU], tb="tb_control_unit.sv", gen="python3 CH09/model/kontrol_model.py build/CH09_kontrol.txt",
         args=f"+vec=build/CH09_kontrol.txt +csv={E9}/RTL9-001_matriks.csv", gelombang=dict(sinyal=["opcode_i", "funct3_i", "imm_kind_o", "alu_b_sel_o", "wb_sel_o", "rf_we_o", "supported_o", "deferred_o", "illegal_o"], lebar=8, mutan="M5"),
         mutan=mutan(("opimm", "OP-IMM"), ("lui", "^FAIL .* LUI"), ("auipc", "AUIPC"), ("jal", " JAL "), ("branch", "BRANCH"), ("jalr", "JALR"), ("load", "LOAD"), ("lain", "tidak-dikenal"), ("add", "."))),
    dict(id="RTL9-002", judul="Assertion status dan keamanan commit", top=CU[:-3], rtl=[CU], tb="tb_kontrol_status.sv", tb_tambahan=["kontrol_invariants.sv"], sva=[], sva_mutan="M1",
         gelombang=dict(sinyal=["opcode_i", "funct3_i", "rf_we_o", "is_branch_o", "supported_o", "deferred_o", "illegal_o"], lebar=6, mutan="M1"),
         mutan=mutan(("branch", "p_branch|p_tanpa_tulis"), ("load", "p_tunda"), ("jal", "p_link"), ("opimm", "p_opimm"))),
    slice_("RTL9-003", "Kontrol dan datapath Bab 8", "rute", 9003, 1500, CDP[:-3], DP, "tb_control_datapath.sv", mutan(("opimm", "."), ("lui", "init|lui"), ("auipc", "auipc")), "M3"),
    slice_("RTL9-004", "Kontrol dan alur kontrol Bab 7", "alur", 9004, 1500, EX[:-3], FULL, "tb_exec_slice.sv",
           mutan(("jal", "jal-maju"), ("branch", "beq-"), ("jalr", "jalr-f3-001")) +
           [dict(id="M4", nama="target misaligned tetap commit", file=EX, dari="supported_o && !illegal_o && !target_misaligned_o", jadi="supported_o && !illegal_o", harap="misaligned")], "M1", args=f"+csv={E9}/RTL9-004_matriks.csv"),
    slice_("RTL9-005", "Slice eksekusi non-memori, aliran acak", "acak", 9005, 5000, EX[:-3], FULL, "tb_exec_slice.sv",
           mutan(("opimm", "."), ("lui", "."), ("auipc", "auipc"), ("jal", "FAIL .* jal "), ("branch", "branch"), ("jalr", "jalr-cacat"), ("load", "load"), ("lain", "tak-dikenal"), ("add", ".")), "M5", args="+hanya_state", sva=["sva_exec.sv"], sva_mutan="M4"),
    slice_("MP09-PROGRAM", "Mini-project Bab 9: program digerakkan instruksi", "program", 9100, 0, EX[:-3], FULL, "tb_exec_slice.sv",
           mutan(("opimm", "addi_x1"), ("jal", "jal_x7"), ("branch", "beq_x4"), ("load", "lw_x10")), "M2", args=f"+rom={E9}/MP09-PROGRAM_rom.hex +csv={E9}/MP09-PROGRAM_jejak.csv"),
]
