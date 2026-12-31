// Assertion temporal slice eksekusi (HDS-CTL-017, 018, ADR-CTL-002). Dijalankan oleh Verilator.
module sva_exec (
  input logic        clk_i,
  input logic        rst_ni,
  input logic [31:0] instruction_i,
  input logic [31:0] pc_o,
  input logic [31:0] next_pc_o,
  input logic [31:0] wb_data_o,
  input logic        rf_we_o,
  input logic        is_branch_o,
  input logic        is_jal_o,
  input logic        is_jalr_o,
  input logic        supported_o,
  input logic        deferred_o,
  input logic        illegal_o,
  input logic        target_misaligned_o,
  input logic        commit_o
);
  a_maju    : assert property (@(posedge clk_i) disable iff (!rst_ni) $past(rst_ni) && $past(commit_o) |-> pc_o == $past(next_pc_o)) else $error("SVA a_maju: PC tidak mengikuti next PC");
  a_berhenti: assert property (@(posedge clk_i) disable iff (!rst_ni) $past(rst_ni) && !$past(commit_o) |-> pc_o == $past(pc_o)) else $error("SVA a_berhenti: PC maju tanpa commit");
  a_status  : assert property (@(posedge clk_i) disable iff (!rst_ni) $onehot0({supported_o, deferred_o})) else $error("SVA a_status: supported dan deferred bersamaan");
  a_commit  : assert property (@(posedge clk_i) disable iff (!rst_ni) commit_o |-> supported_o && !deferred_o && !illegal_o && !target_misaligned_o) else $error("SVA a_commit: commit tanpa hak");
  a_branch  : assert property (@(posedge clk_i) disable iff (!rst_ni) (instruction_i[6:0] == 7'b1100011) |-> !rf_we_o) else $error("SVA a_branch: cabang menulis register");
  a_link    : assert property (@(posedge clk_i) disable iff (!rst_ni) (is_jal_o || is_jalr_o) |-> wb_data_o == pc_o + 32'd4) else $error("SVA a_link: jump tidak menulis PC+4");
endmodule
