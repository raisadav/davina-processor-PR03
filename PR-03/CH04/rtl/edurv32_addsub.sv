// RTL4-003: penjumlah/pengurang bersama. SUB = a + ~b + 1.
//   carry_o   : ADD = carry unsigned; SUB = 1 berarti TIDAK ada borrow
//   overflow_o: hasil signed di luar jangkauan
module edurv32_addsub #(
  parameter int unsigned WIDTH = 32
) (
  input  logic [WIDTH-1:0] a_i,
  input  logic [WIDTH-1:0] b_i,
  input  logic             subtract_i,
  output logic [WIDTH-1:0] result_o,
  output logic             carry_o,
  output logic             overflow_o
);
  logic [WIDTH-1:0] b_efektif;
  logic [WIDTH:0]   jumlah;

  assign b_efektif  = b_i ^ {WIDTH{subtract_i}};
  assign jumlah     = {1'b0, a_i} + {1'b0, b_efektif} + {{WIDTH{1'b0}}, subtract_i};
  assign result_o   = jumlah[WIDTH-1:0];
  assign carry_o    = jumlah[WIDTH];
  // Dengan b_efektif, satu rumus berlaku untuk ADD dan SUB.
  assign overflow_o = ~(a_i[WIDTH-1] ^ b_efektif[WIDTH-1]) & (a_i[WIDTH-1] ^ jumlah[WIDTH-1]);
endmodule
