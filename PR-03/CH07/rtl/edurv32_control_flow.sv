// RTL7-003: calon next PC, link, dan bukti misalignment. Murni kombinasional.
//   Prioritas: JALR, JAL, cabang yang diambil, lalu PC+4.
//   Kontrol ilegal (kelas ganda, funct3 cabang atau JALR salah): tidak ada redirect, next PC = PC+4.
//   target_misaligned_o hanya melaporkan. Trap baru ada di Bab 25.
module edurv32_control_flow (
  input  logic [31:0] pc_i,
  input  logic [31:0] rs1_i,
  input  logic [31:0] rs2_i,
  input  logic [31:0] imm_i,
  input  logic [2:0]  funct3_i,
  input  logic        is_branch_i,
  input  logic        is_jal_i,
  input  logic        is_jalr_i,
  output logic [31:0] next_pc_o,
  output logic [31:0] link_o,
  output logic        branch_taken_o,
  output logic        redirect_o,
  output logic        target_misaligned_o,
  output logic        illegal_o
);
  logic [31:0] pc_berurutan, target_pc, target_jalr, target;
  logic        terpenuhi, f3_ilegal, kelas_ganda;

  edurv32_branch_compare u_banding (
    .rs1_i, .rs2_i, .funct3_i, .taken_o(terpenuhi), .illegal_o(f3_ilegal)
  );

  assign pc_berurutan = pc_i + 32'd4;
  assign target_pc    = pc_i + imm_i;
  assign target_jalr  = (rs1_i + imm_i) & ~32'd1;

  assign kelas_ganda = (is_branch_i && is_jal_i) || (is_branch_i && is_jalr_i) || (is_jal_i && is_jalr_i);
  assign illegal_o   = kelas_ganda || (is_branch_i && f3_ilegal) || (is_jalr_i && (funct3_i != 3'b000));

  assign link_o         = pc_berurutan;
  assign branch_taken_o = is_branch_i && terpenuhi && !illegal_o;
  assign redirect_o     = (is_jalr_i || is_jal_i || branch_taken_o) && !illegal_o;
  assign target         = is_jalr_i ? target_jalr : target_pc;
  assign next_pc_o      = redirect_o ? target : pc_berurutan;

  assign target_misaligned_o = redirect_o && (target[1:0] != 2'b00);
endmodule
