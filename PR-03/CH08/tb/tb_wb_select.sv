// RTL8-003: tiap kode selector, termasuk yang ilegal, dengan nilai sumber yang saling berbeda.
module tb_wb_select;
  `include "uji.svh"
  logic [31:0] alu_result_i = '0, pc_i = '0, imm_i = '0, wb_data_o, x, y, z, h;
  logic [1:0]  wb_sel_i = '0;
  logic [3:0]  s;
  logic        illegal_o, hi;
  string       berkas;
  int          fd;
  edurv32_wb_select dut (.*);
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%h %h %h %h %h %b", x, y, z, s, h, hi) == 6) begin
      alu_result_i = x; pc_i = y; wb_sel_i = s[1:0]; imm_i = z;
      #5 n_cek++;
      if ({wb_data_o, illegal_o} !== {h, hi}) gagal($sformatf("sel=%b sumber0=%h sumber1=%h sumber2=%h dapat=%h illegal=%b harap=%h %b", wb_sel_i, x, y, z, wb_data_o, illegal_o, h, hi));
      a_ilegal : assert (illegal_o === (wb_sel_i >= 2'd3) && (!illegal_o || wb_data_o === 32'b0))
        else begin $display("FAIL t=%0t invariant ilegal: sel=%b keluaran=%h illegal=%b", $time, wb_sel_i, wb_data_o, illegal_o); $fatal(1, "a_ilegal"); end
      #5;
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus("RTL8-003");
  end
endmodule
