// RTL10-004: kelas x supported x lebar x dua bit alamat rendah, habis; bit alamat atas batas dan acak.
module tb_mem_path;
  `include "uji.svh"
  logic        is_load_i = 0, is_store_i = 0, supported_i = 0, mem_read_o, mem_write_o, access_misaligned_o, cek = 0;
  logic [1:0]  size_i = '0;
  logic [31:0] effective_addr_i = '0, mem_addr_o, h_addr;
  logic [2:0]  k, h;
  string       berkas, csv;
  int          fd, fc = 0;
  edurv32_mem_path dut (.*);
  mem_path_invariants inv (.cek_i(cek), .*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "kelas,size,offset,mem_read,mem_write,access_misaligned"); end
    while ($fscanf(fd, "%h %b %h %h %b", effective_addr_i, k, size_i, h_addr, h) == 5) begin
      {is_load_i, is_store_i, supported_i} = k;
      #4 cek = 1;
      #1 n_cek++;
      if (fc != 0 && n_cek <= 96 && supported_i && (is_load_i || is_store_i) && size_i < 3) $fdisplay(fc, "%s,%0d,%0d,%b,%b,%b", is_load_i ? "LOAD" : "STORE", size_i, effective_addr_i[1:0], mem_read_o, mem_write_o, access_misaligned_o);
      if ({mem_addr_o, mem_read_o, mem_write_o, access_misaligned_o} !== {h_addr, h})
        gagal($sformatf("EA=%h load/store/sup=%b size=%0d dapat addr=%h r/w/mis=%b%b%b harap %h %b", effective_addr_i, k, size_i, mem_addr_o, mem_read_o, mem_write_o, access_misaligned_o, h_addr, h));
      cek = 0;
      #5;
    end
    if (n_cek < 1000) gagal("vektor terlalu sedikit");
    lulus("RTL10-004");
  end
endmodule
