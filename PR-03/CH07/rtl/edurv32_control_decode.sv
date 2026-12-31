// Pengenal tiga kelas alur kontrol dari opcode. Kelas lain: semua nol.
module edurv32_control_decode (
  input  logic [6:0] opcode_i,
  output logic       is_branch_o,
  output logic       is_jal_o,
  output logic       is_jalr_o
);
  assign is_branch_o = (opcode_i == 7'b1100011);
  assign is_jal_o    = (opcode_i == 7'b1101111);
  assign is_jalr_o   = (opcode_i == 7'b1100111);
endmodule
