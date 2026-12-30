// RTL6-001: pengekstrak field tetap RV32I. Murni irisan kombinasional, tidak menilai legalitas.
module edurv32_instruction_fields (
  input  logic [31:0] instruction_i,
  output logic [6:0]  opcode_o,
  output logic [4:0]  rd_o,
  output logic [2:0]  funct3_o,
  output logic [4:0]  rs1_o,
  output logic [4:0]  rs2_o,
  output logic [6:0]  funct7_o
);
  assign opcode_o = instruction_i[6:0];
  assign rd_o     = instruction_i[11:7];
  assign funct3_o = instruction_i[14:12];
  assign rs1_o    = instruction_i[19:15];
  assign rs2_o    = instruction_i[24:20];
  assign funct7_o = instruction_i[31:25];
endmodule
