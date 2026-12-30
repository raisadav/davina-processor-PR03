// Pustaka Bab 2: multiplexer 2 masukan, 32 bit (listing buku 2.1.2)
module edurv32_mux2_32 (
  input  logic [31:0] d0_i,
  input  logic [31:0] d1_i,
  input  logic        sel_i,
  output logic [31:0] y_o
);
  assign y_o = sel_i ? d1_i : d0_i;
endmodule
