// Invariant HDS-CF. Diperiksa pada tepi naik cek_i, sesudah keluaran stabil.
module control_flow_invariants (
  input logic        cek_i,
  input logic [31:0] pc_i,
  input logic [31:0] next_pc_o,
  input logic [31:0] link_o,
  input logic        is_branch_i,
  input logic        is_jal_i,
  input logic        is_jalr_i,
  input logic        redirect_o,
  input logic        target_misaligned_o,
  input logic        illegal_o
);
  task automatic langgar(input string nama);
    $display("FAIL t=%0t invariant %s: pc=%h next=%h link=%h kelas=%b%b%b redirect=%b misaligned=%b illegal=%b", $time, nama, pc_i, next_pc_o, link_o,
             is_branch_i, is_jal_i, is_jalr_i, redirect_o, target_misaligned_o, illegal_o);
    $fatal(1, "invariant alur kontrol dilanggar");
  endtask
  always @(posedge cek_i) begin
    i_link    : assert (link_o === pc_i + 32'd4) else langgar("link harus PC+4");
    i_urut    : assert (redirect_o || next_pc_o === pc_i + 32'd4) else langgar("tanpa redirect next PC harus PC+4");
    i_ilegal  : assert (!illegal_o || !redirect_o) else langgar("kontrol ilegal tidak boleh redirect");
    i_mis     : assert (target_misaligned_o === (redirect_o && next_pc_o[1:0] != 2'b00)) else langgar("misaligned harus tepat saat redirect ke alamat tak rata");
    i_jalr    : assert (!(is_jalr_i && redirect_o) || !next_pc_o[0]) else langgar("bit 0 target JALR harus nol");
    i_kelas   : assert ($onehot0({is_branch_i, is_jal_i, is_jalr_i}) || illegal_o) else langgar("kelas ganda harus ilegal");
  end
endmodule
