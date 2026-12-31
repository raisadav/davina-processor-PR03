// RTL8-004 dan RTL8-005: testbench bertindak sebagai unit kontrol sementara.
// Stimulus diberi sesudah tepi naik; semua titik rute diperiksa sesudah tepi TURUN, jadi tulis yang terlalu dini terlihat.
// Sesudah tepi naik berikutnya 31 register dibandingkan dengan salinan acuan.
module tb_single_cycle_datapath;
  `include "uji.svh"
  logic        clk_i = 1'b0, alu_b_sel_i = 1'b0, rf_we_i = 1'b0;
  logic [31:0] pc_i = '0, imm_i = '0, rs1_data_o, rs2_data_o, alu_a_o, alu_b_o, alu_result_o, wb_data_o;
  logic [4:0]  rs1_addr_i = '0, rs2_addr_i = '0, rd_addr_i = '0;
  logic [3:0]  alu_operation_i = '0;
  logic [1:0]  alu_a_sel_i = '0, wb_sel_i = '0;
  logic        alu_zero_o, alu_negative_o, alu_carry_o, alu_overflow_o, illegal_o;
  logic [31:0] acuan [0:31];
  logic [4:0]  s1, s2, d;
  logic [31:0] p, im, h1, h2, ha, hb, hr, hw;
  logic [3:0]  op, sa, sw;
  logic        sb, we;
  logic [5:0]  h;
  string       berkas, id, nama;
  int          fd;
  edurv32_single_cycle_datapath dut (.*);
`ifdef VERILATOR
  sva_datapath a (.*);
`endif
  always #5 clk_i = ~clk_i;
  initial begin
    mulai();
    for (int i = 0; i < 32; i++) acuan[i] = 'x;
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id)) gagal("plusarg vec atau id tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    @(posedge clk_i);
    while ($fscanf(fd, "%h %h %h %h %h %h %h %b %h %b %h %h %h %h %h %h %b %s", s1, s2, d, p, im, op, sa, sb, sw, we, h1, h2, ha, hb, hr, hw, h, nama) == 18) begin
      #1 rs1_addr_i = s1; rs2_addr_i = s2; rd_addr_i = d; pc_i = p; imm_i = im; alu_operation_i = op; alu_a_sel_i = sa[1:0]; alu_b_sel_i = sb; wb_sel_i = sw[1:0]; rf_we_i = we;
      @(negedge clk_i);
      #2 n_cek++;
      if ({rs1_data_o, rs2_data_o} !== {h1, h2}) gagal($sformatf("%s operand sebelum tepi: x%0d=%h x%0d=%h harap %h %h", nama, s1, rs1_data_o, s2, rs2_data_o, h1, h2));
      if (alu_a_o !== ha) gagal($sformatf("%s rute ALU-A: sel=%0d rs1=%h pc=%h dapat=%h harap=%h", nama, sa, h1, p, alu_a_o, ha));
      if (alu_b_o !== hb) gagal($sformatf("%s rute ALU-B: sel=%0d rs2=%h imm=%h dapat=%h harap=%h", nama, sb, h2, im, alu_b_o, hb));
      if ({alu_result_o, alu_zero_o, alu_negative_o, alu_carry_o, alu_overflow_o} !== {hr, h[5:2]}) gagal($sformatf("%s hasil ALU: op=%h a=%h b=%h dapat=%h harap=%h", nama, op, ha, hb, alu_result_o, hr));
      if (wb_data_o !== hw) gagal($sformatf("%s rute writeback: sel=%0d alu=%h pc=%h imm=%h dapat=%h harap=%h", nama, sw, hr, p, im, wb_data_o, hw));
      if (illegal_o !== h[1]) gagal($sformatf("%s status ilegal: a_sel=%0d wb_sel=%0d op=%h dapat=%b harap=%b", nama, sa, sw, op, illegal_o, h[1]));
      if (nama != "init" && nama != "acak" && nama != "silang")
        $display("JEJAK %-22s rs1=x%0d rs2=x%0d rd=x%0d A=%h B=%h alu=%h wb=%h ilegal=%b commit=%b", nama, s1, s2, d, alu_a_o, alu_b_o, alu_result_o, wb_data_o, illegal_o, h[0]);
      @(posedge clk_i);
      if (h[0]) acuan[d] = hw;
      #1 for (int i = 1; i < 32; i++)
        if (dut.u_rf.regs_q[i] !== acuan[i]) gagal($sformatf("%s state sesudah tepi: x%0d=%h harap=%h (rd=x%0d we=%b ilegal=%b)", nama, i, dut.u_rf.regs_q[i], acuan[i], d, we, h[1]));
    end
    if (n_cek < 100) gagal("vektor terlalu sedikit");
    lulus(id);
  end
endmodule
