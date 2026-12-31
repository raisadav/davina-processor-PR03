// RTL9-004, RTL9-005, dan mini-project Bab 9: eksekusi non-memori yang digerakkan instruksi, satu instruksi per siklus.
// ADR-CTL-002: illegal, deferred, atau target misaligned menghentikan commit: PC dan register tidak berubah.
module edurv32_exec_slice (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic [31:0] instruction_i,
  output logic [31:0] pc_o,
  output logic [31:0] next_pc_o,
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
  output logic [31:0] wb_data_o,
  output logic        branch_taken_o,
  output logic        redirect_o,
  output logic        target_misaligned_o,
  output logic        commit_o
);
  logic [2:0] funct3;
  logic       dp_ilegal, alur_ilegal;

  edurv32_control_datapath_slice u_inti (
    .clk_i, .instruction_i, .pc_i(pc_o), .commit_i(commit_o), .funct3_o(funct3), .imm_o, .imm_kind_o, .alu_operation_o, .alu_a_sel_o, .alu_b_sel_o,
    .wb_sel_o, .rf_we_o, .is_branch_o, .is_jal_o, .is_jalr_o, .supported_o, .deferred_o, .illegal_o(dp_ilegal),
    .rs1_data_o, .rs2_data_o, .alu_a_o, .alu_b_o, .alu_result_o, .wb_data_o
  );

  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_control_flow u_alur (                                      // link lewat writeback Bab 8, jadi link_o tidak dipakai di sini
    .pc_i(pc_o), .rs1_i(rs1_data_o), .rs2_i(rs2_data_o), .imm_i(imm_o), .funct3_i(funct3), .is_branch_i(is_branch_o), .is_jal_i(is_jal_o), .is_jalr_i(is_jalr_o),
    .next_pc_o, .link_o(), .branch_taken_o, .redirect_o, .target_misaligned_o, .illegal_o(alur_ilegal)
  );
  /* verilator lint_on PINCONNECTEMPTY */

  assign illegal_o = dp_ilegal || alur_ilegal;
  assign commit_o  = supported_o && !illegal_o && !target_misaligned_o;

  edurv32_pc u_pc (.clk_i, .rst_ni, .next_pc_i(commit_o ? next_pc_o : pc_o), .pc_o);
endmodule
