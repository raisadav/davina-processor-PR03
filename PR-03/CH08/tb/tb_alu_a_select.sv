// RTL8-001: tiap kode selector, termasuk yang ilegal, dengan nilai sumber yang saling berbeda.
module tb_alu_a_select;
  `include "uji.svh"
  logic [31:0] rs1_data_i = '0, pc_i = '0, alu_a_o, x, y, z, h;
  logic [1:0]  alu_a_sel_i = '0;
  logic [3:0]  s;
  logic        illegal_o, hi;
  string       berkas;
  int          fd;
  edurv32_alu_a_select dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %h %h %h %b", x, y, z, s, h, hi) == 6) begin
      rs1_data_i = x; pc_i = y; alu_a_sel_i = s[1:0];
      #5 n_cek++;
      if ({alu_a_o, illegal_o} !== {h, hi}) gagal($sformatf("sel=%b sumber0=%h sumber1=%h sumber2=%h dapat=%h illegal=%b harap=%h %b", alu_a_sel_i, x, y, z, alu_a_o, illegal_o, h, hi));
      a_ilegal : assert (illegal_o === (alu_a_sel_i >= 2'd2) && (!illegal_o || alu_a_o === 32'b0))
        else begin $display("FAIL t=%0t invariant ilegal: sel=%b keluaran=%h illegal=%b", $time, alu_a_sel_i, alu_a_o, illegal_o); $fatal(1, "a_ilegal"); end
      #5;
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus("RTL8-001");
  end
endmodule
