// RTL9-003: instruksi menggerakkan datapath Bab 8; PC diberi testbench. Harapan dari inti_model.py.
module tb_control_datapath;
  `include "uji.svh"
  logic        clk_i = 1'b0, commit_i = 1'b1;
  logic [31:0] instruction_i = 32'h13, pc_i = '0, imm_o, rs1_data_o, rs2_data_o, alu_a_o, alu_b_o, alu_result_o, wb_data_o;
  logic [2:0]  imm_kind_o, funct3_o;
  logic [3:0]  alu_operation_o;
  logic [1:0]  alu_a_sel_o, wb_sel_o;
  logic        alu_b_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o;
  logic [31:0] acuan [0:31];
  logic [31:0] ins, h_pc, h_imm, h1, h2, ha, hb, hr, hw, h_next;
  logic [18:0] kata, hk;
  logic [5:0]  h;
  string       berkas, id, nama;
  int          fd;
  function automatic logic beda(input logic [31:0] dapat, harap);     // harapan x = register belum diisi, tidak dinilai
    return !$isunknown(harap) && (dapat !== harap);
  endfunction
  edurv32_control_datapath_slice dut (.*);
  always #5 clk_i = ~clk_i;
  assign kata = {imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o};
  initial begin
    mulai();
    for (int i = 0; i < 32; i++) acuan[i] = 'x;
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id)) gagal("plusarg vec atau id tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    @(posedge clk_i);
    #1;
    while ($fscanf(fd, "%h %h %h %h %h %h %h %h %h %h %h %b %s", ins, h_pc, hk, h_imm, h1, h2, ha, hb, hr, hw, h_next, h, nama) == 13) begin
      instruction_i = ins; pc_i = h_pc;
      @(negedge clk_i);
      #2 n_cek++;
      if (imm_o !== h_imm) gagal($sformatf("%s immediate: instr=%h jenis=%0d dapat=%h harap=%h", nama, ins, imm_kind_o, imm_o, h_imm));
      if (kata !== hk && (!$test$plusargs("hanya_state") || kata[2:0] !== hk[2:0])) gagal($sformatf("%s kontrol: instr=%h dapat imm=%0d op=%h A=%0d B=%b WB=%0d we=%b br/jal/jalr=%b%b%b sup/def/ill=%b%b%b harap imm=%0d op=%h A=%0d B=%b WB=%0d we=%b br/jal/jalr=%b sup/def/ill=%b", nama, ins,
                                       imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o,
                                       hk[18:16], hk[15:12], hk[11:10], hk[9], hk[8:7], hk[6], hk[5:3], hk[2:0]));
      if (nama != "init" && !$test$plusargs("hanya_state")) begin
        if (beda(rs1_data_o, h1) || beda(rs2_data_o, h2)) gagal($sformatf("%s operand: instr=%h dapat rs1=%h rs2=%h harap %h %h", nama, ins, rs1_data_o, rs2_data_o, h1, h2));
        if (beda(alu_a_o, ha) || beda(alu_b_o, hb) || beda(alu_result_o, hr)) gagal($sformatf("%s rute ALU: instr=%h dapat A=%h B=%h hasil=%h harap A=%h B=%h hasil=%h", nama, ins, alu_a_o, alu_b_o, alu_result_o, ha, hb, hr));
        if (beda(wb_data_o, hw)) gagal($sformatf("%s writeback: instr=%h dapat=%h harap=%h", nama, ins, wb_data_o, hw));
      end
      if (nama != "init" && nama != "acak")
        $display("JEJAK %-20s pc=%h instr=%h sup/def/ill=%b%b%b A=%h B=%h alu=%h wb=%h rd=x%0d tulis=%b", nama, pc_i, ins, supported_o, deferred_o, illegal_o, alu_a_o, alu_b_o, alu_result_o, wb_data_o, ins[11:7], h[0]);
      @(posedge clk_i);
      if (h[0]) acuan[ins[11:7]] = hw;
      #1 for (int i = 1; i < 32; i++)
        if (dut.u_dp.u_rf.regs_q[i] !== acuan[i]) gagal($sformatf("%s state sesudah tepi: instr=%h x%0d=%h harap=%h", nama, ins, i, dut.u_dp.u_rf.regs_q[i], acuan[i]));
    end
    if (n_cek < 500) gagal("vektor terlalu sedikit");
    lulus(id);
  end
endmodule
