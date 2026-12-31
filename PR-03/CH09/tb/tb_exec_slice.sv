// RTL9-004, RTL9-005, dan MP09-PROGRAM: slice eksekusi penuh. Kontrol, rute, PC, dan 31 register dibandingkan di setiap langkah.
// +hanya_state: rute dan kata kontrol tidak dinilai, hanya status, PC, dan register, supaya akibat arsitekturalnya yang terlihat.
// Dengan +rom=<hex> instruksi diambil dari memori program memakai PC milik RTL sendiri.
module tb_exec_slice;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b0;
  logic [31:0] instruction_i = 32'h13, pc_o, next_pc_o, imm_o, rs1_data_o, rs2_data_o, alu_a_o, alu_b_o, alu_result_o, wb_data_o;
  logic [2:0]  imm_kind_o;
  logic [3:0]  alu_operation_o;
  logic [1:0]  alu_a_sel_o, wb_sel_o;
  logic        alu_b_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o, branch_taken_o, redirect_o, target_misaligned_o, commit_o;
  logic [31:0] acuan [0:31];
  logic [31:0] ins, h_pc, h_imm, h1, h2, ha, hb, hr, hw, h_next;
  logic [18:0] kata, hk;
  logic [5:0]  h;
  string       berkas, id, nama;
  int          fd;
  function automatic logic beda(input logic [31:0] dapat, harap);     // harapan x = register belum diisi, tidak dinilai
    return !$isunknown(harap) && (dapat !== harap);
  endfunction
  logic [31:0] rom [0:255];
  logic        pakai_rom = 1'b0;
  string       csv;
  int          fc = 0;
  edurv32_exec_slice dut (.*);
`ifdef VERILATOR
  sva_exec a (.*);
`endif
  always #5 clk_i = ~clk_i;
  assign kata = {imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o};
  initial begin
    mulai();
    for (int i = 0; i < 32; i++) acuan[i] = 'x;
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id)) gagal("plusarg vec atau id tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    if ($value$plusargs("rom=%s", berkas)) begin $readmemh(berkas, rom, 0, 25); pakai_rom = 1'b1; end
    if ($value$plusargs("csv=%s", csv)) begin fc = $fopen(csv, "w"); $fdisplay(fc, "langkah,instruksi,pc,kata,supported,deferred,illegal,imm,rs1,rs2,A,B,alu,writeback,rd,tulis,taken,redirect,misaligned,commit,next_pc"); end
    repeat (2) @(posedge clk_i);
    #1 rst_ni = 1'b1;
    while ($fscanf(fd, "%h %h %h %h %h %h %h %h %h %h %h %b %s", ins, h_pc, hk, h_imm, h1, h2, ha, hb, hr, hw, h_next, h, nama) == 13) begin
      instruction_i = pakai_rom ? rom[pc_o[9:2]] : ins;
      @(negedge clk_i);
      #2 n_cek++;
      if (pc_o !== h_pc || instruction_i !== ins) gagal($sformatf("%s PC: langkah %0d dapat pc=%h instr=%h harap pc=%h instr=%h", nama, n_cek, pc_o, instruction_i, h_pc, ins));
      if (imm_o !== h_imm) gagal($sformatf("%s immediate: instr=%h jenis=%0d dapat=%h harap=%h", nama, ins, imm_kind_o, imm_o, h_imm));
      if (kata !== hk && (!$test$plusargs("hanya_state") || kata[2:0] !== hk[2:0])) gagal($sformatf("%s kontrol: instr=%h dapat imm=%0d op=%h A=%0d B=%b WB=%0d we=%b br/jal/jalr=%b%b%b sup/def/ill=%b%b%b harap imm=%0d op=%h A=%0d B=%b WB=%0d we=%b br/jal/jalr=%b sup/def/ill=%b", nama, ins,
                                       imm_kind_o, alu_operation_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, is_branch_o, is_jal_o, is_jalr_o, supported_o, deferred_o, illegal_o,
                                       hk[18:16], hk[15:12], hk[11:10], hk[9], hk[8:7], hk[6], hk[5:3], hk[2:0]));
      if (nama != "init" && !$test$plusargs("hanya_state")) begin
        if (beda(rs1_data_o, h1) || beda(rs2_data_o, h2)) gagal($sformatf("%s operand: instr=%h dapat rs1=%h rs2=%h harap %h %h", nama, ins, rs1_data_o, rs2_data_o, h1, h2));
        if (beda(alu_a_o, ha) || beda(alu_b_o, hb) || beda(alu_result_o, hr)) gagal($sformatf("%s rute ALU: instr=%h dapat A=%h B=%h hasil=%h harap A=%h B=%h hasil=%h", nama, ins, alu_a_o, alu_b_o, alu_result_o, ha, hb, hr));
        if (beda(wb_data_o, hw)) gagal($sformatf("%s writeback: instr=%h dapat=%h harap=%h", nama, ins, wb_data_o, hw));
      end
      if ({next_pc_o, branch_taken_o, redirect_o, target_misaligned_o, commit_o} !== {h_next, h[5:3], h[1]})
        gagal($sformatf("%s next PC: pc=%h instr=%h dapat next=%h taken=%b redirect=%b misaligned=%b commit=%b harap next=%h %b commit=%b", nama, pc_o, ins, next_pc_o, branch_taken_o, redirect_o, target_misaligned_o, commit_o, h_next, h[5:3], h[1]));
      if (nama != "init" && nama != "acak") begin
        $display("JEJAK %-28s pc=%h instr=%h sup/def/ill=%b%b%b rs1=%h rs2=%h wb=%h rd=x%0d tulis=%b next=%h commit=%b", nama, pc_o, ins, supported_o, deferred_o, illegal_o, rs1_data_o, rs2_data_o, wb_data_o, ins[11:7], h[0], next_pc_o, commit_o);
        if (fc != 0) $fdisplay(fc, "%0d,\"%s\",%h,%h,%b,%b,%b,%h,%h,%h,%h,%h,%h,%h,%0d,%b,%b,%b,%b,%b,%h", n_cek, nama, pc_o, ins, supported_o, deferred_o, illegal_o, imm_o, rs1_data_o, rs2_data_o, alu_a_o, alu_b_o, alu_result_o,
                               wb_data_o, ins[11:7], h[0], branch_taken_o, redirect_o, target_misaligned_o, commit_o, next_pc_o);
      end
      @(posedge clk_i);
      if (h[0]) acuan[ins[11:7]] = hw;
      #1 for (int i = 1; i < 32; i++)
        if (dut.u_inti.u_dp.u_rf.regs_q[i] !== acuan[i]) gagal($sformatf("%s state sesudah tepi: instr=%h x%0d=%h harap=%h", nama, ins, i, dut.u_inti.u_dp.u_rf.regs_q[i], acuan[i]));
      if (pc_o !== (h[1] ? h_next : h_pc)) gagal($sformatf("%s PC sesudah tepi: instr=%h dapat=%h harap=%h", nama, ins, pc_o, h[1] ? h_next : h_pc));
    end
    if (n_cek < (pakai_rom ? 25 : 300)) gagal("vektor terlalu sedikit");
    lulus(id);
  end
endmodule
