// RTL7-002: enam relasi cabang RV32I. funct3 010 dan 011 bukan cabang: taken 0, illegal 1.
module edurv32_branch_compare (
  input  logic [31:0] rs1_i,
  input  logic [31:0] rs2_i,
  input  logic [2:0]  funct3_i,
  output logic        taken_o,
  output logic        illegal_o
);
  logic sama, kurang_signed, kurang_unsigned;

  assign sama            = (rs1_i == rs2_i);
  assign kurang_signed   = ($signed(rs1_i) < $signed(rs2_i));
  assign kurang_unsigned = (rs1_i < rs2_i);

  always_comb begin
    taken_o   = 1'b0;
    illegal_o = 1'b0;
    unique case (funct3_i)
      3'b000:  taken_o = sama;               // BEQ
      3'b001:  taken_o = !sama;              // BNE
      3'b100:  taken_o = kurang_signed;      // BLT
      3'b101:  taken_o = !kurang_signed;     // BGE
      3'b110:  taken_o = kurang_unsigned;    // BLTU
      3'b111:  taken_o = !kurang_unsigned;   // BGEU
      default: illegal_o = 1'b1;
    endcase
  end
endmodule
