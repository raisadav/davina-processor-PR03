// RTL8-004, RTL8-005, dan mini-project Bab 8: register file beku + selector + ALU beku.
// Selector dan write enable diberi dari luar (Bab 9 yang akan membangkitkannya). Tidak ada memori data.
// ADR-DP-001: selector atau operasi ALU yang ilegal menahan tulis register.
module edurv32_single_cycle_datapath (
  input  logic        clk_i,
  input  logic [31:0] pc_i,
  input  logic [4:0]  rs1_addr_i,
  input  logic [4:0]  rs2_addr_i,
  input  logic [4:0]  rd_addr_i,
  input  logic [31:0] imm_i,
  input  logic [3:0]  alu_operation_i,
  input  logic [1:0]  alu_a_sel_i,
  input  logic        alu_b_sel_i,
  input  logic [1:0]  wb_sel_i,
  input  logic        rf_we_i,
  output logic [31:0] rs1_data_o,
  output logic [31:0] rs2_data_o,
  output logic [31:0] alu_a_o,
  output logic [31:0] alu_b_o,
  output logic [31:0] alu_result_o,
  output logic [31:0] wb_data_o,
  output logic        alu_zero_o,
  output logic        alu_negative_o,
  output logic        alu_carry_o,
  output logic        alu_overflow_o,
  output logic        illegal_o
);
  logic selector_ilegal, alu_ilegal, tulis;

  assign illegal_o = selector_ilegal || alu_ilegal;
  assign tulis     = rf_we_i && !illegal_o;

  edurv32_regfile u_rf (
    .clk_i,
    .raddr1_i(rs1_addr_i), .rdata1_o(rs1_data_o),
    .raddr2_i(rs2_addr_i), .rdata2_o(rs2_data_o),
    .we_i(tulis), .waddr_i(rd_addr_i), .wdata_i(wb_data_o)
  );

  edurv32_datapath_select u_pilih (
    .rs1_data_i(rs1_data_o), .rs2_data_i(rs2_data_o), .pc_i, .imm_i, .alu_result_i(alu_result_o),
    .alu_a_sel_i, .alu_b_sel_i, .wb_sel_i, .alu_a_o, .alu_b_o, .wb_data_o, .illegal_o(selector_ilegal)
  );

  edurv32_alu u_alu (
    .a_i(alu_a_o), .b_i(alu_b_o), .operation_i(alu_operation_i), .result_o(alu_result_o),
    .zero_o(alu_zero_o), .negative_o(alu_negative_o), .carry_o(alu_carry_o), .overflow_o(alu_overflow_o), .illegal_o(alu_ilegal)
  );
endmodule
