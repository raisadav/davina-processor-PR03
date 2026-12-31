// RTL7-002: enam relasi dan dua funct3 ilegal, pasangan batas habis lalu acak. Harapan dari control_flow_model.py.
module tb_branch_compare;
  `include "uji.svh"
  logic [31:0] rs1_i = '0, rs2_i = '0;
  logic [2:0]  funct3_i = '0;
  logic        taken_o, illegal_o;
  logic [1:0]  h;
  string       berkas, csv, nama;
  int          fd, fc = 0;
  edurv32_branch_compare dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "relasi,funct3,rs1,rs2,harap_taken,harap_illegal,rtl_taken,rtl_illegal"); end
    while ($fscanf(fd, "%h %h %h %b %s", rs1_i, rs2_i, funct3_i, h, nama) == 5) begin
      #5 n_cek++;
      if (fc != 0) $fdisplay(fc, "%s,%0d,%h,%h,%b,%b,%b,%b", nama, funct3_i, rs1_i, rs2_i, h[1], h[0], taken_o, illegal_o);
      if ({taken_o, illegal_o} !== h) gagal($sformatf("%s f3=%b rs1=%h rs2=%h dapat taken=%b illegal=%b harap %b %b", nama, funct3_i, rs1_i, rs2_i, taken_o, illegal_o, h[1], h[0]));
      #5;
    end
    if (n_cek < 2000) gagal("vektor terlalu sedikit");
    lulus("RTL7-002");
  end
endmodule
