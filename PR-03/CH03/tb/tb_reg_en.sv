// RTL3-002: lebar 1, 8, 32 diuji bersama: reset, tangkap, tahan, reset mengalahkan enable.
module tb_reg_en;
  `include "uji.svh"
  logic clk_i = 1'b0, reset_i = 1'b1, enable_i = 1'b0;
  logic [31:0] d = '0, q32, harap = '0;
  logic [7:0]  q8;
  logic        q1;

  edurv32_reg_en #(.WIDTH(32)) u32 (.clk_i, .reset_i, .enable_i, .d_i(d),      .q_o(q32));
  edurv32_reg_en #(.WIDTH(8))  u8  (.clk_i, .reset_i, .enable_i, .d_i(d[7:0]), .q_o(q8));
  edurv32_reg_en #(.WIDTH(1))  u1  (.clk_i, .reset_i, .enable_i, .d_i(d[0]),   .q_o(q1));
`ifdef VERILATOR
  sva_reg #(.WIDTH(32)) a32 (.clk_i, .reset_i, .enable_i, .d_i(d), .q_o(q32));
`endif
  always #5 clk_i = ~clk_i;

  // Masukan diganti di tepi turun supaya tidak balapan dengan tepi naik.
  task automatic siklus(input logic r, input logic e, input logic [31:0] data, input string nama);
    @(negedge clk_i);
    reset_i = r; enable_i = e; d = data;
    #1; n_cek++;
    if (q32 !== harap) gagal($sformatf("%s: berubah sebelum tepi naik q=%h harap=%h", nama, q32, harap));
    @(posedge clk_i);
    if (r) harap = '0; else if (e) harap = data;
    #1; n_cek++;
    if (q32 !== harap || q8 !== harap[7:0] || q1 !== harap[0])
      gagal($sformatf("%s: r=%b e=%b d=%h q32=%h q8=%h q1=%b harap=%h", nama, r, e, data, q32, q8, q1, harap));
  endtask

  initial begin
    mulai();
    @(posedge clk_i); @(posedge clk_i);
    siklus(1, 0, 32'hFFFF_FFFF, "reset");
    siklus(0, 1, 32'h1234_5678, "tangkap");
    siklus(0, 0, 32'hDEAD_BEEF, "tahan");
    siklus(0, 0, 32'h0000_0000, "tahan");
    siklus(0, 1, 32'hDEAD_BEEF, "tangkap");
    siklus(1, 1, 32'hFFFF_FFFF, "reset+enable");
    siklus(0, 1, 32'hFFFF_FFFF, "tangkap setelah reset");
    repeat (300) siklus(acak() % 8 == 0, acak() % 2 == 0, acak(), "acak");
    lulus("RTL3-002");
  end
endmodule
