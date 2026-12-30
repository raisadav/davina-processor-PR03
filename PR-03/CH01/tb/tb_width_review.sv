// RTL01-003: uji batas untuk membuktikan setiap perbaikan. Harapan memakai aritmetika int 32 bit.
module tb_width_review;
  `include "uji.svh"
  logic [7:0]  a_i, b_i;
  logic [3:0]  count_i;
  logic [8:0]  sum_o;
  logic [31:0] ext_o;
  logic        less_o, wrap_o;
  logic [15:0] prod_o;
  int          sa, sb;

  edurv32_width_review dut (.*);

  initial begin
    mulai();
    for (int a = 0; a < 256; a++) begin
      for (int b = 0; b < 256; b++) begin
        a_i = a[7:0]; b_i = b[7:0]; count_i = a[3:0];
        sa = (a > 127) ? a - 256 : a;
        sb = (b > 127) ? b - 256 : b;
        #1;
        n_cek += 5;
        if (int'(sum_o) != a + b)
          gagal($sformatf("F1 sum: %0d + %0d dapat=%0d harap=%0d", a, b, sum_o, a + b));
        if ($signed(ext_o) != sa)
          gagal($sformatf("F2 ext: pola %h dapat=%0d harap=%0d", a_i, $signed(ext_o), sa));
        if (less_o !== (sa < sb))
          gagal($sformatf("F3 less: %0d < %0d dapat=%b harap=%b", sa, sb, less_o, sa < sb));
        if (wrap_o !== ((a % 16) == 15))
          gagal($sformatf("F4 wrap: count=%0d dapat=%b harap=%b", count_i, wrap_o, (a % 16) == 15));
        if (int'(prod_o) != a * b)
          gagal($sformatf("F5 prod: %0d x %0d dapat=%0d harap=%0d", a, b, prod_o, a * b));
      end
    end
    lulus("RTL01-003");
  end
endmodule
