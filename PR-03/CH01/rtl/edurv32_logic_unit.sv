// RTL01-001: unit logika satu bit, dilengkapi NAND, NOR, XNOR
module edurv32_logic_unit (
  input  logic a_i,
  input  logic b_i,
  output logic and_o,
  output logic or_o,
  output logic xor_o,
  output logic not_a_o,
  output logic nand_o,
  output logic nor_o,
  output logic xnor_o
);
  always_comb begin
    and_o   = a_i & b_i;
    or_o    = a_i | b_i;
    xor_o   = a_i ^ b_i;
    not_a_o = ~a_i;
    nand_o  = ~(a_i & b_i);
    nor_o   = ~(a_i | b_i);
    xnor_o  = ~(a_i ^ b_i);
  end
endmodule
