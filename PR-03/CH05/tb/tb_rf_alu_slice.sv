// RTL5-005 / mini-project Bab 5: operand dan hasil integrasi dibandingkan dengan model regfile + model ALU.
module tb_rf_alu_slice;
  `include "uji.svh"
  logic        clk_i = 1'b0, rf_we_i = 1'b0;
  logic [4:0]  rs1_addr_i = '0, rs2_addr_i = '0, rf_waddr_i = '0;
  logic [31:0] rf_wdata_i = '0, rs1_data_o, rs2_data_o, result_o;
  logic [3:0]  operation_i = '0;
  logic        zero_o, negative_o, carry_o, overflow_o, illegal_o;
  logic        we;
  logic [4:0]  wa, r1, r2;
  logic [31:0] wd, ha, hb, hr;
  logic [3:0]  op;
  logic [4:0]  hs;
  string       berkas, nama;
  int          fd;

  edurv32_rf_alu_slice dut (.*);
  always #5 clk_i = ~clk_i;

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%b %h %h %h %h %h %h %h %h %b %s", we, wa, wd, r1, r2, op, ha, hb, hr, hs, nama) == 11) begin
      @(negedge clk_i);
      rf_we_i = we; rf_waddr_i = wa; rf_wdata_i = wd; rs1_addr_i = r1; rs2_addr_i = r2; operation_i = op;
      #1;
      if (nama != "init") begin
        n_cek++;
        if ({rs1_data_o, rs2_data_o} !== {ha, hb})
          gagal($sformatf("%s operand: rs1=x%0d rs2=x%0d dapat a=%h b=%h harap a=%h b=%h", nama, r1, r2, rs1_data_o, rs2_data_o, ha, hb));
        if ({result_o, zero_o, negative_o, carry_o, overflow_o, illegal_o} !== {hr, hs})
          gagal($sformatf("%s hasil: op=%h a=%h b=%h dapat=%h zncvi=%b%b%b%b%b harap=%h %b", nama, op, ha, hb, result_o,
                          zero_o, negative_o, carry_o, overflow_o, illegal_o, hr, hs));
      end
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus("RTL5-005");
  end
endmodule
