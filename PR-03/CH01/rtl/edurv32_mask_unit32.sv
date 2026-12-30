// RTL01-002: unit mask 32 bit. op: 00=AND 01=OR 10=XOR 11=NOT a
module edurv32_mask_unit32 (
  input  logic [31:0] a_i,
  input  logic [31:0] b_i,
  input  logic [1:0]  op_i,
  output logic [31:0] result_o
);
  always_comb begin
    result_o = '0;
    unique case (op_i)
      2'b00:   result_o = a_i & b_i;
      2'b01:   result_o = a_i | b_i;
      2'b10:   result_o = a_i ^ b_i;
      2'b11:   result_o = ~a_i;
      default: result_o = '0;
    endcase
  end
endmodule
