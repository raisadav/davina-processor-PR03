// RTL10-005 dan mini-project Bab 10: slice eksekusi Bab 4-10, satu instruksi per siklus, memori tanpa wait state.
// Bab 10 hanya menambah: decode memori, alignment, load/store unit, lapis komposisi, dan mux commit tahap kedua.
//   EA = ALU ADD(rs1, immediate) dengan ALU beku. Selector writeback Bab 8 kode 3 tetap cadangan.
//   ADR-MEM-002: illegal, deferred, atau misaligned menghentikan commit: PC, register, dan memori tidak berubah.
module edurv32_mem_slice (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic [31:0] instruction_i,
  input  logic [31:0] mem_rdata_i,
  output logic [31:0] mem_addr_o,
  output logic        mem_read_o,
  output logic        mem_write_o,
  output logic [31:0] mem_wdata_o,
  output logic [3:0]  mem_wstrb_o,
  output logic [31:0] pc_o,
  output logic [31:0] next_pc_o,
  output logic [31:0] imm_o,
  output logic [31:0] rs1_data_o,
  output logic [31:0] rs2_data_o,
  output logic [31:0] alu_a_o,
  output logic [31:0] alu_b_o,
  output logic [31:0] alu_result_o,
  output logic [31:0] load_data_o,
  output logic [31:0] wb_data_o,
  output logic [1:0]  wb_sel_o,
  output logic        is_load_o,
  output logic        is_store_o,
  output logic [1:0]  size_o,
  output logic        load_commit_o,
  output logic        rf_we_o,
  output logic        supported_o,
  output logic        deferred_o,
  output logic        illegal_o,
  output logic        access_misaligned_o,
  output logic        target_misaligned_o,
  output logic        branch_taken_o,
  output logic        redirect_o,
  output logic        commit_o
);
  logic [6:0]  opcode, funct7;
  logic [2:0]  funct3, imm_kind;
  logic [4:0]  rd, rs1, rs2;
  logic [3:0]  dec_operasi, alu_operation, strobe;
  logic [1:0]  alu_a_sel, wb_sel;
  logic [31:0] wb_lama, wdata;
  logic        dec_valid, dec_ilegal, alu_b_sel, ctl_we, is_branch, is_jal, is_jalr, ctl_sup, ctl_def, ctl_ilegal;
  logic        imm_ilegal, pilih_ilegal, alu_ilegal, alur_ilegal, mem_sah, mem_ilegal, load_unsigned;

  // ---- blok beku Bab 6 dan Bab 9 ----
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_instruction_fields u_field (.instruction_i, .opcode_o(opcode), .rd_o(rd), .funct3_o(funct3), .rs1_o(rs1), .rs2_o(rs2), .funct7_o(funct7));
  edurv32_alu_decode u_dec (.opcode_i(opcode), .funct3_i(funct3), .funct7_i(funct7), .alu_operation_o(dec_operasi), .operand_b_is_imm_o(), .valid_o(dec_valid), .illegal_o(dec_ilegal));
  edurv32_imm_gen u_imm (.instruction_i, .imm_kind_i(imm_kind), .imm_o, .illegal_kind_o(imm_ilegal));
  edurv32_control_unit u_kontrol (
    .opcode_i(opcode), .funct3_i(funct3), .alu_dec_operation_i(dec_operasi), .alu_dec_valid_i(dec_valid), .alu_dec_illegal_i(dec_ilegal),
    .imm_kind_o(imm_kind), .alu_operation_o(alu_operation), .alu_a_sel_o(alu_a_sel), .alu_b_sel_o(alu_b_sel), .wb_sel_o(wb_sel), .rf_we_o(ctl_we),
    .is_branch_o(is_branch), .is_jal_o(is_jal), .is_jalr_o(is_jalr), .supported_o(ctl_sup), .deferred_o(ctl_def), .illegal_o(ctl_ilegal)
  );

  // ---- tambahan Bab 10 ----
  edurv32_mem_decode u_memdec (.opcode_i(opcode), .funct3_i(funct3), .is_load_o, .is_store_o, .size_o, .load_unsigned_o(load_unsigned), .supported_o(mem_sah), .illegal_o(mem_ilegal));
  edurv32_mem_path   u_path   (.is_load_i(is_load_o), .is_store_i(is_store_o), .supported_i(mem_sah), .size_i(size_o), .effective_addr_i(alu_result_o),
                               .mem_addr_o, .mem_read_o, .mem_write_o, .access_misaligned_o);
  edurv32_load_unit  u_load   (.mem_rdata_i, .byte_offset_i(alu_result_o[1:0]), .size_i(size_o), .unsigned_i(load_unsigned), .load_data_o);
  edurv32_store_unit u_store  (.rs2_data_i(rs2_data_o), .byte_offset_i(alu_result_o[1:0]), .size_i(size_o), .mem_wdata_o(wdata), .mem_wstrb_o(strobe));
  edurv32_mem_compose u_susun (
    .ch9_supported_i(ctl_sup), .ch9_deferred_i(ctl_def), .ch9_illegal_i(ctl_ilegal || imm_ilegal || pilih_ilegal || alu_ilegal || alur_ilegal), .ch9_rf_we_i(ctl_we),
    .is_load_i(is_load_o), .is_store_i(is_store_o), .mem_supported_i(mem_sah), .mem_illegal_i(mem_ilegal), .access_misaligned_i(access_misaligned_o), .target_misaligned_i(target_misaligned_o),
    .supported_o, .deferred_o, .illegal_o, .commit_o, .load_commit_o, .rf_we_o
  );
  assign mem_wdata_o = mem_write_o ? wdata  : 32'd0;                    // port diam bila tidak ada store
  assign mem_wstrb_o = mem_write_o ? strobe : 4'b0000;
  assign wb_sel_o    = wb_sel;                                          // selector Bab 8 diteruskan apa adanya
  assign wb_data_o   = load_commit_o ? load_data_o : wb_lama;           // mux commit tahap kedua (HDS-MEM-024, 025)

  // ---- blok beku Bab 4, 5, 7, 8 ----
  edurv32_regfile u_rf (.clk_i, .raddr1_i(rs1), .rdata1_o(rs1_data_o), .raddr2_i(rs2), .rdata2_o(rs2_data_o), .we_i(rf_we_o), .waddr_i(rd), .wdata_i(wb_data_o));
  edurv32_datapath_select u_pilih (
    .rs1_data_i(rs1_data_o), .rs2_data_i(rs2_data_o), .pc_i(pc_o), .imm_i(imm_o), .alu_result_i(alu_result_o),
    .alu_a_sel_i(alu_a_sel), .alu_b_sel_i(alu_b_sel || is_load_o || is_store_o), .wb_sel_i(wb_sel_o), .alu_a_o, .alu_b_o, .wb_data_o(wb_lama), .illegal_o(pilih_ilegal)
  );
  edurv32_alu u_alu (.a_i(alu_a_o), .b_i(alu_b_o), .operation_i(alu_operation), .result_o(alu_result_o), .zero_o(), .negative_o(), .carry_o(), .overflow_o(), .illegal_o(alu_ilegal));
  edurv32_control_flow u_alur (
    .pc_i(pc_o), .rs1_i(rs1_data_o), .rs2_i(rs2_data_o), .imm_i(imm_o), .funct3_i(funct3), .is_branch_i(is_branch), .is_jal_i(is_jal), .is_jalr_i(is_jalr),
    .next_pc_o, .link_o(), .branch_taken_o, .redirect_o, .target_misaligned_o, .illegal_o(alur_ilegal)
  );
  edurv32_pc u_pc (.clk_i, .rst_ni, .next_pc_i(commit_o ? next_pc_o : pc_o), .pc_o);
  /* verilator lint_on PINCONNECTEMPTY */
endmodule
