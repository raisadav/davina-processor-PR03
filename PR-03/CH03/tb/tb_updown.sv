// RTL3-004: urutan wajib dari buku 3.7, lalu 2000 siklus acak. Harapan = aritmetika int modulo 16.
module tb_updown;
  `include "uji.svh"
  logic clk_i = 1'b0, reset_i = 1'b1, enable_i = 1'b0, up_i = 1'b1;
  logic [3:0] count_o;
  int harap = 0;

  edurv32_updown #(.WIDTH(4)) dut (.*);
`ifdef VERILATOR
  sva_hitung #(.WIDTH(4)) a (.*);
`endif
  always #5 clk_i = ~clk_i;

  task automatic siklus(input logic r, input logic e, input logic u, input string nama);
    @(negedge clk_i);
    reset_i = r; enable_i = e; up_i = u;
    @(posedge clk_i);
    if (r) harap = 0;
    else if (e) harap = (harap + (u ? 1 : 15)) % 16;
    #1;
    n_cek++;
    if (int'(count_o) != harap)
      gagal($sformatf("%s: r=%b e=%b up=%b count=%0d harap=%0d", nama, r, e, u, count_o, harap));
  endtask

  initial begin
    mulai();
    siklus(1, 0, 1, "reset");
    siklus(0, 1, 0, "turun dari nol");                       // 0 -> 15
    siklus(0, 1, 1, "naik dari maksimum");                   // 15 -> 0
    siklus(0, 1, 1, "arah berganti pada siklus berurutan");  // 1
    siklus(0, 1, 0, "arah berganti pada siklus berurutan");  // 0
    siklus(0, 1, 1, "arah berganti pada siklus berurutan");  // 1
    siklus(0, 0, 0, "enable mati saat arah diminta berganti");
    siklus(0, 1, 0, "lanjut turun");
    siklus(0, 1, 1, "naik");
    siklus(1, 1, 1, "reset saat enable aktif");
    repeat (17) siklus(0, 1, 1, "putaran penuh naik");
    repeat (18) siklus(0, 1, 0, "putaran penuh turun");
    repeat (2000) siklus(acak() % 16 == 0, acak() % 4 != 0, acak() % 2 == 0, "acak");
    lulus("RTL3-004");
  end
endmodule
