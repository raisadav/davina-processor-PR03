// Bab 0: gerbang AND dua masukan (listing buku 0.5.2)
module and_gate (
  input  logic a_i,
  input  logic b_i,
  output logic y_o
);
  assign y_o = a_i & b_i;
endmodule
