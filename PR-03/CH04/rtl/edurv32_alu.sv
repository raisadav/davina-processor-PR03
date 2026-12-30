// RTL4-005: ALU EduRV-32 32 bit (listing buku 4.5.2). INTERFACE DAN KODE OPERASI DIBEKUKAN setelah Bab 4.
module edurv32_alu (
  input  logic [31:0] a_i,
  input  logic [31:0] b_i,
  input  logic [3:0]  operation_i,
  output logic [31:0] result_o,
  output logic        zero_o,
  output logic        negative_o,
  output logic        carry_o,
  output logic        overflow_o,
  output logic        illegal_o
);
  localparam logic [3:0]
    ALU_ADD  = 4'h0,
    ALU_SUB  = 4'h1,
    ALU_AND  = 4'h2,
    ALU_OR   = 4'h3,
    ALU_XOR  = 4'h4,
    ALU_SLL  = 4'h5,
    ALU_SRL  = 4'h6,
    ALU_SRA  = 4'h7,
    ALU_SLT  = 4'h8,
    ALU_SLTU = 4'h9;

  logic [32:0] arithmetic;
  logic [31:0] b_effective;
  logic        subtract;
  logic        add_overflow;
  logic        sub_overflow;

  always_comb begin
    result_o   = 32'b0;
    carry_o    = 1'b0;
    overflow_o = 1'b0;
    illegal_o  = 1'b0;

    subtract    = (operation_i == ALU_SUB);
    b_effective = b_i ^ {32{subtract}};
    arithmetic  = {1'b0, a_i} + {1'b0, b_effective} + {32'b0, subtract};

    add_overflow = ~(a_i[31] ^ b_i[31]) & (a_i[31] ^ arithmetic[31]);
    sub_overflow =  (a_i[31] ^ b_i[31]) & (a_i[31] ^ arithmetic[31]);

    unique case (operation_i)
      ALU_ADD: begin
        result_o   = arithmetic[31:0];
        carry_o    = arithmetic[32];
        overflow_o = add_overflow;
      end
      ALU_SUB: begin
        result_o   = arithmetic[31:0];
        carry_o    = arithmetic[32];
        overflow_o = sub_overflow;
      end
      ALU_AND:  result_o = a_i & b_i;
      ALU_OR:   result_o = a_i | b_i;
      ALU_XOR:  result_o = a_i ^ b_i;
      ALU_SLL:  result_o = a_i << b_i[4:0];
      ALU_SRL:  result_o = a_i >> b_i[4:0];
      ALU_SRA:  result_o = $signed(a_i) >>> b_i[4:0];
      ALU_SLT:  result_o = {31'b0, ($signed(a_i) < $signed(b_i))};
      ALU_SLTU: result_o = {31'b0, (a_i < b_i)};
      default: begin
        result_o   = 32'b0;
        carry_o    = 1'b0;
        overflow_o = 1'b0;
        illegal_o  = 1'b1;
      end
    endcase
  end

  assign zero_o     = (result_o == 32'b0);
  assign negative_o = result_o[31];
endmodule
