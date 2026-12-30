// RTL6-003/004: matriks opcode x funct3 x funct7 habis (2^17 kombinasi) terhadap oracle tabel.
// +opc=33 membatasi pemeriksaan ke OP, +opc=13 ke OP-IMM; tanpa +opc semuanya diperiksa.
module tb_alu_decode;
  `include "uji.svh"
  logic [6:0]  opcode_i, funct7_i, opc;
  logic [2:0]  funct3_i;
  logic [3:0]  alu_operation_o, h_op;
  logic        operand_b_is_imm_o, valid_o, illegal_o, h_imm, h_v, h_i, saring;
  int          sah = 0, ilegal = 0, lain = 0;
  string       berkas, id, csv;
  int          fd, fc = 0;
  edurv32_alu_decode dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id)) gagal("plusarg vec/id tidak ada");
    saring = $value$plusargs("opc=%h", opc);
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("csv=%s", csv)) begin
      fc = $fopen(csv, "w");
      $fdisplay(fc, "funct3,funct7,harap_op,rtl_op,harap_sah,rtl_sah,harap_ilegal,rtl_ilegal,beda");
    end
    while ($fscanf(fd, "%h %h %h %h %b %b %b", opcode_i, funct3_i, funct7_i, h_op, h_imm, h_v, h_i) == 7) begin
      if (!saring || opcode_i == opc || (opcode_i != 7'h33 && opcode_i != 7'h13 && funct7_i == 7'h00)) begin
        #1; n_cek++;
        if (fc != 0 && opcode_i == opc)
          $fdisplay(fc, "%b,%b,%h,%h,%b,%b,%b,%b,%0d", funct3_i, funct7_i, h_op, alu_operation_o, h_v, valid_o, h_i, illegal_o,
                    {alu_operation_o, operand_b_is_imm_o, valid_o, illegal_o} !== {h_op, h_imm, h_v, h_i});
        sah += int'(h_v); ilegal += int'(h_i); lain += int'(!h_v && !h_i);
        if ({alu_operation_o, operand_b_is_imm_o, valid_o, illegal_o} !== {h_op, h_imm, h_v, h_i})
          gagal($sformatf("opcode=%b f3=%b f7=%b dapat op=%h imm=%b v=%b i=%b harap op=%h imm=%b v=%b i=%b", opcode_i, funct3_i, funct7_i,
                          alu_operation_o, operand_b_is_imm_o, valid_o, illegal_o, h_op, h_imm, h_v, h_i));
      end
    end
    $display("CAKUPAN sah=%0d ilegal=%0d bukan aritmetika=%0d", sah, ilegal, lain);
    if (sah < 10 || ilegal < 100 || lain < 100) gagal("cakupan kelas kurang");
    lulus(id);
  end
endmodule
