// Alat bantu testbench. Di-include DI DALAM modul testbench.
//   gagal() : cetak kegagalan pertama lalu berhenti dengan kode keluar bukan nol
//   lulus() : cetak PASS beserta jumlah pemeriksaan
//   acak()  : bilangan pseudorandom xorshift32, hasilnya sama di semua simulator
// Plusarg: +seed=<n>  +vcd=<berkas>  +hanya_sva (pemeriksaan testbench dimatikan
//          supaya terlihat apakah assertion saja sudah cukup menangkap defect)
int unsigned n_cek = 0;
logic [31:0] rng   = 32'd1;

function automatic logic [31:0] acak();
  rng = rng ^ (rng << 13);
  rng = rng ^ (rng >> 17);
  rng = rng ^ (rng << 5);
  return rng;
endfunction

task automatic mulai();
  string berkas;
  int unsigned s;
  if ($value$plusargs("seed=%d", s)) rng = s;
  if ($value$plusargs("vcd=%s", berkas)) begin
    $dumpfile(berkas);
    $dumpvars(0);
  end
endtask

task automatic gagal(input string pesan);
  if (!$test$plusargs("hanya_sva")) begin
    $display("FAIL t=%0t %s", $time, pesan);
    $fatal(1, "berhenti pada kegagalan pertama");
  end
endtask

task automatic lulus(input string id);
  $display("PASS %s: %0d pemeriksaan, 0 kegagalan", id, n_cek);
  $finish;
endtask
