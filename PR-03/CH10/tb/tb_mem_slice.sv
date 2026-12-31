// RTL10-005 dan MP10-PROGRAM: slice Bab 4-10 dengan memori pengajaran 16 KiB (baca kombinasional, tulis pada tepi naik).
// Setiap langkah: PC, kata kontrol Bab 9 (harus tetap seperti sebelum Bab 10), port memori, commit, 31 register, word memori yang disentuh.
// Di akhir: seluruh 4096 word memori dibandingkan dengan citra akhir dari oracle.
// +hanya_state: kata kontrol, operand, dan rute tidak dinilai, supaya akibat pada port dan state yang terlihat.
module tb_mem_slice;
  `include "uji.svh"
  logic        clk_i = 1'b0, rst_ni = 1'b0, pakai_rom = 1'b0, rinci;
  logic [31:0] instruction_i = 32'h13, mem_rdata_i, mem_addr_o, mem_wdata_o, pc_o, next_pc_o, imm_o, rs1_data_o, rs2_data_o, alu_a_o, alu_b_o, alu_result_o, load_data_o, wb_data_o;
  logic        mem_read_o, mem_write_o, is_load_o, is_store_o, load_commit_o, rf_we_o, supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o, branch_taken_o, redirect_o, commit_o;
  logic [3:0]  mem_wstrb_o, h_strb;
  logic [1:0]  wb_sel_o, size_o;
  logic [31:0] mem [0:4095], akhir [0:4095], rom [0:255], acuan [0:31];
  logic [31:0] ins, h_pc, h_imm, h1, h2, ha, hb, hr, hw, h_next, h_addr, h_wdata, h_word;
  logic [18:0] kata, hk;
  logic [4:0]  h;
  logic [5:0]  hs;
  string       berkas, id, nama, awalan;
  int          fd, fc = 0;

  edurv32_mem_slice dut (.*);
`ifdef VERILATOR
  sva_mem a (.rd_i(ins[11:7]), .*);
`endif
  always #5 clk_i = ~clk_i;

  // ---- memori pengajaran, tanpa wait state ----
  assign mem_rdata_i = mem[mem_addr_o[13:2]];
  always @(posedge clk_i)
    if (mem_write_o) for (int i = 0; i < 4; i++) if (mem_wstrb_o[i]) mem[mem_addr_o[13:2]][8*i +: 8] <= mem_wdata_o[8*i +: 8];

  assign kata = {dut.imm_kind, dut.alu_operation, dut.alu_a_sel, dut.alu_b_sel, dut.wb_sel, dut.ctl_we, dut.is_branch, dut.is_jal, dut.is_jalr, dut.ctl_sup, dut.ctl_def, dut.ctl_ilegal};

  function automatic logic beda(input logic [31:0] dapat, harap);     // harapan x = register belum diisi, tidak dinilai
    return !$isunknown(harap) && (dapat !== harap);
  endfunction

  initial begin
    mulai();
    for (int i = 0; i < 32; i++) acuan[i] = 'x;
    if (!$value$plusargs("vec=%s", berkas) || !$value$plusargs("id=%s", id) || !$value$plusargs("data=%s", awalan)) gagal("plusarg vec, id, atau data tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    $readmemh({awalan, "_awal.hex"}, mem);
    $readmemh({awalan, "_akhir.hex"}, akhir);
    if ($test$plusargs("rom")) begin $readmemh({awalan, "_rom.hex"}, rom, 0, 24); pakai_rom = 1'b1; end
    if ($value$plusargs("csv=%s", berkas)) begin
      fc = $fopen(berkas, "w");
      $fdisplay(fc, "langkah,instruksi,pc,kata,imm,EA_atau_alu,status_sup_def_ill,misaligned,baca,tulis_mem,mem_addr,wdata,wstrb,rdata,load_data,writeback,rd,tulis_rf,commit,next_pc");
    end
    rinci = !$test$plusargs("hanya_state");
    repeat (2) @(posedge clk_i);
    #1 rst_ni = 1'b1;
    while ($fscanf(fd, "%h %h %h %h %h %h %h %h %h %h %h %b %b %h %h %b %h %s", ins, h_pc, hk, h_imm, h1, h2, ha, hb, hr, hw, h_next, h, hs, h_addr, h_wdata, h_strb, h_word, nama) == 18) begin
      instruction_i = pakai_rom ? rom[pc_o[9:2]] : ins;
      @(negedge clk_i);
      #2 n_cek++;
      if (pc_o !== h_pc || instruction_i !== ins) gagal($sformatf("%s PC: langkah %0d dapat pc=%h instr=%h harap pc=%h instr=%h", nama, n_cek, pc_o, instruction_i, h_pc, ins));
      if (wb_sel_o === 2'd3) gagal($sformatf("%s kode writeback 3 dipakai: instr=%h", nama, ins));
      if (rinci && kata !== hk) gagal($sformatf("%s kontrol Bab 9 berubah: instr=%h dapat=%b harap=%b", nama, ins, kata, hk));
      if ({supported_o, deferred_o, illegal_o, access_misaligned_o} !== hs[5:2]) gagal($sformatf("%s status: instr=%h EA=%h dapat sup/def/ill/mis=%b%b%b%b harap=%b", nama, ins, alu_result_o, supported_o, deferred_o, illegal_o, access_misaligned_o, hs[5:2]));
      if (rinci && nama != "init") begin
        if (beda(rs1_data_o, h1) || beda(rs2_data_o, h2) || imm_o !== h_imm) gagal($sformatf("%s operand: instr=%h dapat rs1=%h rs2=%h imm=%h harap %h %h %h", nama, ins, rs1_data_o, rs2_data_o, imm_o, h1, h2, h_imm));
        if (beda(alu_a_o, ha) || beda(alu_b_o, hb) || beda(alu_result_o, hr)) gagal($sformatf("%s ALU/EA: instr=%h dapat A=%h B=%h hasil=%h harap A=%h B=%h hasil=%h", nama, ins, alu_a_o, alu_b_o, alu_result_o, ha, hb, hr));
      end
      if ({mem_read_o, mem_write_o} !== hs[1:0]) gagal($sformatf("%s permintaan: instr=%h EA=%h rd=x%0d dapat read=%b write=%b harap=%b", nama, ins, alu_result_o, ins[11:7], mem_read_o, mem_write_o, hs[1:0]));
      if ((is_load_o || is_store_o) && mem_addr_o !== h_addr) gagal($sformatf("%s alamat port: instr=%h rs1=%h imm=%h dapat=%h harap=%h", nama, ins, rs1_data_o, imm_o, mem_addr_o, h_addr));
      if ({mem_wdata_o, mem_wstrb_o} !== {h_wdata, h_strb}) gagal($sformatf("%s store: instr=%h EA=%h rs2=%h dapat wdata=%h wstrb=%b harap wdata=%h wstrb=%b", nama, ins, alu_result_o, rs2_data_o, mem_wdata_o, mem_wstrb_o, h_wdata, h_strb));
      if (nama != "init" && beda(wb_data_o, hw)) gagal($sformatf("%s writeback: instr=%h EA=%h rdata=%h dapat=%h harap=%h", nama, ins, alu_result_o, mem_rdata_i, wb_data_o, hw));
      if ({next_pc_o, branch_taken_o, redirect_o, target_misaligned_o, commit_o} !== {h_next, h[4:1]}) gagal($sformatf("%s next PC/commit: instr=%h dapat next=%h taken/redir/mis/commit=%b%b%b%b harap next=%h %b", nama, ins, next_pc_o, branch_taken_o, redirect_o, target_misaligned_o, commit_o, h_next, h[4:1]));
      if (nama != "init" && nama != "acak") begin
        $display("JEJAK %-24s instr=%h EA/alu=%h sup/def/ill/mis=%b%b%b%b r/w=%b%b addr=%h wdata=%h wstrb=%b rdata=%h wb=%h rd=x%0d tulis=%b commit=%b", nama, ins, alu_result_o, supported_o, deferred_o, illegal_o, access_misaligned_o,
                 mem_read_o, mem_write_o, mem_addr_o, mem_wdata_o, mem_wstrb_o, mem_rdata_i, wb_data_o, ins[11:7], h[0], commit_o);
        if (fc != 0) $fdisplay(fc, "%0d,\"%s\",%h,%h,%h,%h,%b%b%b,%b,%b,%b,%h,%h,%b,%h,%h,%h,%0d,%b,%b,%h", n_cek, nama, pc_o, ins, imm_o, alu_result_o, supported_o, deferred_o, illegal_o, access_misaligned_o, mem_read_o, mem_write_o, mem_addr_o,
                               mem_wdata_o, mem_wstrb_o, mem_rdata_i, load_data_o, wb_data_o, ins[11:7], h[0], commit_o, next_pc_o);
      end
      @(posedge clk_i);
      if (h[0]) acuan[ins[11:7]] = hw;
      #1 for (int i = 1; i < 32; i++)
        if (dut.u_rf.regs_q[i] !== acuan[i]) gagal($sformatf("%s state sesudah tepi: instr=%h x%0d=%h harap=%h", nama, ins, i, dut.u_rf.regs_q[i], acuan[i]));
      if ((is_load_o || is_store_o) && mem[h_addr[13:2]] !== h_word) gagal($sformatf("%s memori sesudah tepi: instr=%h alamat=%h dapat=%h harap=%h", nama, ins, h_addr, mem[h_addr[13:2]], h_word));
      if (pc_o !== (h[1] ? h_next : h_pc)) gagal($sformatf("%s PC sesudah tepi: instr=%h dapat=%h harap=%h", nama, ins, pc_o, h[1] ? h_next : h_pc));
    end
    for (int i = 0; i < 4096; i++) if (mem[i] !== akhir[i]) gagal($sformatf("citra memori akhir: word %0d dapat=%h harap=%h", i, mem[i], akhir[i]));
    if (n_cek < (pakai_rom ? 30 : 300)) gagal("vektor terlalu sedikit");
    $display("citra memori akhir sama dengan oracle (4096 word)");
    lulus(id);
  end
endmodule
