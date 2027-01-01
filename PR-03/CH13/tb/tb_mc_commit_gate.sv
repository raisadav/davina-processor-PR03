// RTL13-004: seluruh 16 kombinasi masukan gerbang commit.
module tb_mc_commit_gate;
  `include "uji.svh"
  logic commit_phase_i, final_accept_i, rf_write_i, store_i, rf_we_o, mem_write_o, pc_we_o;
  logic [2:0] h;
  string berkas;
  int    fd;
  edurv32_mc_commit_gate dut (.*);

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%1b%1b%1b%1b %b", commit_phase_i, final_accept_i, rf_write_i, store_i, h) == 5) begin
      #5 n_cek++;
      a_sebelum_commit : assert (commit_phase_i || !(rf_we_o || mem_write_o || pc_we_o)) else gagal($sformatf("assertion a_sebelum_commit fase COMMIT=0 accept=%b rf=%b store=%b -> rf_we=%b mem_write=%b pc_we=%b", final_accept_i, rf_write_i, store_i, rf_we_o, mem_write_o, pc_we_o));
      a_ditolak : assert (final_accept_i || !(rf_we_o || mem_write_o || pc_we_o)) else gagal($sformatf("assertion a_ditolak COMMIT=%b accept=0 rf=%b store=%b -> rf_we=%b mem_write=%b pc_we=%b", commit_phase_i, rf_write_i, store_i, rf_we_o, mem_write_o, pc_we_o));
      if ({rf_we_o, mem_write_o, pc_we_o} !== h) gagal($sformatf("COMMIT=%b accept=%b rf=%b store=%b harap=%b dapat=%b%b%b", commit_phase_i, final_accept_i, rf_write_i, store_i, h, rf_we_o, mem_write_o, pc_we_o));
      #5;
    end
    if (n_cek != 16) gagal("vektor harus 16");
    lulus("RTL13-004");
  end
endmodule
