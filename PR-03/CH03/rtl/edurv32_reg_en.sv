// RTL3-002: register berparameter. Prioritas: reset sinkron aktif tinggi > enable > tahan.
module edurv32_reg_en #(
  parameter int unsigned WIDTH = 32
) (
  input  logic             clk_i,
  input  logic             reset_i,
  input  logic             enable_i,
  input  logic [WIDTH-1:0] d_i,
  output logic [WIDTH-1:0] q_o
);
  always_ff @(posedge clk_i) begin
    if (reset_i)       q_o <= '0;
    else if (enable_i) q_o <= d_i;
  end
endmodule
