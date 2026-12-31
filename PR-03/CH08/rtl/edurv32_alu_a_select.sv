// RTL8-001: sumber operand A. 0 = rs1, 1 = PC. Kode 2 dan 3 ilegal: nol aman dan illegal_o = 1.
module edurv32_alu_a_select (
  input  logic [31:0] rs1_data_i,
  input  logic [31:0] pc_i,
  input  logic [1:0]  alu_a_sel_i,
  output logic [31:0] alu_a_o,
  output logic        illegal_o
);
  localparam logic [1:0] ASEL_RS1 = 2'd0, ASEL_PC = 2'd1;

  always_comb begin
    alu_a_o   = 32'b0;
    illegal_o = 1'b0;
    unique case (alu_a_sel_i)
      ASEL_RS1: alu_a_o = rs1_data_i;
      ASEL_PC:  alu_a_o = pc_i;
      default:  illegal_o = 1'b1;
    endcase
  end
endmodule
