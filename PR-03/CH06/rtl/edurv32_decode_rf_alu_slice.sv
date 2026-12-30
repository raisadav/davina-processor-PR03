// RTL6-005 dan mini-project Bab 6: kata mesin -> field -> register file -> ALU.
// rd hanya metadata: port tulis register file dikendalikan testbench, tidak ada writeback (Bab 9).
module edurv32_decode_rf_alu_slice (
  input  logic        clk_i,
  input  logic [31:0] instruction_i,
  input  logic        rf_we_i,
  input  logic [4:0]  rf_waddr_i,
  input  logic [31:0] rf_wdata_i,
  output logic [4:0]  rd_o,
  output logic [4:0]  rs1_o,
  output logic [4:0]  rs2_o,
  output logic [3:0]  alu_operation_o,
  output logic        operand_b_is_imm_o,
  output logic        decode_valid_o,
  output logic        decode_illegal_o,
  output logic        rtype_valid_o,
  output logic [31:0] rs1_data_o,
  output logic [31:0] rs2_data_o,
  output logic [31:0] result_o,
  output logic        zero_o,
  output logic        negative_o,
  output logic        carry_o,
  output logic        overflow_o,
  output logic        alu_illegal_o
);
  logic [6:0] opcode, funct7;
  logic [2:0] funct3;

  edurv32_instruction_fields u_field (
    .instruction_i, .opcode_o(opcode), .rd_o, .funct3_o(funct3), .rs1_o, .rs2_o, .funct7_o(funct7)
  );

  edurv32_alu_decode u_decode (
    .opcode_i(opcode), .funct3_i(funct3), .funct7_i(funct7),
    .alu_operation_o, .operand_b_is_imm_o, .valid_o(decode_valid_o), .illegal_o(decode_illegal_o)
  );

  // Hasil hanya bermakna untuk tipe R: mux operand immediate baru ada di Bab 8.
  assign rtype_valid_o = decode_valid_o && !operand_b_is_imm_o;

  edurv32_rf_alu_slice u_exec (
    .clk_i, .rs1_addr_i(rs1_o), .rs2_addr_i(rs2_o), .rf_we_i, .rf_waddr_i, .rf_wdata_i,
    .operation_i(alu_operation_o), .rs1_data_o, .rs2_data_o, .result_o, .zero_o, .negative_o,
    .carry_o, .overflow_o, .illegal_o(alu_illegal_o)
  );
endmodule
