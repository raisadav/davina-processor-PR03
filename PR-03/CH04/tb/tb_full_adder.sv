// RTL4-001: delapan kombinasi. Harapan = penjumlahan integer a+b+c.
module tb_full_adder;
  `include "uji.svh"
  logic a_i, b_i, carry_i, sum_o, carry_o;
  int   jumlah;
  edurv32_full_adder dut (.*);
  initial begin
    mulai();
    for (int v = 0; v < 8; v++) begin
      {a_i, b_i, carry_i} = v[2:0];
      jumlah = v / 4 + (v / 2) % 2 + v % 2;
      #1; n_cek++;
      if (int'({carry_o, sum_o}) != jumlah)
        gagal($sformatf("a=%b b=%b cin=%b dapat=%b%b harap=%0d", a_i, b_i, carry_i, carry_o, sum_o, jumlah));
    end
    lulus("RTL4-001");
  end
endmodule
