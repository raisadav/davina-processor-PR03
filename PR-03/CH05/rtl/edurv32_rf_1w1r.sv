// RTL5-001: bank 32x32, satu port tulis sinkron, satu port baca kombinasional. x0 BELUM istimewa.
module edurv32_rf_1w1r (
  input  logic        clk_i,
  input  logic [4:0]  raddr_i,
  output logic [31:0] rdata_o,
  input  logic        we_i,
  input  logic [4:0]  waddr_i,
  input  logic [31:0] wdata_i
);
  logic [31:0] regs_q [0:31];

  always_ff @(posedge clk_i)
    if (we_i) regs_q[waddr_i] <= wdata_i;

  assign rdata_o = regs_q[raddr_i];
endmodule
