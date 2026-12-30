// RTL4-004: 32 jarak geser x bit atas B kotor. Harapan dihitung per bit (geser) dan per nilai 64 bit (banding).
module tb_shift_compare;
  `include "uji.svh"
  logic [31:0] a_i, b_i, result_o, h;
  logic [3:0]  operation_i;
  logic        valid_o;
  edurv32_shift_compare dut (.*);

  function automatic logic [31:0] harap(input logic [31:0] a, input logic [31:0] b, input int op);
    int n;
    logic [31:0] r;
    longint ua, ub, sa, sb;
    n  = int'(b % 32);
    ua = longint'({32'b0, a}); sa = a[31] ? ua - 64'sd4294967296 : ua;
    ub = longint'({32'b0, b}); sb = b[31] ? ub - 64'sd4294967296 : ub;
    r  = '0;
    for (int i = 0; i < 32; i++)
      case (op)
        5: if (i - n >= 0)  r[i] = a[i-n];
        6: if (i + n <= 31) r[i] = a[i+n];
        7: r[i] = (i + n <= 31) ? a[i+n] : a[31];
        default: ;
      endcase
    if (op == 8) r = (sa < sb) ? 32'd1 : 32'd0;
    if (op == 9) r = (ua < ub) ? 32'd1 : 32'd0;
    return r;
  endfunction

  task automatic uji(input logic [31:0] a, input logic [31:0] b);
    for (int op = 0; op < 16; op++) begin
      a_i = a; b_i = b; operation_i = op[3:0];
      h = harap(a, b, op);
      #1; n_cek++;
      if (result_o !== h || valid_o !== (op >= 5 && op <= 9))
        gagal($sformatf("op=%h a=%h b=%h dapat=%h/%b harap=%h", op[3:0], a, b, result_o, valid_o, h));
    end
  endtask

  initial begin
    mulai();
    for (int n = 0; n < 32; n++) begin
      uji(32'h8000_0001, n);
      uji(32'h7FFF_FFFF, n);
      uji(32'hA5A5_5A5A, 32'hFFFF_FFE0 | n);      // bit atas B harus diabaikan oleh operasi geser
    end
    uji(32'hFFFF_FFFF, 32'h0000_0001); uji(32'h0000_0001, 32'hFFFF_FFFF);
    uji(32'h8000_0000, 32'h7FFF_FFFF); uji(32'h7FFF_FFFF, 32'h8000_0000);
    uji(32'h0, 32'h0);
    repeat (500) uji(acak(), acak());
    lulus("RTL4-004");
  end
endmodule
