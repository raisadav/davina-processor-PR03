// RTL14-004: 1536 kombinasi valid, berhenti, 32 pola status, niat tulis, rd (x0, x1, x31), dan store.
module tb_pl_commit_gate;
  `include "uji.svh"
  logic valid_i, berhenti_i, rf_we_i, store_i, retire_o, accept_o, rf_we_o, mem_we_o;
  logic [4:0] status_i, rd_i;
  logic [3:0] h;
  string berkas;
  int    fd;
  edurv32_pl_commit_gate dut (.*);

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%1b%1b %b %b %h %b %b", valid_i, berhenti_i, status_i, rf_we_i, rd_i, store_i, h) == 7) begin
      #5 n_cek++;
      a_invalid  : assert (valid_i || !(rf_we_o || mem_we_o)) else gagal($sformatf("assertion a_invalid valid=0 status=%b rf_we=%b mem_we=%b", status_i, rf_we_o, mem_we_o));
      a_ditolak  : assert (status_i == 5'b10000 || !(rf_we_o || mem_we_o)) else gagal($sformatf("assertion a_ditolak status=%b rf_we=%b mem_we=%b", status_i, rf_we_o, mem_we_o));
      a_berhenti : assert (!berhenti_i || !(rf_we_o || mem_we_o)) else gagal($sformatf("assertion a_berhenti status=%b rf_we=%b mem_we=%b", status_i, rf_we_o, mem_we_o));
      a_x0       : assert (rd_i != 5'd0 || !rf_we_o) else gagal("assertion a_x0 rd=x0 tetap ditulis");
      if ({retire_o, accept_o, rf_we_o, mem_we_o} !== h) gagal($sformatf("valid=%b berhenti=%b status=%b we=%b rd=%0d store=%b harap=%b dapat=%b%b%b%b", valid_i, berhenti_i, status_i, rf_we_i, rd_i, store_i, h, retire_o, accept_o, rf_we_o, mem_we_o));
      #5;
    end
    if (n_cek != 1536) gagal("vektor terpotong");
    lulus("RTL14-004");
  end
endmodule
