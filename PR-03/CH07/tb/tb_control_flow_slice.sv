// RTL7-004 dan RTL7-005: satu kata instruksi per siklus. Dibandingkan sebelum tepi (semua sinyal) dan sesudah tepi (PC).
module tb_control_flow_slice;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b0, rf_we_i = 1'b0;
  logic [31:0] instruction_i = 32'h0000_006F, rf_wdata_i = '0, pc_o, rs1_data_o, rs2_data_o, imm_o, next_pc_o, link_o;
  logic [4:0]  rf_waddr_i = '0, rs1_o, rs2_o;
  logic        branch_taken_o, redirect_o, target_misaligned_o, illegal_o, pc_commit_o, we;
  logic [4:0]  wa, h_s1, h_s2, h;
  logic [31:0] wd, ins, h_pc, ha, hb, h_imm, h_next, h_link;
  string       berkas, id, nama;
  int          fd;
  edurv32_control_flow_slice dut (.*);
  always #5 clk_i = ~clk_i;
  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id)) gagal("plusarg vec atau id tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    repeat (2) @(negedge clk_i);
    rst_ni = 1'b1;
    while ($fscanf(fd, "%b %h %h %h %h %h %h %h %h %h %h %h %b %s", we, wa, wd, ins, h_pc, h_s1, h_s2, ha, hb, h_imm, h_next, h_link, h, nama) == 14) begin
      rf_we_i = we; rf_waddr_i = wa; rf_wdata_i = wd; instruction_i = ins;
      #3;
      n_cek++;
      if (pc_o !== h_pc) gagal($sformatf("%s PC: langkah %0d instr=%h dapat pc=%h harap pc=%h", nama, n_cek, ins, pc_o, h_pc));
      if (nama != "init") begin
        if ({rs1_o, rs2_o, imm_o} !== {h_s1, h_s2, h_imm}) gagal($sformatf("%s decode: instr=%h dapat rs1=%0d rs2=%0d imm=%h harap %0d %0d %h", nama, ins, rs1_o, rs2_o, imm_o, h_s1, h_s2, h_imm));
        if ({rs1_data_o, rs2_data_o} !== {ha, hb}) gagal($sformatf("%s operand: instr=%h dapat a=%h b=%h harap a=%h b=%h", nama, ins, rs1_data_o, rs2_data_o, ha, hb));
        if ({next_pc_o, link_o, branch_taken_o, redirect_o, target_misaligned_o, illegal_o, pc_commit_o} !== {h_next, h_link, h})
          gagal($sformatf("%s alur: pc=%h instr=%h a=%h b=%h imm=%h dapat next=%h link=%h status=%b%b%b%b%b harap next=%h link=%h status=%b", nama, pc_o, ins, rs1_data_o, rs2_data_o, imm_o,
                          next_pc_o, link_o, branch_taken_o, redirect_o, target_misaligned_o, illegal_o, pc_commit_o, h_next, h_link, h));
        if (nama != "acak") $display("JEJAK %-20s pc=%h instr=%h a=%h b=%h imm=%h diambil=%b redirect=%b misaligned=%b ilegal=%b next=%h link=%h commit=%b", nama, pc_o, ins,
                                     rs1_data_o, rs2_data_o, imm_o, branch_taken_o, redirect_o, target_misaligned_o, illegal_o, next_pc_o, link_o, pc_commit_o);
      end
      @(posedge clk_i);
      #1 if (pc_o !== (h[0] ? h_next : h_pc)) gagal($sformatf("%s sesudah tepi: dapat pc=%h harap pc=%h", nama, pc_o, h[0] ? h_next : h_pc));
      @(negedge clk_i);
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus(id);
  end
endmodule
