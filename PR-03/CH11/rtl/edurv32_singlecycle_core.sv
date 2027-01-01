// RTL11-003: inti EduRV-32 satu siklus. Semua blok Bab 4-10 dipakai dari berkas aslinya, tidak ada yang diubah.
// Yang baru di Bab 11 hanya: port fetch, penyusun status, penyusun commit, aturan "berhenti bila tidak tertangani", dan port jejak.
//   Diterima  : PC <= next PC, register atau memori boleh berubah.
//   Selain itu: PC ditahan, register dan memori tidak disentuh, status tetap terlihat (HDS-CORE-021..024).
module edurv32_singlecycle_core (
  input  logic        clk_i,
  input  logic        rst_ni,
  output logic [31:0] imem_addr_o,
  input  logic [31:0] imem_rdata_i,
  output logic [31:0] mem_addr_o,
  output logic        mem_read_o,
  output logic        mem_write_o,
  output logic [31:0] mem_wdata_o,
  output logic [3:0]  mem_wstrb_o,
  input  logic [31:0] mem_rdata_i,
  output logic        supported_o,
  output logic        deferred_o,
  output logic        illegal_o,
  output logic        access_misaligned_o,
  output logic        target_misaligned_o,
  output logic        commit_valid_o,
  output logic [31:0] commit_pc_o,
  output logic [31:0] commit_insn_o,
  output logic        commit_rd_we_o,
  output logic [4:0]  commit_rd_addr_o,
  output logic [31:0] commit_rd_data_o
);
  logic [31:0] pc, next_pc_raw, next_pc_commit, imm, rs1_data, rs2_data, alu_a, alu_b, alu_result, legacy_wb, load_data, wdata, rf_wdata;
  logic [6:0]  opcode, funct7;
  logic [4:0]  rd, rs1, rs2;
  logic [3:0]  alu_dec_op, ctl_alu_op, exec_alu_op, wstrb;
  logic [2:0]  funct3, imm_kind;
  logic [1:0]  ctl_a_sel, exec_a_sel, ctl_wb_sel, mem_size;
  logic        alu_dec_valid, alu_dec_illegal, ctl_b_sel, exec_b_sel, ctl_rf_we, is_branch, is_jal, is_jalr, ch9_supported, ch9_deferred, ch9_illegal;
  logic        is_load, is_store, mem_unsigned, mem_supported, mem_illegal, mem_read_raw, mem_write_raw, access_raw, target_raw;
  logic        imm_illegal, dp_illegal, alu_illegal, cf_illegal, aktif, raw_supported, accept, rf_we;

  // rst_ni dipakai sebagai data: selama reset tidak ada instruksi yang diterima (ADR-CORE-001).
  /* verilator lint_off SYNCASYNCNET */
  assign aktif = rst_ni;
  /* verilator lint_on SYNCASYNCNET */

  // ---- fetch ----
  assign imem_addr_o = pc;
  edurv32_pc u_pc (.clk_i, .rst_ni, .next_pc_i(next_pc_commit), .pc_o(pc));

  // ---- decode dan kontrol (Bab 6, 9, 10) ----
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_instruction_fields u_fields (.instruction_i(imem_rdata_i), .opcode_o(opcode), .rd_o(rd), .funct3_o(funct3), .rs1_o(rs1), .rs2_o(rs2), .funct7_o(funct7));
  edurv32_alu_decode u_alu_decode (.opcode_i(opcode), .funct3_i(funct3), .funct7_i(funct7), .alu_operation_o(alu_dec_op), .operand_b_is_imm_o(), .valid_o(alu_dec_valid), .illegal_o(alu_dec_illegal));
  edurv32_control_unit u_control (
    .opcode_i(opcode), .funct3_i(funct3), .alu_dec_operation_i(alu_dec_op), .alu_dec_valid_i(alu_dec_valid), .alu_dec_illegal_i(alu_dec_illegal),
    .imm_kind_o(imm_kind), .alu_operation_o(ctl_alu_op), .alu_a_sel_o(ctl_a_sel), .alu_b_sel_o(ctl_b_sel), .wb_sel_o(ctl_wb_sel), .rf_we_o(ctl_rf_we),
    .is_branch_o(is_branch), .is_jal_o(is_jal), .is_jalr_o(is_jalr), .supported_o(ch9_supported), .deferred_o(ch9_deferred), .illegal_o(ch9_illegal)
  );
  edurv32_imm_gen    u_imm        (.instruction_i(imem_rdata_i), .imm_kind_i(imm_kind), .imm_o(imm), .illegal_kind_o(imm_illegal));
  edurv32_mem_decode u_mem_decode (.opcode_i(opcode), .funct3_i(funct3), .is_load_o(is_load), .is_store_o(is_store), .size_o(mem_size), .load_unsigned_o(mem_unsigned), .supported_o(mem_supported), .illegal_o(mem_illegal));

  // LOAD/STORE meminjam ALU sebagai penjumlah alamat: rs1 + immediate (HDS-CORE-010, 011).
  assign exec_alu_op = mem_supported ? 4'h0 : ctl_alu_op;
  assign exec_a_sel  = mem_supported ? 2'd0 : ctl_a_sel;
  assign exec_b_sel  = mem_supported ? 1'b1 : ctl_b_sel;

  // ---- register, operand, ALU, alur kontrol (Bab 4, 5, 7, 8) ----
  edurv32_regfile u_regfile (.clk_i, .raddr1_i(rs1), .raddr2_i(rs2), .rdata1_o(rs1_data), .rdata2_o(rs2_data), .we_i(rf_we), .waddr_i(rd), .wdata_i(rf_wdata));
  edurv32_datapath_select u_select (
    .rs1_data_i(rs1_data), .rs2_data_i(rs2_data), .pc_i(pc), .imm_i(imm), .alu_result_i(alu_result),
    .alu_a_sel_i(exec_a_sel), .alu_b_sel_i(exec_b_sel), .wb_sel_i(ctl_wb_sel), .alu_a_o(alu_a), .alu_b_o(alu_b), .wb_data_o(legacy_wb), .illegal_o(dp_illegal)
  );
  edurv32_alu u_alu (.a_i(alu_a), .b_i(alu_b), .operation_i(exec_alu_op), .result_o(alu_result), .zero_o(), .negative_o(), .carry_o(), .overflow_o(), .illegal_o(alu_illegal));
  edurv32_control_flow u_cf (
    .pc_i(pc), .rs1_i(rs1_data), .rs2_i(rs2_data), .imm_i(imm), .funct3_i(funct3), .is_branch_i(is_branch), .is_jal_i(is_jal), .is_jalr_i(is_jalr),
    .next_pc_o(next_pc_raw), .link_o(), .branch_taken_o(), .redirect_o(), .target_misaligned_o(target_raw), .illegal_o(cf_illegal)
  );
  /* verilator lint_on PINCONNECTEMPTY */

  // ---- jalur memori (Bab 10) ----
  edurv32_mem_path   u_mem_path (.is_load_i(is_load), .is_store_i(is_store), .supported_i(mem_supported), .size_i(mem_size), .effective_addr_i(alu_result), .mem_addr_o, .mem_read_o(mem_read_raw), .mem_write_o(mem_write_raw), .access_misaligned_o(access_raw));
  edurv32_load_unit  u_load     (.mem_rdata_i, .byte_offset_i(alu_result[1:0]), .size_i(mem_size), .unsigned_i(mem_unsigned), .load_data_o(load_data));
  edurv32_store_unit u_store    (.rs2_data_i(rs2_data), .byte_offset_i(alu_result[1:0]), .size_i(mem_size), .mem_wdata_o(wdata), .mem_wstrb_o(wstrb));

  // ---- keputusan akhir Bab 11 ----
  edurv32_status_compose u_status (
    .aktif_i(aktif), .ch9_supported_i(ch9_supported), .ch9_deferred_i(ch9_deferred), .ch9_illegal_i(ch9_illegal), .is_load_i(is_load), .is_store_i(is_store),
    .mem_supported_i(mem_supported), .mem_illegal_i(mem_illegal), .internal_illegal_i(imm_illegal || dp_illegal || alu_illegal || cf_illegal),
    .access_misaligned_i(access_raw), .target_misaligned_i(target_raw),
    .raw_supported_o(raw_supported), .supported_o, .deferred_o, .illegal_o, .access_misaligned_o, .target_misaligned_o
  );
  edurv32_commit_compose u_commit (
    .raw_supported_i(raw_supported), .deferred_i(deferred_o), .illegal_i(illegal_o), .access_misaligned_i(access_misaligned_o), .target_misaligned_i(target_misaligned_o),
    .legacy_rf_we_i(ctl_rf_we), .legacy_wb_i(legacy_wb), .load_i(is_load), .load_data_i(load_data), .accept_o(accept), .rf_we_o(rf_we), .rf_wdata_o(rf_wdata)
  );
  assign mem_read_o     = accept && mem_read_raw;
  assign mem_write_o    = accept && mem_write_raw;
  assign mem_wdata_o    = mem_write_o ? wdata : 32'd0;
  assign mem_wstrb_o    = mem_write_o ? wstrb : 4'b0000;
  assign next_pc_commit = accept ? next_pc_raw : pc;

  // ---- port jejak: bukti untuk verifikasi, bukan register yang terlihat program ----
  assign commit_valid_o   = accept;
  assign commit_pc_o      = pc;
  assign commit_insn_o    = imem_rdata_i;
  assign commit_rd_we_o   = rf_we && (rd != 5'd0);
  assign commit_rd_addr_o = rd;
  assign commit_rd_data_o = rf_wdata;
endmodule
