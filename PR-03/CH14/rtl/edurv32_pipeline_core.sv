// RTL14-005: EduRV-32 pipeline lima tahap, IF ID EX MEM WB/COMMIT, tanpa forwarding, stall, atau flush.
// HANYA untuk aliran instruksi di dalam profil bebas hazard Bab 14:
//   sumber tidak ditulis oleh tiga instruksi sebelumnya; load tidak tepat sesudah store; lompatan hanya sebagai instruksi terakhir.
//   Di luar itu hasilnya boleh salah, dan itu tugas Bab 15 (data) dan Bab 16 (kontrol).
// fetch_valid_i = 0 membuat slot kosong (gelembung); PC menunggu.
module edurv32_pipeline_core
  import edurv32_pipe_pkg::*;
(
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        fetch_valid_i,
  output logic [31:0] imem_addr_o,
  input  logic [31:0] imem_rdata_i,
  output logic [31:0] mem_addr_o,
  output logic        mem_read_o,
  output logic        mem_write_o,
  output logic [31:0] mem_wdata_o,
  output logic [3:0]  mem_wstrb_o,
  input  logic [31:0] mem_rdata_i,
  output logic [4:0]  occupancy_o,           // valid di IF, ID, EX, MEM, WB
  output logic        retire_o,
  output logic [4:0]  commit_status_o,
  output logic [31:0] commit_pc_o,
  output logic [31:0] commit_insn_o,
  output logic [31:0] commit_next_pc_o,
  output logic        commit_rd_we_o,
  output logic [4:0]  commit_rd_addr_o,
  output logic [31:0] commit_rd_data_o,
  output logic        commit_mem_read_o
);
  if_id_t      if_id;
  id_ex_t      id_ex;
  ex_mem_t     ex_mem_d, ex_mem;
  mem_wb_t     mem_wb;
  logic [31:0] pc, rs1_data, rs2_data, alu_a, alu_b, alu_result, legacy_wb, cf_next, load_addr;
  logic [4:0]  rs1_addr, rs2_addr;
  logic        if_valid, if_id_valid, id_ex_valid, ex_mem_valid, mem_wb_valid, dp_ill, alu_ill, cf_ill, cf_mis, load_read, accept, rf_we, mem_we, berhenti_q;

  // ---- IF ----
  assign if_valid    = fetch_valid_i && !berhenti_q;
  assign imem_addr_o = pc;
  edurv32_pc u_pc (.clk_i, .rst_ni, .next_pc_i(if_valid ? pc + 32'd4 : pc), .pc_o(pc));

  // ---- IF/ID, ID, ID/EX ----
  edurv32_pl_front u_front (
    .clk_i, .rst_ni, .en_i(1'b1), .if_valid_i(if_valid), .if_pc_i(pc), .if_insn_i(imem_rdata_i), .rs1_addr_o(rs1_addr), .rs2_addr_o(rs2_addr), .rs1_data_i(rs1_data), .rs2_data_i(rs2_data),
    .if_id_valid_o(if_id_valid), .if_id_o(if_id), .id_ex_valid_o(id_ex_valid), .id_ex_o(id_ex)
  );
  edurv32_regfile u_regfile (.clk_i, .raddr1_i(rs1_addr), .raddr2_i(rs2_addr), .rdata1_o(rs1_data), .rdata2_o(rs2_data), .we_i(rf_we), .waddr_i(mem_wb.rd), .wdata_i(mem_wb.data));

  // ---- EX: semua masukan dari id_ex, yaitu satu token ----
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_datapath_select u_select (
    .rs1_data_i(id_ex.rs1_data), .rs2_data_i(id_ex.rs2_data), .pc_i(id_ex.pc), .imm_i(id_ex.imm), .alu_result_i(alu_result),
    .alu_a_sel_i(id_ex.a_sel), .alu_b_sel_i(id_ex.b_sel), .wb_sel_i(id_ex.wb_sel), .alu_a_o(alu_a), .alu_b_o(alu_b), .wb_data_o(legacy_wb), .illegal_o(dp_ill)
  );
  edurv32_alu u_alu (.a_i(alu_a), .b_i(alu_b), .operation_i(id_ex.alu_op), .result_o(alu_result), .zero_o(), .negative_o(), .carry_o(), .overflow_o(), .illegal_o(alu_ill));
  edurv32_control_flow u_cf (
    .pc_i(id_ex.pc), .rs1_i(id_ex.rs1_data), .rs2_i(id_ex.rs2_data), .imm_i(id_ex.imm), .funct3_i(id_ex.funct3), .is_branch_i(id_ex.is_branch), .is_jal_i(id_ex.is_jal), .is_jalr_i(id_ex.is_jalr),
    .next_pc_o(cf_next), .link_o(), .branch_taken_o(), .redirect_o(), .target_misaligned_o(cf_mis), .illegal_o(cf_ill)
  );
  /* verilator lint_on PINCONNECTEMPTY */
  always_comb begin
    ex_mem_d.pc            = id_ex.pc;
    ex_mem_d.insn          = id_ex.insn;
    ex_mem_d.result        = alu_result;
    ex_mem_d.wb_data       = legacy_wb;
    ex_mem_d.store_data    = id_ex.rs2_data;
    ex_mem_d.next_pc       = cf_next;
    ex_mem_d.rd            = id_ex.rd;
    ex_mem_d.rf_we         = id_ex.rf_we;
    ex_mem_d.is_load       = id_ex.is_load;
    ex_mem_d.is_store      = id_ex.is_store;
    ex_mem_d.mem_supported = id_ex.mem_supported;
    ex_mem_d.mem_size      = id_ex.mem_size;
    ex_mem_d.mem_unsigned  = id_ex.mem_unsigned;
    ex_mem_d.supported     = id_ex.supported;
    ex_mem_d.deferred      = id_ex.deferred;
    ex_mem_d.illegal       = id_ex.illegal || dp_ill || alu_ill || cf_ill;
    ex_mem_d.target_mis    = cf_mis;
  end

  // ---- EX/MEM, MEM, MEM/WB ----
  edurv32_pl_back u_back (
    .clk_i, .rst_ni, .en_i(1'b1), .ex_valid_i(id_ex_valid), .ex_mem_i(ex_mem_d), .load_addr_o(load_addr), .load_read_o(load_read), .mem_rdata_i,
    .ex_mem_valid_o(ex_mem_valid), .ex_mem_o(ex_mem), .mem_wb_valid_o(mem_wb_valid), .mem_wb_o(mem_wb)
  );

  // ---- WB/COMMIT ----
  edurv32_pl_commit_gate u_gate (.valid_i(mem_wb_valid), .berhenti_i(berhenti_q), .status_i(mem_wb.status), .rf_we_i(mem_wb.rf_we), .rd_i(mem_wb.rd), .store_i(mem_wb.store), .retire_o, .accept_o(accept), .rf_we_o(rf_we), .mem_we_o(mem_we));
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni)                   berhenti_q <= 1'b0;
    else if (retire_o && !accept)  berhenti_q <= 1'b1;
  end

  // Satu port memori dipakai dua tahap: store di WB didahulukan, load di MEM (ADR-PL-002).
  assign mem_write_o = mem_we;
  assign mem_read_o  = load_read && !mem_we;
  assign mem_addr_o  = mem_we ? mem_wb.store_addr : load_addr;
  assign mem_wdata_o = mem_we ? mem_wb.store_wdata : 32'd0;
  assign mem_wstrb_o = mem_we ? mem_wb.store_wstrb : 4'b0000;

  // ---- jejak ----
  assign occupancy_o       = {if_valid, if_id_valid, id_ex_valid, ex_mem_valid, mem_wb_valid};
  assign commit_status_o   = retire_o ? mem_wb.status : 5'b00000;
  assign commit_pc_o       = mem_wb.pc;
  assign commit_insn_o     = mem_wb.insn;
  assign commit_next_pc_o  = accept ? mem_wb.next_pc : mem_wb.pc;
  assign commit_rd_we_o    = rf_we;
  assign commit_rd_addr_o  = mem_wb.rd;
  assign commit_rd_data_o  = mem_wb.data;
  assign commit_mem_read_o = retire_o && mem_wb.mem_read;

  /* verilator lint_off UNUSEDSIGNAL */
  logic tak_dipakai;
  assign tak_dipakai = ^{if_id, ex_mem};       // isi kedua bundle ini hanya dipakai di dalam front/back dan oleh testbench
  /* verilator lint_on UNUSEDSIGNAL */
endmodule
