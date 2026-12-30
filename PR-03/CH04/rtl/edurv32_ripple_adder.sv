// RTL4-002: penjumlah ripple-carry berparameter, tersusun dari full adder
module edurv32_ripple_adder #(
  parameter int unsigned WIDTH = 4
) (
  input  logic [WIDTH-1:0] a_i,
  input  logic [WIDTH-1:0] b_i,
  input  logic             carry_i,
  output logic [WIDTH-1:0] sum_o,
  output logic             carry_o
);
  /* verilator lint_off UNOPTFLAT */      // rantai carry memang melewati vektor ini bit demi bit, bukan loop
  logic [WIDTH:0] carry;
  /* verilator lint_on UNOPTFLAT */
  assign carry[0] = carry_i;

  for (genvar i = 0; i < WIDTH; i++) begin : g_bit
    edurv32_full_adder u_fa (
      .a_i     (a_i[i]),
      .b_i     (b_i[i]),
      .carry_i (carry[i]),
      .sum_o   (sum_o[i]),
      .carry_o (carry[i+1])
    );
  end
  assign carry_o = carry[WIDTH];
endmodule
