// Assertion temporal PC (HDS-PC). Dijalankan oleh Verilator.
module sva_pc (
  input logic        clk_i,
  input logic        rst_ni,
  input logic [31:0] next_pc_i,
  input logic [31:0] pc_o
);
  a_reset : assert property (@(posedge clk_i) !rst_ni |-> (pc_o == 32'h0)) else $error("SVA a_reset: PC tidak nol saat reset");
  a_terima : assert property (@(posedge clk_i) disable iff (!rst_ni) $past(rst_ni) |-> (pc_o == $past(next_pc_i))) else $error("SVA a_terima: PC bukan next PC tepi sebelumnya");
endmodule
