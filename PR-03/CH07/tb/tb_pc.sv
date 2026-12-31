// RTL7-001: PC hanya berubah di tepi naik, reset asinkron aktif rendah. Pelepasan reset selalu jauh dari tepi clock (RDC di luar cakupan).
module tb_pc;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b1;
  logic [31:0] next_pc_i = 32'h1234_5678, pc_o, v, lama;
  string       berkas;
  int          fd;
  edurv32_pc dut (.*);
`ifdef VERILATOR
  sva_pc a (.*);
`endif
  always #5 clk_i = ~clk_i;

  task automatic periksa(input string apa, input logic [31:0] harap);
    n_cek++;
    if (pc_o !== harap) gagal($sformatf("%s: rst_ni=%b next=%h pc=%h harap=%h", apa, rst_ni, next_pc_i, pc_o, harap));
  endtask

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    @(negedge clk_i); #2 rst_ni = 1'b0; #1 periksa("reset asinkron tanpa tepi clock", 32'h0);
    repeat (2) begin @(posedge clk_i); #1 periksa("reset menahan PC", 32'h0); end
    @(negedge clk_i); rst_ni = 1'b1; next_pc_i = 32'h4; #1 periksa("reset dilepas, belum ada tepi", 32'h0);
    @(posedge clk_i); #1 periksa("tepi pertama sesudah reset", 32'h4);
    while ($fscanf(fd, "%h", v) == 1) begin
      lama = pc_o;
      #1 next_pc_i = v;      #1 periksa("next PC berubah, clock tinggi", lama);
      @(negedge clk_i);      #1 periksa("tepi turun", lama);
      next_pc_i = ~v;        #1 periksa("next PC berubah, clock rendah", lama);
      next_pc_i = v;
      @(posedge clk_i);      #1 periksa("tepi naik", v);
    end
    @(negedge clk_i); next_pc_i = 32'hFFFF_FFF0;
    @(posedge clk_i); #2 rst_ni = 1'b0; #1 periksa("reset di tengah jalan", 32'h0);
    if (n_cek < 400) gagal("vektor terlalu sedikit");
    lulus("RTL7-001");
  end
endmodule
