// Gabungan tiga selector Bab 8. KODE SELECTOR DIBEKUKAN: Bab 9 membangkitkannya, Bab 10 tidak memakai ulang kode 3.
module edurv32_datapath_select (
  input  logic [31:0] rs1_data_i,
  input  logic [31:0] rs2_data_i,
  input  logic [31:0] pc_i,
  input  logic [31:0] imm_i,
  input  logic [31:0] alu_result_i,
  input  logic [1:0]  alu_a_sel_i,
  input  logic        alu_b_sel_i,
  input  logic [1:0]  wb_sel_i,
  output logic [31:0] alu_a_o,
  output logic [31:0] alu_b_o,
  output logic [31:0] wb_data_o,
  output logic        illegal_o
);
  logic a_ilegal, wb_ilegal;

  edurv32_alu_a_select u_a  (.rs1_data_i, .pc_i, .alu_a_sel_i, .alu_a_o, .illegal_o(a_ilegal));
  edurv32_alu_b_select u_b  (.rs2_data_i, .imm_i, .alu_b_sel_i, .alu_b_o);
  edurv32_wb_select    u_wb (.alu_result_i, .pc_i, .imm_i, .wb_sel_i, .wb_data_o, .illegal_o(wb_ilegal));

  assign illegal_o = a_ilegal || wb_ilegal;
endmodule
