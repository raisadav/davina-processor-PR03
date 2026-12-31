// RTL8-003: sumber writeback. 0 = hasil ALU, 1 = PC+4 (link), 2 = immediate (LUI). Kode 3 dicadangkan: nol aman dan illegal_o = 1.
module edurv32_wb_select (
  input  logic [31:0] alu_result_i,
  input  logic [31:0] pc_i,
  input  logic [31:0] imm_i,
  input  logic [1:0]  wb_sel_i,
  output logic [31:0] wb_data_o,
  output logic        illegal_o
);
  localparam logic [1:0] WB_ALU = 2'd0, WB_LINK = 2'd1, WB_IMM = 2'd2;

  always_comb begin
    wb_data_o = 32'b0;
    illegal_o = 1'b0;
    unique case (wb_sel_i)
      WB_ALU:  wb_data_o = alu_result_i;
      WB_LINK: wb_data_o = pc_i + 32'd4;
      WB_IMM:  wb_data_o = imm_i;
      default: illegal_o = 1'b1;
    endcase
  end
endmodule
