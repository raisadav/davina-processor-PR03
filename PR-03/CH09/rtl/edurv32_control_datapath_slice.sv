// RTL9-003: kata instruksi -> decode Bab 6 -> kontrol Bab 9 -> datapath Bab 8. PC diberi dari luar.
// commit_i = 0 menahan tulis register (dipakai exec slice saat target jump misaligned).
module edurv32_control_datapath_slice (
  input  logic        clk_i,
  input  logic [31:0] instruction_i,
  input  logic [31:0] pc_i,
  input  logic        commit_i,
  output logic [2:0]  funct3_o,
  output logic [31:0] imm_o,
  output logic [2:0]  imm_kind_o,
  output logic [3:0]  alu_operation_o,
  output logic [1:0]  alu_a_sel_o,
  output logic        alu_b_sel_o,
  output logic [1:0]  wb_sel_o,
  output logic        rf_we_o,
  output logic        is_branch_o,
  output logic        is_jal_o,
  output logic        is_jalr_o,
  output logic        supported_o,
  output logic        deferred_o,
  output logic        illegal_o,
  output logic [31:0] rs1_data_o,
  output logic [31:0] rs2_data_o,
  output logic [31:0] alu_a_o,
  output logic [31:0] alu_b_o,
  output logic [31:0] alu_result_o,
  output logic [31:0] wb_data_o
);
  logic [6:0] opcode, funct7;
  logic [4:0] rd, rs1, rs2;
  logic [3:0] dec_operasi;
  logic       dec_valid, dec_ilegal, ctl_ilegal, imm_ilegal, dp_ilegal;

  edurv32_instruction_fields u_field (
    .instruction_i, .opcode_o(opcode), .rd_o(rd), .funct3_o, .rs1_o(rs1), .rs2_o(rs2), .funct7_o(funct7)
  );
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_alu_decode u_dec (
    .opcode_i(opcode), .funct3_i(funct3_o), .funct7_i(funct7),
    .alu_operation_o(dec_operasi), .operand_b_is_imm_o(), .valid_o(dec_valid), .illegal_o(dec_ilegal)
  );
  /* verilator lint_on PINCONNECTEMPTY */

  edurv32_control_unit u_kontrol (
    .opcode_i(opcode), .funct3_i(funct3_o), .alu_dec_operation_i(dec_operasi), .alu_dec_valid_i(dec_valid), .alu_dec_illegal_i(dec_ilegal),
    .imm_kind_o, .alu_operation_o, .alu_a_sel_o, .alu_b_sel_o, .wb_sel_o, .rf_we_o, .is_branch_o, .is_jal_o, .is_jalr_o,
    .supported_o, .deferred_o, .illegal_o(ctl_ilegal)
  );

  edurv32_imm_gen u_imm (.instruction_i, .imm_kind_i(imm_kind_o), .imm_o, .illegal_kind_o(imm_ilegal));

  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_single_cycle_datapath u_dp (
    .clk_i, .pc_i, .rs1_addr_i(rs1), .rs2_addr_i(rs2), .rd_addr_i(rd), .imm_i(imm_o),
    .alu_operation_i(alu_operation_o), .alu_a_sel_i(alu_a_sel_o), .alu_b_sel_i(alu_b_sel_o), .wb_sel_i(wb_sel_o), .rf_we_i(rf_we_o && commit_i),
    .rs1_data_o, .rs2_data_o, .alu_a_o, .alu_b_o, .alu_result_o, .wb_data_o,
    .alu_zero_o(), .alu_negative_o(), .alu_carry_o(), .alu_overflow_o(), .illegal_o(dp_ilegal)
  );
  /* verilator lint_on PINCONNECTEMPTY */

  assign illegal_o = ctl_ilegal || imm_ilegal || dp_ilegal;          // legalitas digabung, bukan dibuat ulang
endmodule
