// RTL02-004: semua pasangan 5 nilai wajib + 1000 acak. Harapan dihitung pada bilangan 64 bit.
module tb_compare32;
  `include "uji.svh"
  logic [31:0] a_i, b_i;
  logic        eq_o, ltu_o, lt_o;
  int          beda = 0;
  localparam logic [31:0] W [0:4] = '{32'h0000_0000, 32'h0000_0001, 32'h7FFF_FFFF, 32'h8000_0000, 32'hFFFF_FFFF};

  edurv32_compare32 dut (.*);

  function automatic longint nilai(input logic [31:0] x, input logic bertanda);
    longint u;
    u = longint'({32'b0, x});
    return (bertanda && u >= 64'sd2147483648) ? u - 64'sd4294967296 : u;
  endfunction

  task automatic uji(input logic [31:0] a, input logic [31:0] b);
    logic hu, hs, he;
    a_i = a; b_i = b;
    he = nilai(a, 1'b0) == nilai(b, 1'b0);
    hu = nilai(a, 1'b0) <  nilai(b, 1'b0);
    hs = nilai(a, 1'b1) <  nilai(b, 1'b1);
    if (hu != hs) beda++;
    #1;
    n_cek++;
    if ({eq_o, ltu_o, lt_o} !== {he, hu, hs})
      gagal($sformatf("a=%h b=%h eq/ltu/lt dapat=%b%b%b harap=%b%b%b", a, b, eq_o, ltu_o, lt_o, he, hu, hs));
  endtask

  initial begin
    mulai();
    for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) uji(W[i], W[j]);
    if (beda == 0) gagal("tidak ada pasangan yang membedakan signed dan unsigned");
    $display("INFO: %0d dari 25 pasangan wajib memberi hasil signed dan unsigned yang berbeda", beda);
    repeat (1000) uji(acak(), acak());
    lulus("RTL02-004");
  end
endmodule
