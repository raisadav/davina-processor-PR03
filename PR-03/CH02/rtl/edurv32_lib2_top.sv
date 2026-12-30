// Pembungkus uji untuk tiga blok pustaka Bab 2; bukan bagian datapath.
module edurv32_lib2_top (
  input  logic [31:0] d0_i,
  input  logic [31:0] d1_i,
  input  logic        sel_i,
  input  logic [1:0]  index_i,
  input  logic        enable_i,
  output logic [31:0] y_o,
  output logic [3:0]  onehot_o,
  output logic        eq_o,
  output logic        lt_o,
  output logic        gt_o
);
  edurv32_mux2_32          u_mux (.d0_i, .d1_i, .sel_i, .y_o);
  edurv32_decoder #(.N(2)) u_dec (.index_i, .enable_i, .onehot_o);
  edurv32_compare_u32      u_cmp (.a_i(d0_i), .b_i(d1_i), .eq_o, .lt_o, .gt_o);
endmodule
