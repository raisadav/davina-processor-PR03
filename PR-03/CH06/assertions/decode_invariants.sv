// Invariant field dan immediate (HDS-DEC-008..010). Diperiksa pada tepi naik cek_i, sesudah keluaran stabil.
module decode_invariants (
  input logic        cek_i,
  input logic [31:0] instruction_i,
  input logic [2:0]  imm_kind_i,
  input logic [31:0] imm_o,
  input logic        illegal_kind_o
);
  task automatic langgar(input string nama);
    $display("FAIL t=%0t invariant %s: instr=%h jenis=%0d imm=%h", $time, nama, instruction_i, imm_kind_i, imm_o);
    $fatal(1, "invariant decode dilanggar");
  endtask
  always @(posedge cek_i) begin
    if (imm_kind_i == 3'd2 || imm_kind_i == 3'd4)
      i_rata   : assert (imm_o[0] === 1'b0) else langgar("bit 0 immediate B/J harus nol");
    if (imm_kind_i <= 3'd4)
      i_tanda  : assert (imm_o[31] === instruction_i[31]) else langgar("tanda immediate harus instruction[31]");
    if (imm_kind_i == 3'd3)
      i_rendah : assert (imm_o[11:0] === 12'b0) else langgar("12 bit rendah immediate U harus nol");
    i_jenis    : assert (illegal_kind_o === (imm_kind_i > 3'd4)) else langgar("jenis ilegal");
  end
endmodule
