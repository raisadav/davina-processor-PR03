// RTL11-001: semua kombinasi status Bab 9 dan Bab 10 yang bermakna, dengan dan tanpa reset.
module tb_status_compose;
  `include "uji.svh"
  logic aktif_i, ch9_supported_i, ch9_deferred_i, ch9_illegal_i, is_load_i, is_store_i, mem_supported_i, mem_illegal_i, internal_illegal_i, access_misaligned_i, target_misaligned_i;
  logic raw_supported_o, supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o;
  logic [10:0] v;
  logic [4:0]  harap, dapat;
  string berkas, nama;
  int    fd;

  edurv32_status_compose dut (.*);
  assign {aktif_i, ch9_supported_i, ch9_deferred_i, ch9_illegal_i, is_load_i, is_store_i, mem_supported_i, mem_illegal_i, internal_illegal_i, access_misaligned_i, target_misaligned_i} = v;
  assign dapat = {supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o};

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%b %b %s", v, harap, nama) == 3) begin
      #5 n_cek++;
      a_onehot0 : assert ($onehot0(dapat)) else gagal($sformatf("assertion a_onehot0 %s masukan=%b status=%b", nama, v, dapat));
      if (dapat !== harap) gagal($sformatf("%s aktif=%b masukan=%b sup/def/ill/akses/target dapat=%b harap=%b", nama, aktif_i, v, dapat, harap));
      #5;
    end
    if (n_cek != 112) gagal($sformatf("jumlah vektor %0d, harus 112", n_cek));
    lulus("RTL11-001");
  end
endmodule
