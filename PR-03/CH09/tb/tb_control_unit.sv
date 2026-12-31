// RTL9-001: semua opcode x funct3 x hasil decode aritmetika, dibandingkan dengan oracle tabel kontrol_model.py.
module tb_control_unit;
  `include "uji.svh"
  logic [6:0]  opcode_i = '0;
  logic [2:0]  funct3_i = '0, imm_kind_o;
  logic [3:0]  alu_dec_operation_i = '0, alu_operation_o;
  logic        alu_dec_valid_i = 0, alu_dec_illegal_i = 0, alu_b_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o;
  logic [1:0]  alu_a_sel_o, wb_sel_o, vi;
  logic [18:0] kata, h;
  string       berkas, csv, nama;
  int          fd, fc = 0;
  edurv32_control_unit dut (.*);
  assign kata = {imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o};
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "kelas,opcode,funct3,dec_op,dec_valid,dec_illegal,imm_kind,alu_op,a_sel,b_sel,wb_sel,rf_we,branch,jal,jalr,supported,deferred,illegal,sama"); end
    while ($fscanf(fd, "%h %h %h %b %h %s", opcode_i, funct3_i, alu_dec_operation_i, vi, h, nama) == 6) begin
      {alu_dec_valid_i, alu_dec_illegal_i} = vi;
      #5 n_cek++;
      if (fc != 0 && nama != "tidak-dikenal" && alu_dec_operation_i == 4'h1 && vi == 2'b10)
        $fdisplay(fc, "%s,%b,%b,%h,%b,%b,%0d,%h,%0d,%b,%0d,%b,%b,%b,%b,%b,%b,%b,%b", nama, opcode_i, funct3_i, alu_dec_operation_i, vi[1], vi[0], imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o,
                  rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o, kata === h);
      if (kata !== h) gagal($sformatf("%s opcode=%b f3=%b dec=%h/%b dapat imm=%0d op=%h A=%0d B=%b WB=%0d we=%b br/jal/jalr=%b%b%b sup/def/ill=%b%b%b harap %b", nama, opcode_i, funct3_i, alu_dec_operation_i, vi,
                                      imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o, h));
      #5;
    end
    if (n_cek != 16384) gagal("matriks tidak habis");
    lulus("RTL9-001");
  end
endmodule
