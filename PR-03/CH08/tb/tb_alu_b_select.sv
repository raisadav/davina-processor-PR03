// RTL8-002: rs2 atau immediate. Selector 1 bit tidak punya kode ilegal; nilai x ditolak assertion a_dikenal (+injeksi_x).
module tb_alu_b_select;
  `include "uji.svh"
  logic [31:0] rs2_data_i = '0, imm_i = '0, alu_b_o, x, y, z, h;
  logic        alu_b_sel_i = 1'b0, hi;
  logic [3:0]  s;
  string       berkas;
  int          fd, n_beda = 0;
  edurv32_alu_b_select dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %h %h %h %b", x, y, z, s, h, hi) == 6) begin
      rs2_data_i = x; imm_i = y; alu_b_sel_i = s[0];
      if ($test$plusargs("injeksi_x") && n_cek == 20) alu_b_sel_i = 1'bx;
      #5 n_cek++;
      a_dikenal : assert (!$isunknown(alu_b_sel_i))
        else begin $display("FAIL t=%0t alu_b_sel tidak dikenal: sel=%b b=%h", $time, alu_b_sel_i, alu_b_o); $fatal(1, "a_dikenal"); end
      if (x != y) n_beda++;
      if (alu_b_o !== h) gagal($sformatf("sel=%b rs2=%h imm=%h dapat=%h harap=%h", alu_b_sel_i, x, y, alu_b_o, h));
      #5;
    end
    if (n_cek < 2000 || n_beda < 1900) gagal("vektor terlalu sedikit");
    lulus("RTL8-002");
  end
endmodule
