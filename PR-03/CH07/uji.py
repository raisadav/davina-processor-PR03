E7 = "evidence/chapter07"
PC, BC, CF, CD, SL = [f"edurv32_{n}.sv" for n in ("pc", "branch_compare", "control_flow", "control_decode", "control_flow_slice")]
M = "python3 CH07/model/control_flow_model.py"
SLICE = ["CH05/rtl/edurv32_regfile.sv", "CH06/rtl/edurv32_instruction_fields.sv", "CH06/rtl/edurv32_imm_gen.sv", BC, CF, CD, PC, SL]
SUBTARGET = "assign target_pc    = pc_i + imm_i;"


def slice_(id, judul, mode, seed, n, mutan, gm):
    return dict(id=id, judul=judul, top="edurv32_control_flow_slice", seed=seed, rtl=SLICE, tb="tb_control_flow_slice.sv", gen=f"{M} {mode} {E7}/{id}_vektor.txt {seed} {n}",
                args=f"+vec={E7}/{id}_vektor.txt +id={id}", mutan=mutan,
                gelombang=dict(sinyal=["clk_i", "instruction_i", "pc_o", "rs1_data_o", "rs2_data_o", "imm_o", "branch_taken_o", "next_pc_o", "h_next", "link_o"], lebar=30, mutan=gm))


TESTS = [
    dict(id="RTL7-001", judul="Register PC: reset asinkron dan tepi naik", top="edurv32_pc", seed=7001, rtl=[PC], tb="tb_pc.sv",
         gen=f"{M} pc {E7}/RTL7-001_vektor.txt 7001 200", args=f"+vec={E7}/RTL7-001_vektor.txt", sva=["sva_pc.sv"], sva_mutan="M2",
         gelombang=dict(sinyal=["clk_i", "rst_ni", "next_pc_i", "pc_o"], lebar=60, mutan="M1"),
         mutan=[dict(id="M1", nama="reset sinkron: tidak bekerja tanpa clock", file=PC, dari="always_ff @(posedge clk_i or negedge rst_ni)", jadi="always_ff @(posedge clk_i)", harap="reset asinkron tanpa tepi"),
                dict(id="M2", nama="PC menambah 4 pada next PC yang sudah jadi", file=PC, dari="pc_o <= next_pc_i;", jadi="pc_o <= next_pc_i + 32'd4;", harap="tepi pertama"),
                dict(id="M3", nama="PC berubah di tepi turun", file=PC, dari="@(posedge clk_i or", jadi="@(negedge clk_i or"),
                dict(id="M4", nama="alamat reset 4, bukan 0", file=PC, dari="PC_RESET = 32'h0000_0000", jadi="PC_RESET = 32'h0000_0004", harap="reset asinkron")]),
    dict(id="RTL7-002", judul="Pembanding cabang, enam relasi", top="edurv32_branch_compare", seed=7002, rtl=[BC], tb="tb_branch_compare.sv",
         gen=f"{M} banding {E7}/RTL7-002_vektor.txt 7002 200", args=f"+vec={E7}/RTL7-002_vektor.txt +csv={E7}/RTL7-002_hasil.csv",
         gelombang=dict(sinyal=["rs1_i", "rs2_i", "funct3_i", "taken_o", "illegal_o", "h"], lebar=10),
         mutan=[dict(id="M1", nama="BLT dan BGE memakai banding unsigned", file=BC, dari="($signed(rs1_i) < $signed(rs2_i))", jadi="(rs1_i < rs2_i)", harap="BLT-batas"),
                dict(id="M2", nama="funct3 010 diterima diam-diam", file=BC, dari="default: illegal_o = 1'b1;", jadi="default: illegal_o = 1'b0;", harap="ilegal"),
                dict(id="M3", nama="BGEU menjadi lebih besar saja (sama tidak dihitung)", file=BC, dari="taken_o = !kurang_unsigned;", jadi="taken_o = !kurang_unsigned && !sama;", harap="BGEU"),
                dict(id="M4", nama="BNE sama dengan BEQ", file=BC, dari="taken_o = !sama;", jadi="taken_o = sama;", harap="BNE")]),
    dict(id="RTL7-003", judul="Target, link, dan pilihan next PC", top="edurv32_control_flow", seed=7003, rtl=[BC, CF], tb="tb_control_flow.sv", tb_tambahan=["control_flow_invariants.sv"],
         gen=f"{M} alur {E7}/RTL7-003_vektor.txt 7003 3000", args=f"+vec={E7}/RTL7-003_vektor.txt +csv={E7}/RTL7-003_hasil.csv", sva=[], sva_mutan="M8",
         gelombang=dict(sinyal=["pc_i", "rs1_i", "imm_i", "is_branch_i", "is_jal_i", "is_jalr_i", "next_pc_o", "h_next", "link_o", "redirect_o"], lebar=10, mutan="M2"),
         mutan=[dict(id="M1", nama="PC bertambah 8", file=CF, dari="pc_berurutan = pc_i + 32'd4", jadi="pc_berurutan = pc_i + 32'd8", harap="^FAIL .* urut "),
                dict(id="M2", nama="dasar target cabang PC+4", file=CF, dari=SUBTARGET, jadi="assign target_pc    = pc_i + 32'd4 + imm_i;", harap="beq-mundur.*next=000000fc.*harap next=000000f8"),
                dict(id="M3", nama="bit 0 JALR tidak dinolkan", file=CF, dari="(rs1_i + imm_i) & ~32'd1", jadi="(rs1_i + imm_i)", harap="jalr-ganjil"),
                dict(id="M4", nama="link berisi target", file=CF, dari="assign link_o         = pc_berurutan;", jadi="assign link_o         = target;", harap="link="),
                dict(id="M5", nama="immediate digeser sekali lagi", file=CF, dari=SUBTARGET, jadi="assign target_pc    = pc_i + (imm_i << 1);", harap="beq-mundur"),
                dict(id="M6", nama="keputusan cabang terbalik", file=CF, dari="is_branch_i && terpenuhi && !illegal_o", jadi="is_branch_i && !terpenuhi && !illegal_o", harap="beq-mundur"),
                dict(id="M7", nama="kelas ganda diterima diam-diam", file=CF, dari="assign illegal_o   = kelas_ganda ||", jadi="assign illegal_o   =", harap="ganda-"),
                dict(id="M8", nama="misalignment disembunyikan", file=CF, dari="redirect_o && (target[1:0] != 2'b00)", jadi="1'b0 && (target[1:0] != 2'b00)", harap="misaligned")]),
    slice_("RTL7-004", "Decode, register file, dan alur kontrol", "slice", 7004, 1500,
           [dict(id="M1", nama="cabang memakai immediate I", file=SL, dari="is_branch ? IMM_B :", jadi="is_branch ? IMM_I :", harap="decode"),
            dict(id="M2", nama="rs1 dan rs2 pembanding tertukar", file=SL, dari=".rs1_i(rs1_data_o), .rs2_i(rs2_data_o)", jadi=".rs1_i(rs2_data_o), .rs2_i(rs1_data_o)", harap="alur"),
            dict(id="M3", nama="calon misaligned dimasukkan ke PC", file=SL, dari="!illegal_o && !target_misaligned_o", jadi="!illegal_o", harap="alur|PC")], "M2"),
    slice_("RTL7-005", "Jejak urutan program (mini-project Bab 7)", "jejak", 7005, 1000,
           [dict(id="M1", nama="PC bertambah 8", file=CF, dari="pc_berurutan = pc_i + 32'd4", jadi="pc_berurutan = pc_i + 32'd8", harap="1a-urut"),
            dict(id="M2", nama="dasar target cabang PC+4", file=CF, dari=SUBTARGET, jadi="assign target_pc    = is_jal_i ? pc_i + imm_i : pc_i + 32'd4 + imm_i;", harap="2-beq-diambil"),
            dict(id="M3", nama="keputusan cabang terbalik", file=CF, dari="is_branch_i && terpenuhi && !illegal_o", jadi="is_branch_i && !terpenuhi && !illegal_o", harap="2-beq-diambil"),
            dict(id="M4", nama="BLT unsigned", file=BC, dari="($signed(rs1_i) < $signed(rs2_i))", jadi="(rs1_i < rs2_i)", harap="5a-blt"),
            dict(id="M5", nama="link berisi target", file=CF, dari="assign link_o         = pc_berurutan;", jadi="assign link_o         = target;", harap="link="),
            dict(id="M6", nama="bit 0 JALR tidak dinolkan", file=CF, dari="(rs1_i + imm_i) & ~32'd1", jadi="(rs1_i + imm_i)", harap="7-jalr-bit0"),
            dict(id="M7", nama="immediate cabang digeser lagi", file=CF, dari=SUBTARGET, jadi="assign target_pc    = pc_i + (imm_i << 1);", harap="2-beq-diambil"),
            dict(id="M8", nama="misalignment disembunyikan", file=CF, dari="redirect_o && (target[1:0] != 2'b00)", jadi="1'b0 && (target[1:0] != 2'b00)", harap="8a-jalr-misaligned")], "M2"),
]
