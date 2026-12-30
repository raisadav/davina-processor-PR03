// RTL5-002: bank mentah dengan dua port baca yang independen. x0 BELUM istimewa.
module edurv32_rf_1w2r (
  input  logic        clk_i,
  input  logic [4:0]  raddr1_i,
  input  logic [4:0]  raddr2_i,
  output logic [31:0] rdata1_o,
  output logic [31:0] rdata2_o,
  input  logic        we_i,
  input  logic [4:0]  waddr_i,
  input  logic [31:0] wdata_i
);
  logic [31:0] regs_q [0:31];

  always_ff @(posedge clk_i)
    if (we_i) regs_q[waddr_i] <= wdata_i;

  assign rdata1_o = regs_q[raddr1_i];
  assign rdata2_o = regs_q[raddr2_i];
endmodule
