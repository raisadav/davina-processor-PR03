// RTL4-002: lebar 2, 4, 8 diuji habis untuk kedua nilai carry-in.
module tb_ripple_adder;
  `include "uji.svh"
  logic [7:0] a, b, s8;
  logic       cin, c2, c4, c8;
  logic [1:0] s2;
  logic [3:0] s4;
  edurv32_ripple_adder #(.WIDTH(2)) u2 (.a_i(a[1:0]), .b_i(b[1:0]), .carry_i(cin), .sum_o(s2), .carry_o(c2));
  edurv32_ripple_adder #(.WIDTH(4)) u4 (.a_i(a[3:0]), .b_i(b[3:0]), .carry_i(cin), .sum_o(s4), .carry_o(c4));
  edurv32_ripple_adder #(.WIDTH(8)) u8 (.a_i(a),      .b_i(b),      .carry_i(cin), .sum_o(s8), .carry_o(c8));
  initial begin
    mulai();
    for (int i = 0; i < 256; i++) for (int j = 0; j < 256; j++) for (int c = 0; c < 2; c++) begin
      a = i[7:0]; b = j[7:0]; cin = c[0];
      #1;
      n_cek++;
      if (int'({c8, s8}) != i + j + c)
        gagal($sformatf("W=8 %0d+%0d+%0d dapat=%0d harap=%0d", i, j, c, {c8, s8}, i + j + c));
      if (i < 16 && j < 16) begin
        n_cek++;
        if (int'({c4, s4}) != i + j + c) gagal($sformatf("W=4 %0d+%0d+%0d dapat=%0d harap=%0d", i, j, c, {c4, s4}, i + j + c));
      end
      if (i < 4 && j < 4) begin
        n_cek++;
        if (int'({c2, s2}) != i + j + c) gagal($sformatf("W=2 %0d+%0d+%0d dapat=%0d harap=%0d", i, j, c, {c2, s2}, i + j + c));
      end
    end
    lulus("RTL4-002");
  end
endmodule
