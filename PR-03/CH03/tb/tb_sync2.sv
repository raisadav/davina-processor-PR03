// RTL3-006: masukan berubah di luar tepi. Kontrak latensi: muncul tepat pada tepi naik kedua.
module tb_sync2;
  `include "uji.svh"
  logic clk_i = 1'b0, reset_i = 1'b1, async_i = 1'b0, sync_o;
  logic s1 = 1'b0, s2 = 1'b0;              // riwayat masukan pada dua tepi terakhir

  edurv32_sync2 dut (.*);
`ifdef VERILATOR
  sva_sync2 a (.*);
`endif
  always #5 clk_i = ~clk_i;

  task automatic tepi(input string nama);
    logic contoh, r;
    contoh = async_i; r = reset_i;
    @(posedge clk_i);
    s2 = r ? 1'b0 : s1;
    s1 = r ? 1'b0 : contoh;
    #1; n_cek++;
    if (sync_o !== s2) gagal($sformatf("%s: sync=%b harap=%b", nama, sync_o, s2));
  endtask

  initial begin
    mulai();
    tepi("reset"); tepi("reset");
    @(negedge clk_i); reset_i = 1'b0;
    #2 async_i = 1'b1;
    tepi("tepi ke-1 setelah naik, belum boleh terlihat");
    tepi("tepi ke-2 setelah naik, harus terlihat");
    tepi("level bertahan");
    // Reset saat kedua tahap berisi 1: setelah dilepas tidak boleh ada sisa 1.
    @(negedge clk_i); reset_i = 1'b1; async_i = 1'b0;
    tepi("reset dari keadaan 11");
    @(negedge clk_i); reset_i = 1'b0;
    tepi("setelah reset dilepas");
    tepi("setelah reset dilepas");
    repeat (500) begin
      #(1 + acak() % 7) async_i = acak();
      if (clk_i) @(negedge clk_i);
      tepi("acak");
    end
    lulus("RTL3-006");
  end
endmodule
