// Pustaka Bab 2: comparator unsigned 32 bit (listing buku 2.2.2)
module edurv32_compare_u32 (
  input  logic [31:0] a_i,
  input  logic [31:0] b_i,
  output logic        eq_o,
  output logic        lt_o,
  output logic        gt_o
);
  assign eq_o = (a_i == b_i);
  assign lt_o = (a_i < b_i);
  assign gt_o = (a_i > b_i);
endmodule
