// RTL6-001: vektor NB6-001, balik satu bit bergantian, dan kata acak. Harapan dari irisan teks biner (Python).
module tb_instruction_fields;
  `include "uji.svh"
  logic [31:0] instruction_i;
  logic [6:0]  opcode_o, funct7_o, h_op, h_f7;
  logic [4:0]  rd_o, rs1_o, rs2_o, h_rd, h_rs1, h_rs2;
  logic [2:0]  funct3_o, h_f3;
  string       berkas, nama;
  int          fd;
  edurv32_instruction_fields dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %h %h %h %h %h %s", instruction_i, h_op, h_rd, h_f3, h_rs1, h_rs2, h_f7, nama) == 8) begin
      #1; n_cek++;
      if ({opcode_o, rd_o, funct3_o, rs1_o, rs2_o, funct7_o} !== {h_op, h_rd, h_f3, h_rs1, h_rs2, h_f7})
        gagal($sformatf("%s instr=%h dapat op=%h rd=%0d f3=%0d rs1=%0d rs2=%0d f7=%h harap op=%h rd=%0d f3=%0d rs1=%0d rs2=%0d f7=%h", nama,
                        instruction_i, opcode_o, rd_o, funct3_o, rs1_o, rs2_o, funct7_o, h_op, h_rd, h_f3, h_rs1, h_rs2, h_f7));
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus("RTL6-001");
  end
endmodule
