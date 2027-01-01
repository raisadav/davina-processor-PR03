// RTL14-001: satu batas tahap, valid dan payload bergerak bersama (HDS-PL-016..019, 031).
//   en_i = 1: keduanya diperbarui.   en_i = 0: keduanya ditahan.   reset: valid dicabut seketika.
//   valid = 0 berarti gelembung, apa pun isi payload-nya.
module edurv32_pipe_reg #(
  parameter int W = 32
) (
  input  logic         clk_i,
  input  logic         rst_ni,
  input  logic         en_i,
  input  logic         valid_i,
  input  logic [W-1:0] payload_i,
  output logic         valid_o,
  output logic [W-1:0] payload_o
);
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      valid_o   <= 1'b0;
      payload_o <= '0;
    end else if (en_i) begin
      valid_o   <= valid_i;
      payload_o <= payload_i;
    end
  end
endmodule
