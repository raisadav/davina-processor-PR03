// RTL5-002: harapan dari model riwayat tulis (Python), diperiksa sebelum dan sesudah tepi.
module tb_rf_1w2r;
  logic        clk_i, we_i;
  logic [4:0]  raddr1_i, raddr2_i, waddr_i;
  logic [31:0] rdata1_o, rdata2_o, wdata_i;
  edurv32_rf_1w2r dut (.*);
  rf_penguji #(.ID("RTL5-002"), .CEK_X(1'b0)) uji (
    .clk_o(clk_i), .raddr1_o(raddr1_i), .raddr2_o(raddr2_i), .we_o(we_i), .waddr_o(waddr_i), .wdata_o(wdata_i),
    .rdata1_i(rdata1_o), .rdata2_i(rdata2_o));
  rf_kendali_dikenal k (.*);
endmodule
