// RTL10-001: 128 opcode x 8 funct3, habis. Harapan dari memori_model.py mode decode.
module tb_mem_decode;
  `include "uji.svh"
  logic [6:0] opcode_i = '0;
  logic [2:0] funct3_i = '0;
  logic       is_load_o, is_store_o, load_unsigned_o, supported_o, illegal_o;
  logic [1:0] size_o, h_kelas, h_size;
  logic [2:0] h_status;
  string      berkas, nama;
  int         fd;
  edurv32_mem_decode dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %b %h %b %s", opcode_i, funct3_i, h_kelas, h_size, h_status, nama) == 6) begin
      #5 n_cek++;
      if (nama != "lain") $display("TABEL %-6s opcode=%b funct3=%b load/store=%b%b size=%0d unsigned=%b supported=%b illegal=%b", nama, opcode_i, funct3_i, is_load_o, is_store_o, size_o, load_unsigned_o, supported_o, illegal_o);
      if ({is_load_o, is_store_o, size_o, load_unsigned_o, supported_o, illegal_o} !== {h_kelas, h_size, h_status})
        gagal($sformatf("%s opcode=%b f3=%b dapat load/store=%b%b size=%0d uns/sup/ill=%b%b%b harap %b %0d %b", nama, opcode_i, funct3_i, is_load_o, is_store_o, size_o, load_unsigned_o, supported_o, illegal_o, h_kelas, h_size, h_status));
      #5;
    end
    if (n_cek != 1024) gagal("ruang masukan tidak habis");
    lulus("RTL10-001");
  end
endmodule
