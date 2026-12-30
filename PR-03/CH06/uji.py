E6 = "evidence/chapter06"
FI, IM, DE = "edurv32_instruction_fields.sv", "edurv32_imm_gen.sv", "edurv32_alu_decode.sv"
M = "python3 CH06/model/decode_model.py"


def dec(id, judul, opc, mutan, sinyal=["opcode_i", "funct3_i", "funct7_i", "alu_operation_o", "h_op", "valid_o", "illegal_o"]):
    v = f"build/CH06/{id}_matriks.txt"        # 2 MB, dibuat ulang tiap regresi, jadi tidak disimpan di evidence
    return dict(id=id, judul=judul, top="edurv32_alu_decode", rtl=[DE], tb="tb_alu_decode.sv", args=f"+vec={v} +id={id} +csv={E6}/{id}_matriks.csv" + (f" +opc={opc}" if opc else ""),
                gen=f"{M} decode {v} 0 0", gelombang=dict(sinyal=sinyal, lebar=8, mutan=mutan[-1]["id"]), mutan=mutan)


TESTS = [
    dict(id="RTL6-001", judul="Pengekstrak field instruksi", top="edurv32_instruction_fields", seed=6001, rtl=[FI], tb="tb_instruction_fields.sv",
         gen=f"{M} fields {E6}/RTL6-001_vektor.txt 6001 1000", args=f"+vec={E6}/RTL6-001_vektor.txt",
         gelombang=dict(sinyal=["instruction_i", "rs1_o", "h_rs1", "rs2_o", "h_rs2", "rd_o"], lebar=6),
         mutan=[dict(id="M1", nama="rs1 diambil dari [24:20]", file=FI, dari="instruction_i[19:15]", jadi="instruction_i[24:20]", harap="add_x7_x5_x12.*rs1=12.*harap.*rs1=5"),
                dict(id="M2", nama="rd diambil dari potongan immediate [12:8]", file=FI, dari="instruction_i[11:7]", jadi="instruction_i[12:8]", harap="add_x7"),
                dict(id="M3", nama="funct3 bergeser satu bit", file=FI, dari="instruction_i[14:12]", jadi="instruction_i[13:11]")]),
    dict(id="RTL6-002", judul="Pembangkit immediate I/S/B/U/J", top="edurv32_imm_gen", seed=6002, rtl=[IM], tb="tb_imm_gen.sv", tb_tambahan=["decode_invariants.sv"],
         gen=f"{M} imm {E6}/RTL6-002_vektor.txt 6002 200", args=f"+vec={E6}/RTL6-002_vektor.txt +csv={E6}/RTL6-002_hasil.csv", sva=[], sva_mutan="M3",
         gelombang=dict(sinyal=["instruction_i", "imm_kind_i", "imm_o", "h"], lebar=8, mutan="M2"),
         mutan=[dict(id="M1", nama="instruction[7] hilang dari immediate B", file=IM, dari="instruction_i[31], instruction_i[7], instruction_i[30:25]",
                     jadi="instruction_i[31], 1'b0, instruction_i[30:25]", harap="jenis=2"),
                dict(id="M2", nama="bit 11 dan bit 12 immediate B tertukar", file=IM, dari="{{19{instruction_i[31]}}, instruction_i[31], instruction_i[7],",
                     jadi="{{19{instruction_i[31]}}, instruction_i[7], instruction_i[31],", harap="jenis=2"),
                dict(id="M3", nama="nol struktural di bit 0 immediate B terlupa", file=IM, dari="{{19{instruction_i[31]}}, instruction_i[31], instruction_i[7], instruction_i[30:25], instruction_i[11:8], 1'b0}",
                     jadi="{{20{instruction_i[31]}}, instruction_i[31], instruction_i[7], instruction_i[30:25], instruction_i[11:8]}", harap="jenis=2"),
                dict(id="M4", nama="immediate I negatif diperluas dengan nol", file=IM, dari="{{20{instruction_i[31]}}, instruction_i[31:20]}",
                     jadi="{20'b0, instruction_i[31:20]}", harap="I:-2048"),
                dict(id="M5", nama="immediate S mengambil field rs2, bukan rd", file=IM, dari="instruction_i[31:25], instruction_i[11:7]}",
                     jadi="instruction_i[31:25], instruction_i[24:20]}", harap="jenis=1"),
                dict(id="M6", nama="bit 11 immediate J diambil dari bit tanda", file=IM, dari="instruction_i[19:12], instruction_i[20],",
                     jadi="instruction_i[19:12], instruction_i[31],", harap="jenis=4"),
                dict(id="M7", nama="immediate U diletakkan di bit rendah", file=IM, dari="{instruction_i[31:12], 12'b0}",
                     jadi="{12'b0, instruction_i[31:12]}", harap="jenis=3")]),
    dec("RTL6-003", "Decoder aritmetika OP", "33",
        [dict(id="M1", nama="funct7 diabaikan: SUB menjadi ADD", file=DE, dari="{F7_ALT,   3'b000}: begin valid_o = 1'b1; alu_operation_o = ALU_SUB;  end",
              jadi="{F7_ALT,   3'b000}: begin valid_o = 1'b1; alu_operation_o = ALU_ADD;  end", harap="opcode=0110011 f3=000 f7=0100000"),
         dict(id="M2", nama="SRA dikerjakan sebagai SRL", file=DE, dari="{F7_ALT,   3'b101}: begin valid_o = 1'b1; alu_operation_o = ALU_SRA;",
              jadi="{F7_ALT,   3'b101}: begin valid_o = 1'b1; alu_operation_o = ALU_SRL;", harap="opcode=0110011 f3=101 f7=0100000"),
         dict(id="M3", nama="LOAD ditandai ilegal aritmetika", file=DE, dari="    if (opcode_i == OPC_OP) begin",
              jadi="    illegal_o = (opcode_i == 7'b0000011);\n    if (opcode_i == OPC_OP) begin", harap="opcode=0000011"),
         dict(id="M4", nama="kode ALU dinomori ulang: AND dan OR bertukar", file=DE, dari="ALU_AND = 4'h2, ALU_OR  = 4'h3",
              jadi="ALU_AND = 4'h3, ALU_OR  = 4'h2", harap="f3=11")]),
    dec("RTL6-004", "Decoder aritmetika OP-IMM", "13",
        [dict(id="M1", nama="SLLI dengan bit atas salah diterima", file=DE, dari="if (funct7_i == F7_DASAR) begin valid_o = 1'b1; alu_operation_o = ALU_SLL; end",
              jadi="if (1'b1) begin valid_o = 1'b1; alu_operation_o = ALU_SLL; end", harap="opcode=0010011 f3=001 f7=0000001"),
         dict(id="M2", nama="SRAI dikerjakan sebagai SRLI", file=DE, dari="else if (funct7_i == F7_ALT) begin valid_o = 1'b1; alu_operation_o = ALU_SRA; end",
              jadi="else if (funct7_i == F7_ALT) begin valid_o = 1'b1; alu_operation_o = ALU_SRL; end", harap="opcode=0010011 f3=101 f7=0100000")]),
    dict(id="RTL6-005", judul="Kata mesin ke register file ke ALU (mini-project Bab 6)", top="edurv32_decode_rf_alu_slice", seed=6005,
         rtl=["CH04/rtl/edurv32_alu.sv", "CH05/rtl/edurv32_regfile.sv", "CH05/rtl/edurv32_rf_alu_slice.sv", FI, DE, "edurv32_decode_rf_alu_slice.sv"],
         tb="tb_decode_rf_alu_slice.sv", gen=f"{M} slice {E6}/RTL6-005_vektor.txt 6005 1000", args=f"+vec={E6}/RTL6-005_vektor.txt",
         gelombang=dict(sinyal=["clk_i", "instruction_i", "rd_o", "rs1_o", "rs2_o", "alu_operation_o", "rs1_data_o", "rs2_data_o", "result_o", "hr"], lebar=30),
         mutan=[dict(id="M1", nama="SUB menjadi ADD, terlihat pada kata jangkar", file=DE, dari="{F7_ALT,   3'b000}: begin valid_o = 1'b1; alu_operation_o = ALU_SUB;",
                     jadi="{F7_ALT,   3'b000}: begin valid_o = 1'b1; alu_operation_o = ALU_ADD;", harap="jangkar-sub decode: instr=40c283b3"),
                dict(id="M2", nama="rs1 dan rs2 tertukar", file=FI, dari="instruction_i[19:15];\n  assign rs2_o    = instruction_i[24:20]",
                     jadi="instruction_i[24:20];\n  assign rs2_o    = instruction_i[19:15]", harap="jangkar-add operand"),
                dict(id="M3", nama="OP-IMM dianggap hasil tipe R yang sah", file="edurv32_decode_rf_alu_slice.sv",
                     dari="decode_valid_o && !operand_b_is_imm_o", jadi="decode_valid_o", harap="op-imm decode")]),
]
