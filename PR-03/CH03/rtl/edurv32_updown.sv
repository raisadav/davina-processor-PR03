// RTL3-004: pencacah naik/turun. Prioritas: reset > enable > arah (up_i=1 naik). Modulo di kedua batas.
module edurv32_updown #(
  parameter int unsigned WIDTH = 4
) (
  input  logic             clk_i,
  input  logic             reset_i,
  input  logic             enable_i,
  input  logic             up_i,
  output logic [WIDTH-1:0] count_o
);
  logic [WIDTH-1:0] langkah;
  assign langkah = up_i ? WIDTH'(1) : '1;       // '1 = -1 dalam two's complement

  always_ff @(posedge clk_i) begin
    if (reset_i)       count_o <= '0;
    else if (enable_i) count_o <= count_o + langkah;
  end
endmodule
