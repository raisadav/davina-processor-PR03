// RTL5-003: pelindung x0 di sekeliling bank mentah. Dua lapis: tulis ke x0 ditahan, baca x0 dipaksa nol.
module edurv32_rf_x0 (
  input  logic        clk_i,
  input  logic [4:0]  raddr1_i,
  input  logic [4:0]  raddr2_i,
  output logic [31:0] rdata1_o,
  output logic [31:0] rdata2_o,
  input  logic        we_i,
  input  logic [4:0]  waddr_i,
  input  logic [31:0] wdata_i
);
  logic        we_aman;
  logic [31:0] mentah1, mentah2;

  assign we_aman  = we_i && (waddr_i != 5'd0);
  assign rdata1_o = (raddr1_i == 5'd0) ? 32'b0 : mentah1;
  assign rdata2_o = (raddr2_i == 5'd0) ? 32'b0 : mentah2;

  edurv32_rf_1w2r u_bank (
    .clk_i, .raddr1_i, .raddr2_i, .rdata1_o(mentah1), .rdata2_o(mentah2),
    .we_i(we_aman), .waddr_i, .wdata_i
  );
endmodule
