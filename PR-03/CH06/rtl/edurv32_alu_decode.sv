// RTL6-003/004: decode aritmetika OP dan OP-IMM ke kode ALU beku Bab 4.
//   valid_o   : kombinasi aritmetika yang sah
//   illegal_o : opcode OP/OP-IMM dengan funct3/funct7 yang tidak sah
//   opcode lain: valid_o = illegal_o = 0 (bukan urusan blok ini)
module edurv32_alu_decode (
  input  logic [6:0] opcode_i,
  input  logic [2:0] funct3_i,
  input  logic [6:0] funct7_i,
  output logic [3:0] alu_operation_o,
  output logic       operand_b_is_imm_o,
  output logic       valid_o,
  output logic       illegal_o
);
  localparam logic [6:0] OPC_OP = 7'b0110011, OPC_OP_IMM = 7'b0010011;
  localparam logic [6:0] F7_DASAR = 7'b0000000, F7_ALT = 7'b0100000;
  localparam logic [3:0]
    ALU_ADD = 4'h0, ALU_SUB = 4'h1, ALU_AND = 4'h2, ALU_OR  = 4'h3, ALU_XOR  = 4'h4,
    ALU_SLL = 4'h5, ALU_SRL = 4'h6, ALU_SRA = 4'h7, ALU_SLT = 4'h8, ALU_SLTU = 4'h9;

  always_comb begin
    alu_operation_o    = ALU_ADD;
    operand_b_is_imm_o = 1'b0;
    valid_o            = 1'b0;
    illegal_o          = 1'b0;

    if (opcode_i == OPC_OP) begin
      unique case ({funct7_i, funct3_i})
        {F7_DASAR, 3'b000}: begin valid_o = 1'b1; alu_operation_o = ALU_ADD;  end
        {F7_ALT,   3'b000}: begin valid_o = 1'b1; alu_operation_o = ALU_SUB;  end
        {F7_DASAR, 3'b111}: begin valid_o = 1'b1; alu_operation_o = ALU_AND;  end
        {F7_DASAR, 3'b110}: begin valid_o = 1'b1; alu_operation_o = ALU_OR;   end
        {F7_DASAR, 3'b100}: begin valid_o = 1'b1; alu_operation_o = ALU_XOR;  end
        {F7_DASAR, 3'b001}: begin valid_o = 1'b1; alu_operation_o = ALU_SLL;  end
        {F7_DASAR, 3'b101}: begin valid_o = 1'b1; alu_operation_o = ALU_SRL;  end
        {F7_ALT,   3'b101}: begin valid_o = 1'b1; alu_operation_o = ALU_SRA;  end
        {F7_DASAR, 3'b010}: begin valid_o = 1'b1; alu_operation_o = ALU_SLT;  end
        {F7_DASAR, 3'b011}: begin valid_o = 1'b1; alu_operation_o = ALU_SLTU; end
        default:            illegal_o = 1'b1;
      endcase
    end else if (opcode_i == OPC_OP_IMM) begin
      operand_b_is_imm_o = 1'b1;
      unique case (funct3_i)
        3'b000: begin valid_o = 1'b1; alu_operation_o = ALU_ADD;  end    // ADDI
        3'b010: begin valid_o = 1'b1; alu_operation_o = ALU_SLT;  end    // SLTI
        3'b011: begin valid_o = 1'b1; alu_operation_o = ALU_SLTU; end    // SLTIU
        3'b100: begin valid_o = 1'b1; alu_operation_o = ALU_XOR;  end    // XORI
        3'b110: begin valid_o = 1'b1; alu_operation_o = ALU_OR;   end    // ORI
        3'b111: begin valid_o = 1'b1; alu_operation_o = ALU_AND;  end    // ANDI
        3'b001:                                                          // SLLI
          if (funct7_i == F7_DASAR) begin valid_o = 1'b1; alu_operation_o = ALU_SLL; end
          else illegal_o = 1'b1;
        3'b101:                                                          // SRLI, SRAI
          if (funct7_i == F7_DASAR)    begin valid_o = 1'b1; alu_operation_o = ALU_SRL; end
          else if (funct7_i == F7_ALT) begin valid_o = 1'b1; alu_operation_o = ALU_SRA; end
          else illegal_o = 1'b1;
        default: illegal_o = 1'b1;
      endcase
    end
  end
endmodule
