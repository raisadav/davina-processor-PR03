// RTL01-002: harapan dihitung bit demi bit dari tabel kebenaran harfiah.
module tb_mask_unit32;
  `include "uji.svh"
  logic [31:0] a_i, b_i, result_o, harap;
  logic [1:0]  op_i;

  edurv32_mask_unit32 dut (.*);

  function automatic logic [3:0] tabel(input logic [1:0] op);
    case (op)                      // ab: 11 10 01 00
      2'b00:   return 4'b1000;     // AND
      2'b01:   return 4'b1110;     // OR
      2'b10:   return 4'b0110;     // XOR
      default: return 4'b0011;     // NOT a
    endcase
  endfunction

  task automatic uji(input logic [31:0] a, input logic [31:0] b);
    logic [3:0] t;
    for (int op = 0; op < 4; op++) begin
      a_i = a; b_i = b; op_i = op[1:0];
      t = tabel(op[1:0]);
      for (int i = 0; i < 32; i++) harap[i] = t[{a[i], b[i]}];
      #1;
      n_cek++;
      if (result_o !== harap)
        gagal($sformatf("op=%b a=%h b=%h dapat=%h harap=%h", op_i, a_i, b_i, result_o, harap));
    end
  endtask

  initial begin
    mulai();
    uji(32'h0000_0000, 32'h0000_0000);
    uji(32'hFFFF_FFFF, 32'hFFFF_FFFF);
    uji(32'h0000_0000, 32'hFFFF_FFFF);
    uji(32'hAAAA_AAAA, 32'h5555_5555);
    uji(32'hAAAA_AAAA, 32'hFFFF_0000);
    for (int i = 0; i < 32; i++) begin        // one-hot
      uji(32'h1 << i, 32'hFFFF_FFFF);
      uji(32'hFFFF_FFFF, 32'h1 << i);
      uji(32'h1 << i, 32'h1 << i);
    end
    for (int k = 0; k < 250; k++) uji(acak(), acak());
    lulus("RTL01-002");
  end
endmodule
