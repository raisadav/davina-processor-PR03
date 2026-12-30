// RTL6-002: harapan = nilai integer yang dipakai encoder, jadi tidak ada decoder kedua yang ditiru.
module tb_imm_gen;
  `include "uji.svh"
  logic [31:0] instruction_i, imm_o, h;
  logic [2:0]  imm_kind_i;
  logic        illegal_kind_o, h_il, cek_i = 1'b0;
  int          per_jenis [0:7];
  string       berkas, nama, csv;
  int          fd, fc = 0;
  edurv32_imm_gen   dut (.*);
  decode_invariants inv (.*);
  initial begin
    mulai();
    for (int i = 0; i < 8; i++) per_jenis[i] = 0;
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
`ifndef VERILATOR
    if ($value$plusargs("csv=%s", csv)) begin
      fc = $fopen(csv, "w");
      $fdisplay(fc, "kasus,instruksi,jenis,harapan,harapan_ilegal,hasil_rtl,rtl_ilegal,beda");
    end
`endif
    while ($fscanf(fd, "%h %h %h %b %s", instruction_i, imm_kind_i, h, h_il, nama) == 5) begin
      #1; n_cek++; per_jenis[imm_kind_i]++;
      if (fc != 0) $fdisplay(fc, "%s,%h,%0d,%h,%b,%h,%b,%0d", nama, instruction_i, imm_kind_i, h, h_il, imm_o, illegal_kind_o, {imm_o, illegal_kind_o} !== {h, h_il});
      if ({imm_o, illegal_kind_o} !== {h, h_il})
        gagal($sformatf("%s instr=%h jenis=%0d dapat=%h/%b harap=%h/%b", nama, instruction_i, imm_kind_i, imm_o, illegal_kind_o, h, h_il));
      cek_i = 1'b1; #1; cek_i = 1'b0;
    end
    for (int i = 0; i < 8; i++) if (per_jenis[i] < 20) gagal($sformatf("jenis %0d hanya %0d vektor", i, per_jenis[i]));
    lulus("RTL6-002");
  end
endmodule
