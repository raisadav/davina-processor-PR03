// RTL7-004, RTL7-005, dan mini-project Bab 7: kata instruksi -> field, immediate, register file -> next PC -> PC.
// Port tulis register file dipegang testbench: link belum ditulis ke rd (Bab 8 dan 9).
// ADR-CF-002: calon yang misaligned atau ilegal tetap terlihat di next_pc_o, tetapi PC ditahan (pc_commit_o = 0).
module edurv32_control_flow_slice (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic [31:0] instruction_i,
  input  logic        rf_we_i,
  input  logic [4:0]  rf_waddr_i,
  input  logic [31:0] rf_wdata_i,
  output logic [31:0] pc_o,
  output logic [4:0]  rs1_o,
  output logic [4:0]  rs2_o,
  output logic [31:0] rs1_data_o,
  output logic [31:0] rs2_data_o,
  output logic [31:0] imm_o,
  output logic [31:0] next_pc_o,
  output logic [31:0] link_o,
  output logic        branch_taken_o,
  output logic        redirect_o,
  output logic        target_misaligned_o,
  output logic        illegal_o,
  output logic        pc_commit_o
);
  localparam logic [2:0] IMM_I = 3'd0, IMM_B = 3'd2, IMM_J = 3'd4;

  logic [6:0] opcode;
  logic [2:0] funct3, jenis;
  logic       is_branch, is_jal, is_jalr;

  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_instruction_fields u_field (
    .instruction_i, .opcode_o(opcode), .rd_o(), .funct3_o(funct3), .rs1_o, .rs2_o, .funct7_o()
  );
  edurv32_control_decode u_kelas (.opcode_i(opcode), .is_branch_o(is_branch), .is_jal_o(is_jal), .is_jalr_o(is_jalr));

  assign jenis = is_branch ? IMM_B : is_jal ? IMM_J : IMM_I;
  edurv32_imm_gen u_imm (.instruction_i, .imm_kind_i(jenis), .imm_o, .illegal_kind_o());
  /* verilator lint_on PINCONNECTEMPTY */

  edurv32_regfile u_rf (
    .clk_i, .raddr1_i(rs1_o), .raddr2_i(rs2_o), .rdata1_o(rs1_data_o), .rdata2_o(rs2_data_o),
    .we_i(rf_we_i), .waddr_i(rf_waddr_i), .wdata_i(rf_wdata_i)
  );

  edurv32_control_flow u_alur (
    .pc_i(pc_o), .rs1_i(rs1_data_o), .rs2_i(rs2_data_o), .imm_i(imm_o), .funct3_i(funct3),
    .is_branch_i(is_branch), .is_jal_i(is_jal), .is_jalr_i(is_jalr),
    .next_pc_o, .link_o, .branch_taken_o, .redirect_o, .target_misaligned_o, .illegal_o
  );

  assign pc_commit_o = !illegal_o && !target_misaligned_o;
  edurv32_pc u_pc (.clk_i, .rst_ni, .next_pc_i(pc_commit_o ? next_pc_o : pc_o), .pc_o);
endmodule
