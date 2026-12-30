// RTL4-004: unit geser dan banding. Memakai kode ALU yang sama dengan Tabel 4.8 (5..9).
module edurv32_shift_compare (
  input  logic [31:0] a_i,
  input  logic [31:0] b_i,
  input  logic [3:0]  operation_i,
  output logic [31:0] result_o,
  output logic        valid_o
);
  always_comb begin
    result_o = 32'b0;
    valid_o  = 1'b1;
    unique case (operation_i)
      4'h5:    result_o = a_i << b_i[4:0];                          // SLL
      4'h6:    result_o = a_i >> b_i[4:0];                          // SRL
      4'h7:    result_o = $signed(a_i) >>> b_i[4:0];                // SRA
      4'h8:    result_o = {31'b0, $signed(a_i) < $signed(b_i)};     // SLT
      4'h9:    result_o = {31'b0, a_i < b_i};                       // SLTU
      default: valid_o  = 1'b0;
    endcase
  end
endmodule
