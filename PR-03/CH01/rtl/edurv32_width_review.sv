// RTL01-003: lima potongan RTL yang SUDAH diperbaiki. Versi cacatnya ada di uji.py (mutan F1..F5).
module edurv32_width_review (
  input  logic [7:0]  a_i,
  input  logic [7:0]  b_i,
  input  logic [3:0]  count_i,
  output logic [8:0]  sum_o,        // F1: pemotongan implisit
  output logic [31:0] ext_o,        // F2: ekstensi yang tidak dimaksud
  output logic        less_o,       // F3: campuran signed dan unsigned
  output logic        wrap_o,       // F4: konstanta tanpa ukuran
  output logic [15:0] prod_o        // F5: tujuan lebih sempit dari hasil antara
);
  logic [15:0] antara;

  assign sum_o  = {1'b0, a_i} + {1'b0, b_i};
  assign ext_o  = {{24{a_i[7]}}, a_i};
  assign less_o = $signed(a_i) < $signed(b_i);
  assign wrap_o = (count_i + 4'd1) == 4'd0;
  assign antara = {8'b0, a_i} * {8'b0, b_i};
  assign prod_o = antara;
endmodule
