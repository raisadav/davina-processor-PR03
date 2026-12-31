// RTL10-002: semua offset x lebar x tanda untuk word dengan byte berbeda dan nilai batas tanda.
module tb_load_unit;
  `include "uji.svh"
  logic [31:0] mem_rdata_i = '0, load_data_o, h;
  logic [1:0]  byte_offset_i = '0, size_i = '0;
  logic        unsigned_i = 0;
  string       berkas, nama, csv;
  int          fd, fc = 0;
  edurv32_load_unit dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "instruksi,word_memori,offset,size,unsigned,hasil_rtl,harapan,sama"); end
    while ($fscanf(fd, "%h %h %h %b %h %s", mem_rdata_i, byte_offset_i, size_i, unsigned_i, h, nama) == 6) begin
      #5 n_cek++;
      if (fc != 0 && n_cek <= 384 && nama != "ditolak") $fdisplay(fc, "%s,%h,%0d,%0d,%b,%h,%h,%b", nama, mem_rdata_i, byte_offset_i, size_i, unsigned_i, load_data_o, h, load_data_o === h);
      if (load_data_o !== h) gagal($sformatf("%s word=%h offset=%0d size=%0d unsigned=%b dapat=%h harap=%h", nama, mem_rdata_i, byte_offset_i, size_i, unsigned_i, load_data_o, h));
      #5;
    end
    if (n_cek < 1000) gagal("vektor terlalu sedikit");
    lulus("RTL10-002");
  end
endmodule
