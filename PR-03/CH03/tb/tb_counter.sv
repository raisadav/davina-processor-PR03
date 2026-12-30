// RTL3-003: lebar 2..8, satu periode modulo penuh lebih, tahan di kedua sisi batas, reset dekat batas.
module tb_counter;
  `include "uji.svh"
  logic clk_i = 1'b0, reset_i = 1'b1, enable_i = 1'b0;
  logic [31:0] c [2:8];
  int unsigned harap = 0;

  for (genvar w = 2; w <= 8; w++) begin : g
    logic [w-1:0] cw;
    edurv32_counter #(.WIDTH(w)) dut (.clk_i, .reset_i, .enable_i, .count_o(cw));
    assign c[w] = 32'(cw);
  end
`ifdef VERILATOR
  sva_hitung #(.WIDTH(4)) a4 (.clk_i, .reset_i, .enable_i, .up_i(1'b1), .count_o(g[4].cw));
`endif
  logic [3:0] count4;
  assign count4 = g[4].cw;
  always #5 clk_i = ~clk_i;

  task automatic siklus(input logic r, input logic e, input string nama);
    @(negedge clk_i);
    reset_i = r; enable_i = e;
    @(posedge clk_i);
    if (r) harap = 0; else if (e) harap++;
    #1;
    for (int w = 2; w <= 8; w++) begin
      n_cek++;
      if (c[w] !== 32'(harap % (1 << w)))
        gagal($sformatf("%s: lebar=%0d count=%0d harap=%0d", nama, w, c[w], harap % (1 << w)));
    end
  endtask

  initial begin
    mulai();
    siklus(1, 0, "reset");
    repeat (3)   siklus(0, 0, "tahan di nol");
    for (int i = 0; i < 600; i++) begin
      siklus(0, 1, "hitung");
      if (harap % 4 == 3 || harap % 4 == 0) siklus(0, 0, "tahan di sekitar batas");
    end
    while (harap % 16 != 15) siklus(0, 1, "menuju maksimum");
    siklus(1, 1, "reset di maksimum dengan enable=1");
    siklus(0, 1, "hitung setelah reset");
    lulus("RTL3-003");
  end
endmodule
