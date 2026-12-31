// RTL9-001: unit kontrol per kelas instruksi. Murni kombinasional, semua keluaran punya nilai bawaan yang aman.
//   supported : rv32i dan jalurnya sudah ada     deferred : rv32i sah, jalurnya belum ada     illegal : pola tidak diterima
//   Decode aritmetika tetap milik edurv32_alu_decode (Bab 6); blok ini hanya memakai hasilnya.
module edurv32_control_unit (
  input  logic [6:0] opcode_i,
  input  logic [2:0] funct3_i,
  input  logic [3:0] alu_dec_operation_i,
  input  logic       alu_dec_valid_i,
  input  logic       alu_dec_illegal_i,
  output logic [2:0] imm_kind_o,
  output logic [3:0] alu_operation_o,
  output logic [1:0] alu_a_sel_o,
  output logic       alu_b_sel_o,
  output logic [1:0] wb_sel_o,
  output logic       rf_we_o,
  output logic       is_branch_o,
  output logic       is_jal_o,
  output logic       is_jalr_o,
  output logic       supported_o,
  output logic       deferred_o,
  output logic       illegal_o
);
  localparam logic [6:0]
    OPC_LOAD  = 7'b0000011, OPC_MISC_MEM = 7'b0001111, OPC_OP_IMM = 7'b0010011, OPC_AUIPC  = 7'b0010111,
    OPC_STORE = 7'b0100011, OPC_OP       = 7'b0110011, OPC_LUI    = 7'b0110111, OPC_BRANCH = 7'b1100011,
    OPC_JALR  = 7'b1100111, OPC_JAL      = 7'b1101111, OPC_SYSTEM = 7'b1110011;
  localparam logic [2:0] IMM_I = 3'd0, IMM_S = 3'd1, IMM_B = 3'd2, IMM_U = 3'd3, IMM_J = 3'd4;
  localparam logic [1:0] ASEL_RS1 = 2'd0, ASEL_PC = 2'd1;
  localparam logic [1:0] WB_ALU = 2'd0, WB_LINK = 2'd1, WB_IMM = 2'd2;
  localparam logic [3:0] ALU_ADD = 4'h0;

  logic aritmetika_sah, cabang_sah;
  assign aritmetika_sah = alu_dec_valid_i && !alu_dec_illegal_i;
  assign cabang_sah     = (funct3_i != 3'b010) && (funct3_i != 3'b011);

  always_comb begin
    imm_kind_o      = IMM_I;
    alu_operation_o = ALU_ADD;
    alu_a_sel_o     = ASEL_RS1;
    alu_b_sel_o     = 1'b0;
    wb_sel_o        = WB_ALU;
    rf_we_o         = 1'b0;
    is_branch_o     = 1'b0;
    is_jal_o        = 1'b0;
    is_jalr_o       = 1'b0;
    supported_o     = 1'b0;
    deferred_o      = 1'b0;
    illegal_o       = 1'b0;

    unique case (opcode_i)
      OPC_OP: begin
        supported_o = aritmetika_sah;
        illegal_o   = !aritmetika_sah;
        rf_we_o     = aritmetika_sah;
        if (aritmetika_sah) alu_operation_o = alu_dec_operation_i;
      end
      OPC_OP_IMM: begin
        alu_b_sel_o = 1'b1;                                          // B = immediate I
        supported_o = aritmetika_sah;
        illegal_o   = !aritmetika_sah;
        rf_we_o     = aritmetika_sah;
        if (aritmetika_sah) alu_operation_o = alu_dec_operation_i;
      end
      OPC_LUI: begin
        imm_kind_o = IMM_U; wb_sel_o = WB_IMM; rf_we_o = 1'b1; supported_o = 1'b1;
      end
      OPC_AUIPC: begin
        imm_kind_o = IMM_U; alu_a_sel_o = ASEL_PC; alu_b_sel_o = 1'b1; rf_we_o = 1'b1; supported_o = 1'b1;
      end
      OPC_JAL: begin
        imm_kind_o = IMM_J; is_jal_o = 1'b1; wb_sel_o = WB_LINK; rf_we_o = 1'b1; supported_o = 1'b1;
      end
      OPC_JALR: begin
        if (funct3_i == 3'b000) begin
          is_jalr_o = 1'b1; wb_sel_o = WB_LINK; rf_we_o = 1'b1; supported_o = 1'b1;
        end else illegal_o = 1'b1;
      end
      OPC_BRANCH: begin                                              // tidak pernah menulis rd
        imm_kind_o  = IMM_B;
        is_branch_o = cabang_sah;
        supported_o = cabang_sah;
        illegal_o   = !cabang_sah;
      end
      OPC_LOAD:  deferred_o = 1'b1;                                  // jalur memori: Bab 10
      OPC_STORE: begin imm_kind_o = IMM_S; deferred_o = 1'b1; end
      OPC_MISC_MEM, OPC_SYSTEM: deferred_o = 1'b1;
      default: illegal_o = 1'b1;
    endcase
  end
endmodule
