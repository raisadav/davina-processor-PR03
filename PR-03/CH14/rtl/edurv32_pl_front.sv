// RTL14-002: batas IF/ID, decode di ID, batas ID/EX (HDS-PL-011, 012, 015, 020..022).
// ID hanya memakai if_id_o.insn, yaitu instruksi yang sedang ia miliki. Semua field ID/EX diambil pada tepi yang sama.
module edurv32_pl_front
  import edurv32_pipe_pkg::*;
(
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        en_i,
  input  logic        if_valid_i,
  input  logic [31:0] if_pc_i,
  input  logic [31:0] if_insn_i,
  output logic [4:0]  rs1_addr_o,
  output logic [4:0]  rs2_addr_o,
  input  logic [31:0] rs1_data_i,
  input  logic [31:0] rs2_data_i,
  output logic        if_id_valid_o,
  output if_id_t      if_id_o,
  output logic        id_ex_valid_o,
  output id_ex_t      id_ex_o
);
  if_id_t      if_id_d;
  id_ex_t      id_ex_d;
  logic [6:0]  opcode, funct7;
  logic [4:0]  rd;
  logic [3:0]  dec_op, ctl_op;
  logic [2:0]  funct3, imm_kind;
  logic [1:0]  a_sel, wb_sel, mem_size;
  logic [31:0] imm;
  logic        dec_valid, dec_ilegal, b_sel, rf_we, is_branch, is_jal, is_jalr, c_sup, c_def, c_ill, is_load, is_store, mem_unsigned, mem_supported, mem_ill, imm_ill;

  // ---- IF/ID ----
  assign if_id_d = '{pc: if_pc_i, insn: if_insn_i};
  edurv32_pipe_reg #(.W($bits(if_id_t))) u_if_id (.clk_i, .rst_ni(rst_ni), .en_i, .valid_i(if_valid_i), .payload_i(if_id_d), .valid_o(if_id_valid_o), .payload_o(if_id_o));

  // ---- ID: blok beku Bab 6, 9, 10 ----
  /* verilator lint_off PINCONNECTEMPTY */
  edurv32_instruction_fields u_fields (.instruction_i(if_id_o.insn), .opcode_o(opcode), .rd_o(rd), .funct3_o(funct3), .rs1_o(rs1_addr_o), .rs2_o(rs2_addr_o), .funct7_o(funct7));
  edurv32_alu_decode u_alu_decode (.opcode_i(opcode), .funct3_i(funct3), .funct7_i(funct7), .alu_operation_o(dec_op), .operand_b_is_imm_o(), .valid_o(dec_valid), .illegal_o(dec_ilegal));
  /* verilator lint_on PINCONNECTEMPTY */
  edurv32_control_unit u_control (
    .opcode_i(opcode), .funct3_i(funct3), .alu_dec_operation_i(dec_op), .alu_dec_valid_i(dec_valid), .alu_dec_illegal_i(dec_ilegal),
    .imm_kind_o(imm_kind), .alu_operation_o(ctl_op), .alu_a_sel_o(a_sel), .alu_b_sel_o(b_sel), .wb_sel_o(wb_sel), .rf_we_o(rf_we),
    .is_branch_o(is_branch), .is_jal_o(is_jal), .is_jalr_o(is_jalr), .supported_o(c_sup), .deferred_o(c_def), .illegal_o(c_ill)
  );
  edurv32_imm_gen    u_imm        (.instruction_i(if_id_o.insn), .imm_kind_i(imm_kind), .imm_o(imm), .illegal_kind_o(imm_ill));
  edurv32_mem_decode u_mem_decode (.opcode_i(opcode), .funct3_i(funct3), .is_load_o(is_load), .is_store_o(is_store), .size_o(mem_size), .load_unsigned_o(mem_unsigned), .supported_o(mem_supported), .illegal_o(mem_ill));

  // ---- ID/EX: load/store memakai ALU sebagai penjumlah alamat, sama seperti Bab 11 ----
  always_comb begin
    id_ex_d.pc            = if_id_o.pc;
    id_ex_d.insn          = if_id_o.insn;
    id_ex_d.rs1_data      = rs1_data_i;
    id_ex_d.rs2_data      = rs2_data_i;
    id_ex_d.imm           = imm;
    id_ex_d.rd            = rd;
    id_ex_d.funct3        = funct3;
    id_ex_d.alu_op        = mem_supported ? 4'h0 : ctl_op;
    id_ex_d.a_sel         = mem_supported ? 2'd0 : a_sel;
    id_ex_d.b_sel         = mem_supported ? 1'b1 : b_sel;
    id_ex_d.wb_sel        = wb_sel;
    id_ex_d.rf_we         = rf_we || (is_load && mem_supported);
    id_ex_d.is_branch     = is_branch;
    id_ex_d.is_jal        = is_jal;
    id_ex_d.is_jalr       = is_jalr;
    id_ex_d.is_load       = is_load;
    id_ex_d.is_store      = is_store;
    id_ex_d.mem_supported = mem_supported;
    id_ex_d.mem_size      = mem_size;
    id_ex_d.mem_unsigned  = mem_unsigned;
    id_ex_d.supported     = c_sup;
    id_ex_d.deferred      = c_def;
    id_ex_d.illegal       = c_ill || mem_ill || imm_ill;
  end
  edurv32_pipe_reg #(.W($bits(id_ex_t))) u_id_ex (.clk_i, .rst_ni(rst_ni), .en_i, .valid_i(if_id_valid_o), .payload_i(id_ex_d), .valid_o(id_ex_valid_o), .payload_o(id_ex_o));
endmodule
