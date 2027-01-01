// RTL13-005: inti EduRV-32 multi-cycle. Satu instruksi dikerjakan dalam 3, 4, atau 5 siklus; arti instruksinya sama dengan Bab 11.
// Blok Bab 4-11 dipakai dari berkas aslinya. Yang baru: kontroler fase, register sementara, dan gerbang commit.
//   Port memori sama dengan Bab 11. Load meminta baca di MEMORY, store menulis di COMMIT.
//   exec_q berisi hasil ALU, alamat efektif, atau calon next PC, tergantung kelas instruksi.
module edurv32_multicycle_core (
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
  output logic [2:0]  state_o,
  output logic        retire_o,             // fase COMMIT: satu instruksi selesai diputuskan, diterima atau tidak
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
  logic [31:0] pc, instr_q, instr_pc_q, a_q, b_q, imm_q, exec_q, mdr_q, imm, rs1_data, rs2_data, alu_a, alu_b, alu_result, exec_value, cf_next, legacy_wb, load_data, wdata, rf_wdata, next_pc;
  logic [6:0]  opcode, funct7;
  logic [4:0]  rd, rs1, rs2;
  logic [3:0]  alu_dec_op, ctl_alu_op, exec_alu_op, wstrb;
  logic [2:0]  funct3, imm_kind;
  logic [1:0]  ctl_a_sel, exec_a_sel, ctl_wb_sel, mem_size;
  logic        alu_dec_valid, alu_dec_illegal, ctl_b_sel, exec_b_sel, ctl_rf_we, is_branch, is_jal, is_jalr, ch9_supported, ch9_deferred, ch9_illegal;
  logic        is_load, is_store, mem_unsigned, mem_supported, mem_illegal, mem_read_raw, mem_write_raw, access_raw, cf_redirect, cf_target_mis, cf_illegal, cond_q, target_mis_q;
  logic        imm_illegal, dp_illegal, alu_illegal, fsm_illegal, raw_supported, sup, def, ill, mis_akses, mis_target, accept, rf_write, rf_we, mem_write, pc_we;
  logic        ir_we, operand_we, exec_we, mem_phase, mdr_we, commit_phase;

  // ---- waktu: kontroler dan register sementara ----
  edurv32_mc_controller u_ctl (
    .clk_i, .rst_ni, .is_memory_i(mem_supported), .early_unhandled_i(def || ill), .mem_complete_i(1'b1),      // memori lokal tanpa wait state (HDS-MC-019, 038)
    .state_o, .ir_we_o(ir_we), .operand_we_o(operand_we), .exec_we_o(exec_we), .mem_phase_o(mem_phase), .mdr_we_o(mdr_we), .commit_o(commit_phase), .internal_illegal_o(fsm_illegal)
  );
  edurv32_mc_state u_state (
    .clk_i, .rst_ni, .ir_we_i(ir_we), .operand_we_i(operand_we), .exec_we_i(exec_we), .mdr_we_i(mdr_we),
    .instr_i(imem_rdata_i), .pc_i(pc), .rs1_value_i(rs1_data), .rs2_value_i(rs2_data), .imm_i(imm), .exec_value_i(exec_value), .cond_i(cf_redirect), .target_mis_i(cf_target_mis), .mem_rdata_i,
    .instr_q, .instr_pc_q, .a_q, .b_q, .imm_q, .exec_q, .cond_q, .target_mis_q, .mdr_q
  );

  // ---- FETCH ----
  assign imem_addr_o = pc;
  edurv32_pc u_pc (.clk_i, .rst_ni, .next_pc_i(pc_we ? next_pc : pc), .pc_o(pc));

  // ---- DECODE: selalu dari instruksi yang sudah ditangkap, bukan dari memori instruksi ----
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_instruction_fields u_fields (.instruction_i(instr_q), .opcode_o(opcode), .rd_o(rd), .funct3_o(funct3), .rs1_o(rs1), .rs2_o(rs2), .funct7_o(funct7));
  edurv32_alu_decode u_alu_decode (.opcode_i(opcode), .funct3_i(funct3), .funct7_i(funct7), .alu_operation_o(alu_dec_op), .operand_b_is_imm_o(), .valid_o(alu_dec_valid), .illegal_o(alu_dec_illegal));
  edurv32_control_unit u_control (
    .opcode_i(opcode), .funct3_i(funct3), .alu_dec_operation_i(alu_dec_op), .alu_dec_valid_i(alu_dec_valid), .alu_dec_illegal_i(alu_dec_illegal),
    .imm_kind_o(imm_kind), .alu_operation_o(ctl_alu_op), .alu_a_sel_o(ctl_a_sel), .alu_b_sel_o(ctl_b_sel), .wb_sel_o(ctl_wb_sel), .rf_we_o(ctl_rf_we),
    .is_branch_o(is_branch), .is_jal_o(is_jal), .is_jalr_o(is_jalr), .supported_o(ch9_supported), .deferred_o(ch9_deferred), .illegal_o(ch9_illegal)
  );
  edurv32_imm_gen    u_imm        (.instruction_i(instr_q), .imm_kind_i(imm_kind), .imm_o(imm), .illegal_kind_o(imm_illegal));
  edurv32_mem_decode u_mem_decode (.opcode_i(opcode), .funct3_i(funct3), .is_load_o(is_load), .is_store_o(is_store), .size_o(mem_size), .load_unsigned_o(mem_unsigned), .supported_o(mem_supported), .illegal_o(mem_illegal));
  edurv32_regfile    u_regfile    (.clk_i, .raddr1_i(rs1), .raddr2_i(rs2), .rdata1_o(rs1_data), .rdata2_o(rs2_data), .we_i(rf_we), .waddr_i(rd), .wdata_i(rf_wdata));

  // ---- EXECUTE: semua operand dari register sementara ----
  assign exec_alu_op = mem_supported ? 4'h0 : ctl_alu_op;
  assign exec_a_sel  = mem_supported ? 2'd0 : ctl_a_sel;
  assign exec_b_sel  = mem_supported ? 1'b1 : ctl_b_sel;
  edurv32_datapath_select u_select (
    .rs1_data_i(a_q), .rs2_data_i(b_q), .pc_i(instr_pc_q), .imm_i(imm_q), .alu_result_i(exec_q),
    .alu_a_sel_i(exec_a_sel), .alu_b_sel_i(exec_b_sel), .wb_sel_i(ctl_wb_sel), .alu_a_o(alu_a), .alu_b_o(alu_b), .wb_data_o(legacy_wb), .illegal_o(dp_illegal)
  );
  edurv32_alu u_alu (.a_i(alu_a), .b_i(alu_b), .operation_i(exec_alu_op), .result_o(alu_result), .zero_o(), .negative_o(), .carry_o(), .overflow_o(), .illegal_o(alu_illegal));
  edurv32_control_flow u_cf (
    .pc_i(instr_pc_q), .rs1_i(a_q), .rs2_i(b_q), .imm_i(imm_q), .funct3_i(funct3), .is_branch_i(is_branch), .is_jal_i(is_jal), .is_jalr_i(is_jalr),
    .next_pc_o(cf_next), .link_o(), .branch_taken_o(), .redirect_o(cf_redirect), .target_misaligned_o(cf_target_mis), .illegal_o(cf_illegal)
  );
  /* verilator lint_on PINCONNECTEMPTY */
  assign exec_value = (is_branch || is_jal || is_jalr) ? cf_next : alu_result;

  // ---- MEMORY: alamat dari exec_q; store baru disiapkan, belum ditulis ----
  edurv32_mem_path   u_mem_path (.is_load_i(is_load), .is_store_i(is_store), .supported_i(mem_supported), .size_i(mem_size), .effective_addr_i(exec_q), .mem_addr_o, .mem_read_o(mem_read_raw), .mem_write_o(mem_write_raw), .access_misaligned_o(access_raw));
  edurv32_load_unit  u_load     (.mem_rdata_i(mdr_q), .byte_offset_i(exec_q[1:0]), .size_i(mem_size), .unsigned_i(mem_unsigned), .load_data_o(load_data));
  edurv32_store_unit u_store    (.rs2_data_i(b_q), .byte_offset_i(exec_q[1:0]), .size_i(mem_size), .mem_wdata_o(wdata), .mem_wstrb_o(wstrb));
  assign mem_read_o = mem_phase && mem_read_raw;

  // ---- COMMIT: penyusun status dan commit Bab 11, lalu gerbang fase ----
  edurv32_status_compose u_status (
    .aktif_i(1'b1), .ch9_supported_i(ch9_supported), .ch9_deferred_i(ch9_deferred), .ch9_illegal_i(ch9_illegal), .is_load_i(is_load), .is_store_i(is_store),
    .mem_supported_i(mem_supported), .mem_illegal_i(mem_illegal), .internal_illegal_i(imm_illegal || dp_illegal || alu_illegal || cf_illegal || fsm_illegal),
    .access_misaligned_i(access_raw), .target_misaligned_i(target_mis_q),
    .raw_supported_o(raw_supported), .supported_o(sup), .deferred_o(def), .illegal_o(ill), .access_misaligned_o(mis_akses), .target_misaligned_o(mis_target)
  );
  edurv32_commit_compose u_commit (
    .raw_supported_i(raw_supported), .deferred_i(def), .illegal_i(ill), .access_misaligned_i(mis_akses), .target_misaligned_i(mis_target),
    .legacy_rf_we_i(ctl_rf_we), .legacy_wb_i(legacy_wb), .load_i(is_load), .load_data_i(load_data), .accept_o(accept), .rf_we_o(rf_write), .rf_wdata_o(rf_wdata)
  );
  edurv32_mc_commit_gate u_gate (.commit_phase_i(commit_phase), .final_accept_i(accept), .rf_write_i(rf_write), .store_i(mem_write_raw), .rf_we_o(rf_we), .mem_write_o(mem_write), .pc_we_o(pc_we));
  assign next_pc     = cond_q && ch9_supported ? exec_q : instr_pc_q + 32'd4;
  assign mem_write_o = mem_write;
  assign mem_wdata_o = mem_write_o ? wdata : 32'd0;
  assign mem_wstrb_o = mem_write_o ? wstrb : 4'b0000;

  // ---- port jejak: status hanya berarti di COMMIT ----
  assign retire_o            = commit_phase;
  assign supported_o         = commit_phase && sup;
  assign deferred_o          = commit_phase && def;
  assign illegal_o           = commit_phase && ill;
  assign access_misaligned_o = commit_phase && mis_akses;
  assign target_misaligned_o = commit_phase && mis_target;
  assign commit_valid_o      = pc_we;
  assign commit_pc_o         = instr_pc_q;
  assign commit_insn_o       = instr_q;
  assign commit_rd_we_o      = rf_we && (rd != 5'd0);
  assign commit_rd_addr_o    = rd;
  assign commit_rd_data_o    = rf_wdata;
endmodule
