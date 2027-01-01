// RTL11-002: tabel kebenaran commit, 128 kombinasi kendali masing-masing dengan delapan pasang data.
module tb_commit_compose;
  `include "uji.svh"
  logic raw_supported_i, deferred_i, illegal_i, access_misaligned_i, target_misaligned_i, legacy_rf_we_i, load_i, accept_o, rf_we_o, h_terima, h_tulis;
  logic [31:0] legacy_wb_i, load_data_i, rf_wdata_o, h_data;
  string berkas;
  int    fd;

  edurv32_commit_compose dut (.*);

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%1b%1b%1b%1b%1b%1b%1b %h %h %1b%1b %h", raw_supported_i, deferred_i, illegal_i, access_misaligned_i, target_misaligned_i, legacy_rf_we_i, load_i, legacy_wb_i, load_data_i, h_terima, h_tulis, h_data) == 12) begin
      #5 n_cek++;
      a_tahan : assert (!(deferred_i || illegal_i || access_misaligned_i || target_misaligned_i) || (!accept_o && !rf_we_o))
        else gagal($sformatf("assertion a_tahan def/ill/akses/target=%b%b%b%b legacy_we=%b load=%b accept=%b rf_we=%b", deferred_i, illegal_i, access_misaligned_i, target_misaligned_i, legacy_rf_we_i, load_i, accept_o, rf_we_o));
      if ({accept_o, rf_we_o} !== {h_terima, h_tulis}) gagal($sformatf("sup=%b legacy_we=%b load=%b dapat accept/we=%b%b harap=%b%b", raw_supported_i, legacy_rf_we_i, load_i, accept_o, rf_we_o, h_terima, h_tulis));
      if (rf_wdata_o !== h_data) gagal($sformatf("sumber data load=%b legacy=%h data_load=%h dapat=%h harap=%h", load_i, legacy_wb_i, load_data_i, rf_wdata_o, h_data));
      #5;
    end
    if (n_cek != 1024) gagal($sformatf("jumlah vektor %0d, harus 1024", n_cek));
    lulus("RTL11-002");
  end
endmodule
