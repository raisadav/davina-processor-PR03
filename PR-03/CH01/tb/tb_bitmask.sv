// Mini-project Bab 1: RTL dibandingkan dengan vektor dari model Python.
module tb_bitmask;
  `include "uji.svh"
  logic [31:0] word_i, mask_i, masked_o, harap;
  logic        nonzero_o, harap_nz;
  int          fd, fc = 0;
  string       berkas, csv;

  edurv32_bitmask #(.WIDTH(32)) dut (.*);

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin
      fc = $fopen(csv, "w");
      $fdisplay(fc, "seed,word,mask,harapan_notebook,harapan_nonzero,hasil_rtl,rtl_nonzero,beda");
    end
    while ($fscanf(fd, "%h %h %h %b", word_i, mask_i, harap, harap_nz) == 4) begin
      #1;
      n_cek++;
      if (fc != 0) $fdisplay(fc, "%0d,%h,%h,%h,%b,%h,%b,%0d", rng, word_i, mask_i, harap, harap_nz, masked_o, nonzero_o, {masked_o, nonzero_o} !== {harap, harap_nz});
      if (masked_o !== harap || nonzero_o !== harap_nz)
        gagal($sformatf("vektor %0d word=%h mask=%h dapat=%h/%b harap=%h/%b",
                        n_cek, word_i, mask_i, masked_o, nonzero_o, harap, harap_nz));
    end
    if (n_cek < 100) gagal("vektor kurang dari 100");
    lulus("MP01-BITFIELD");
  end
endmodule
