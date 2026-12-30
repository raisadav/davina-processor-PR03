// Pustaka Bab 2: mux 2:1, decoder 2-ke-4, comparator unsigned. Harapan dari tabel buku 2.1, 2.3, 2.5.
module tb_combinational;
  `include "uji.svh"
  logic [31:0] d0, d1, y;
  logic        sel, eq, lt, gt, en;
  logic [1:0]  idx;
  logic [3:0]  hot;
  longint      la, lb;

  edurv32_lib2_top dut (.d0_i(d0), .d1_i(d1), .sel_i(sel), .index_i(idx), .enable_i(en),
                        .y_o(y), .onehot_o(hot), .eq_o(eq), .lt_o(lt), .gt_o(gt));

  localparam logic [3:0] DEC [0:3] = '{4'b0001, 4'b0010, 4'b0100, 4'b1000};

  task automatic pasangan(input logic [31:0] a, input logic [31:0] b);
    d0 = a; d1 = b; la = longint'({32'b0, a}); lb = longint'({32'b0, b});
    for (int s = 0; s < 2; s++) begin
      sel = s[0];
      #1;
      n_cek++;
      if (s == 0 && y !== a) gagal($sformatf("mux sel=0 dapat=%h harap=%h", y, a));
      if (s == 1 && y !== b) gagal($sformatf("mux sel=1 dapat=%h harap=%h", y, b));
      if ({eq, lt, gt} !== {la == lb, la < lb, la > lb})
        gagal($sformatf("cmp a=%h b=%h eq/lt/gt=%b%b%b", a, b, eq, lt, gt));
    end
  endtask

  initial begin
    mulai();
    en = 1'b0; idx = 2'd0; sel = 1'b0; d0 = '0; d1 = '0;
    for (int i = 0; i < 4; i++) begin
      idx = i[1:0]; en = 1'b1; #1; n_cek++;
      if (hot !== DEC[i]) gagal($sformatf("decoder index=%0d dapat=%b harap=%b", i, hot, DEC[i]));
      en = 1'b0; #1; n_cek++;
      if (hot !== 4'b0000) gagal($sformatf("decoder nonaktif index=%0d dapat=%b", i, hot));
    end
    pasangan(32'h0, 32'h1);
    pasangan(32'h2, 32'h1);
    pasangan(32'hFFFF_FFFF, 32'h0);
    pasangan(32'h8000_0000, 32'h7FFF_FFFF);
    pasangan(32'h0, 32'h0);
    repeat (500) pasangan(acak(), acak());
    lulus("LIB02");
  end
endmodule
