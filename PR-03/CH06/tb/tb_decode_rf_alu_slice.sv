// RTL6-005 / mini-project Bab 6: jejak kata mesin sampai hasil ALU, harapan dari rantai model Python Bab 4, 5, 6.
module tb_decode_rf_alu_slice;
  `include "uji.svh"
  logic        clk_i = 1'b0, rf_we_i = 1'b0;
  logic [31:0] instruction_i = '0, rf_wdata_i = '0, rs1_data_o, rs2_data_o, result_o;
  logic [4:0]  rf_waddr_i = '0, rd_o, rs1_o, rs2_o;
  logic [3:0]  alu_operation_o;
  logic        operand_b_is_imm_o, decode_valid_o, decode_illegal_o, rtype_valid_o;
  logic        zero_o, negative_o, carry_o, overflow_o, alu_illegal_o;
  logic        we;
  logic [4:0]  wa, h_rd, h_s;
  logic [31:0] wd, ins, ha, hb, hr;
  logic [3:0]  h_op, h_k;
  string       berkas, nama;
  int          fd;
  edurv32_decode_rf_alu_slice dut (.*);
  always #5 clk_i = ~clk_i;
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%b %h %h %h %h %h %b %h %h %h %b %s", we, wa, wd, ins, h_rd, h_op, h_k, ha, hb, hr, h_s, nama) == 12) begin
      @(negedge clk_i);
      rf_we_i = we; rf_waddr_i = wa; rf_wdata_i = wd; instruction_i = ins;
      #1;
      if (nama != "init") begin
        n_cek++;
        if ({rd_o, alu_operation_o, operand_b_is_imm_o, decode_valid_o, decode_illegal_o, rtype_valid_o} !== {h_rd, h_op, h_k})
          gagal($sformatf("%s decode: instr=%h dapat rd=%0d op=%h imm/v/i/r=%b%b%b%b harap rd=%0d op=%h %b", nama, ins, rd_o, alu_operation_o,
                          operand_b_is_imm_o, decode_valid_o, decode_illegal_o, rtype_valid_o, h_rd, h_op, h_k));
        if ({rs1_data_o, rs2_data_o} !== {ha, hb})
          gagal($sformatf("%s operand: instr=%h dapat a=%h b=%h harap a=%h b=%h", nama, ins, rs1_data_o, rs2_data_o, ha, hb));
        if ({result_o, zero_o, negative_o, carry_o, overflow_o, alu_illegal_o} !== {hr, h_s})
          gagal($sformatf("%s hasil: instr=%h op=%h a=%h b=%h dapat=%h harap=%h", nama, ins, alu_operation_o, rs1_data_o, rs2_data_o, result_o, hr));
        if (nama != "acak")
          $display("JEJAK %-14s %h rd=x%0d rs1=x%0d rs2=x%0d op=%h r-valid=%b ilegal=%b a=%h b=%h hasil=%h (harap %h)", nama, ins, rd_o, rs1_o, rs2_o,
                   alu_operation_o, rtype_valid_o, decode_illegal_o, rs1_data_o, rs2_data_o, result_o, hr);
      end
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus("RTL6-005");
  end
endmodule
