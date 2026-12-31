// RTL10-003: wdata dan wstrb diperiksa terpisah supaya jelas mana yang salah.
module tb_store_unit;
  `include "uji.svh"
  logic [31:0] rs2_data_i = '0, mem_wdata_o, h_data;
  logic [1:0]  byte_offset_i = '0, size_i = '0;
  logic [3:0]  mem_wstrb_o, h_strb;
  string       berkas, nama, csv;
  int          fd, fc = 0;
  edurv32_store_unit dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "instruksi,rs2,offset,wdata_rtl,wstrb_rtl,wdata_harap,wstrb_harap"); end
    while ($fscanf(fd, "%h %h %h %h %b %s", rs2_data_i, byte_offset_i, size_i, h_data, h_strb, nama) == 6) begin
      #5 n_cek++;
      if (fc != 0 && n_cek <= 32 && nama != "ditolak") $fdisplay(fc, "%s,%h,%0d,%h,%b,%h,%b", nama, rs2_data_i, byte_offset_i, mem_wdata_o, mem_wstrb_o, h_data, h_strb);
      if (mem_wstrb_o !== h_strb) gagal($sformatf("%s wstrb: rs2=%h offset=%0d dapat=%b harap=%b", nama, rs2_data_i, byte_offset_i, mem_wstrb_o, h_strb));
      if (mem_wdata_o !== h_data) gagal($sformatf("%s wdata: rs2=%h offset=%0d dapat=%h harap=%h", nama, rs2_data_i, byte_offset_i, mem_wdata_o, h_data));
      #5;
    end
    if (n_cek < 1000) gagal("vektor terlalu sedikit");
    lulus("RTL10-003");
  end
endmodule
