// RTL14-002: instruksi dan isi register berganti setiap siklus. ID/EX harus menjadi potret satu instruksi, walau ID sudah mengerjakan yang berikutnya.
module tb_pl_front;
  import edurv32_pipe_pkg::*;
  `include "uji.svh"
  logic clk_i = 1'b0, rst_ni = 1'b0, en_i = 1'b0, if_valid_i = 1'b0, if_id_valid_o, id_ex_valid_o, h_v1, h_v2, h_we, h_ld, h_st, h_ill;
  logic [31:0] if_pc_i = '0, if_insn_i = '0, rs1_data_i = '0, rs2_data_i = '0, h_pc1, h_in1, h_pc2, h_in2, h_r1, h_r2, h_imm, d_pc, d_insn, d_r1, d_r2, d_imm;
  logic [4:0]  rs1_addr_o, rs2_addr_o, h_rd, d_rd;
  logic [3:0]  h_op;
  if_id_t if_id_o;
  id_ex_t id_ex_o;
  string  berkas;
  int     fd;
  edurv32_pl_front dut (.*);
  always #5 clk_i = ~clk_i;
  assign d_pc = id_ex_o.pc; assign d_insn = id_ex_o.insn; assign d_r1 = id_ex_o.rs1_data; assign d_r2 = id_ex_o.rs2_data; assign d_imm = id_ex_o.imm; assign d_rd = id_ex_o.rd;

  task automatic beda(input string n, input logic [31:0] harap, dapat);
    if (dapat !== harap) gagal($sformatf("%s token pc=%h insn=%h harap=%h dapat=%h", n, h_pc2, h_in2, harap, dapat));
  endtask

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    repeat (2) @(posedge clk_i);
    #1 if (if_id_valid_o || id_ex_valid_o) gagal("valid tidak kosong saat reset");
    rst_ni = 1'b1;
    while ($fscanf(fd, "%1b%1b %h %h %h %h %b %h %h %b %h %h %h %h %h %h %h %1b%1b%1b%1b", en_i, if_valid_i, if_pc_i, if_insn_i, rs1_data_i, rs2_data_i, h_v1, h_pc1, h_in1, h_v2, h_pc2, h_in2, h_r1, h_r2, h_imm, h_rd, h_op, h_we, h_ld, h_st, h_ill) == 21) begin
      #2;
      if (if_id_valid_o && (rs1_addr_o !== if_id_o.insn[19:15] || rs2_addr_o !== if_id_o.insn[24:20])) gagal("alamat register tidak berasal dari instruksi di ID");
      @(posedge clk_i);
      #1 n_cek++;
      if (if_id_valid_o !== h_v1 || id_ex_valid_o !== h_v2) gagal($sformatf("valid: IF/ID=%b ID/EX=%b harap %b %b", if_id_valid_o, id_ex_valid_o, h_v1, h_v2));
      if (h_v1 && (if_id_o.pc !== h_pc1 || if_id_o.insn !== h_in1)) gagal($sformatf("IF/ID harap pc=%h insn=%h dapat pc=%h insn=%h", h_pc1, h_in1, if_id_o.pc, if_id_o.insn));
      if (h_v2) begin
        beda("ID/EX pc", h_pc2, d_pc); beda("ID/EX insn", h_in2, d_insn); beda("ID/EX rs1", h_r1, d_r1); beda("ID/EX rs2", h_r2, d_r2); beda("ID/EX imm", h_imm, d_imm); beda("ID/EX rd", 32'(h_rd), 32'(d_rd));
        beda("ID/EX alu_op", 32'(h_op), 32'(id_ex_o.alu_op)); beda("ID/EX niat rf_we", 32'(h_we), 32'(id_ex_o.rf_we)); beda("ID/EX is_load", 32'(h_ld), 32'(id_ex_o.is_load)); beda("ID/EX is_store", 32'(h_st), 32'(id_ex_o.is_store)); beda("ID/EX illegal", 32'(h_ill), 32'(id_ex_o.illegal));
      end
    end
    if (n_cek < 900) gagal("vektor terpotong");
    lulus("RTL14-002");
  end
endmodule
