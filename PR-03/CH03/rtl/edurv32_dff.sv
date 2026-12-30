// RTL3-001: flip-flop D satu bit, tepi naik, tanpa reset
module edurv32_dff (
  input  logic clk_i,
  input  logic d_i,
  output logic q_o
);
  always_ff @(posedge clk_i) q_o <= d_i;
endmodule
