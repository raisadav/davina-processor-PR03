// Invariant ALU (buku 4.7). Diperiksa pada tepi naik cek_i, sesudah keluaran stabil.
module edurv32_alu_invariants (
  input logic        cek_i,
  input logic [3:0]  operation_i,
  input logic [31:0] result_o,
  input logic        zero_o,
  input logic        negative_o,
  input logic        carry_o,
  input logic        overflow_o,
  input logic        illegal_o
);
  task automatic langgar(input string nama);
    $display("FAIL t=%0t invariant %s: op=%h r=%h z=%b n=%b c=%b v=%b ill=%b", $time, nama,
             operation_i, result_o, zero_o, negative_o, carry_o, overflow_o, illegal_o);
    $fatal(1, "invariant ALU dilanggar");
  endtask

  always @(posedge cek_i) begin
    i_zero     : assert (zero_o === (result_o == 32'b0)) else langgar("zero");
    i_negative : assert (negative_o === result_o[31])    else langgar("negative");
    i_ilegal   : assert (illegal_o === (operation_i >= 4'hA)) else langgar("illegal");
    if (operation_i >= 4'hA)
      i_aman   : assert ({result_o, carry_o, overflow_o} === 34'b0) else langgar("hasil aman");
    if (operation_i >= 4'h2)
      i_status : assert ({carry_o, overflow_o} === 2'b00) else langgar("status non-aritmetika");
    if (operation_i == 4'h8 || operation_i == 4'h9)
      i_biner  : assert (result_o <= 32'd1) else langgar("hasil banding 0/1");
  end
endmodule
