// RTL8-002: sumber operand B. 0 = rs2, 1 = immediate. Selector 1 bit: semua kode 2-state legal, jadi tidak ada illegal_o.
module edurv32_alu_b_select (
  input  logic [31:0] rs2_data_i,
  input  logic [31:0] imm_i,
  input  logic        alu_b_sel_i,
  output logic [31:0] alu_b_o
);
  assign alu_b_o = alu_b_sel_i ? imm_i : rs2_data_i;
endmodule
