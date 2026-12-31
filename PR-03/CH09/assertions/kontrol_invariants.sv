// RTL9-002: sifat status dan commit (HDS-CTL-010..020). Diperiksa pada tepi naik cek_i. Tidak memakai oracle.
module kontrol_invariants (
  input logic       cek_i,
  input logic [6:0] opcode_i,
  input logic [2:0] funct3_i,
  input logic [2:0] imm_kind_o,
  input logic [1:0] alu_a_sel_o,
  input logic       alu_b_sel_o,
  input logic [1:0] wb_sel_o,
  input logic       rf_we_o,
  input logic       is_branch_o,
  input logic       is_jal_o,
  input logic       is_jalr_o,
  input logic       supported_o,
  input logic       deferred_o,
  input logic       illegal_o
);
  task automatic langgar(input string nama);
    $display("FAIL t=%0t invariant %s: opcode=%b f3=%b sup/def/ill=%b%b%b we=%b wb=%0d kelas=%b%b%b", $time, nama, opcode_i, funct3_i, supported_o, deferred_o, illegal_o, rf_we_o, wb_sel_o,
             is_branch_o, is_jal_o, is_jalr_o);
    $fatal(1, "invariant kontrol dilanggar");
  endtask
  wire sah_rv32i = (opcode_i == 7'b0000011) || (opcode_i == 7'b0100011) || (opcode_i == 7'b0001111) || (opcode_i == 7'b1110011);
  always @(posedge cek_i) begin
    p_satu_status : assert ($onehot({supported_o, deferred_o, illegal_o})) else langgar("p_satu_status");
    p_tanpa_tulis : assert (!(deferred_o || illegal_o) || !rf_we_o) else langgar("p_tanpa_tulis");
    p_branch      : assert (opcode_i != 7'b1100011 || !rf_we_o) else langgar("p_branch");
    p_link        : assert (!(is_jal_o || is_jalr_o) || (wb_sel_o == 2'd1 && rf_we_o)) else langgar("p_link");
    p_opimm       : assert (!(opcode_i == 7'b0010011 && supported_o) || alu_b_sel_o) else langgar("p_opimm");
    p_tunda       : assert (!sah_rv32i || (deferred_o && !illegal_o)) else langgar("p_tunda");
    p_selector    : assert (alu_a_sel_o < 2'd2 && wb_sel_o != 2'd3 && imm_kind_o < 3'd5) else langgar("p_selector");
    p_alur        : assert ($onehot0({is_branch_o, is_jal_o, is_jalr_o})) else langgar("p_alur");
    p_diketahui   : assert (!$isunknown({imm_kind_o, alu_a_sel_o, alu_b_sel_o, wb_sel_o, rf_we_o, supported_o, deferred_o, illegal_o})) else langgar("p_diketahui");
  end
endmodule
