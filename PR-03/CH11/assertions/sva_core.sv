// Assertion keamanan inti satu siklus (buku 11.7, HDS-CORE-014, 015, 019..029). Dijalankan Verilator.
module sva_core (
  input logic        clk_i,
  input logic        rst_ni,
  input logic [31:0] imem_addr_o,
  input logic        mem_read_o,
  input logic        mem_write_o,
  input logic [3:0]  mem_wstrb_o,
  input logic        supported_o,
  input logic        deferred_o,
  input logic        illegal_o,
  input logic        access_misaligned_o,
  input logic        target_misaligned_o,
  input logic        commit_valid_o,
  input logic [31:0] commit_pc_o,
  input logic [31:0] commit_insn_o,
  input logic        commit_rd_we_o,
  input logic [4:0]  commit_rd_addr_o
);
  logic gagal_terima, is_load;
  assign gagal_terima = deferred_o || illegal_o || access_misaligned_o || target_misaligned_o;
  assign is_load      = (commit_insn_o[6:0] == 7'b0000011);
  default clocking @(posedge clk_i); endclocking

  a_status_onehot0   : assert property (disable iff (!rst_ni) $onehot({supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o})) else $error("SVA a_status_onehot0: status akhir tidak tepat satu");
  a_no_bad_rf_commit : assert property (gagal_terima |-> !commit_rd_we_o) else $error("SVA a_no_bad_rf_commit: register ditulis oleh instruksi yang ditolak");
  a_no_bad_store     : assert property (gagal_terima |-> !mem_write_o && !mem_read_o) else $error("SVA a_no_bad_store: memori diakses instruksi yang ditolak");
  a_store_no_rf      : assert property (mem_write_o |-> !commit_rd_we_o) else $error("SVA a_store_no_rf: store menulis register");
  a_store_strobe     : assert property (mem_write_o |-> mem_wstrb_o != 4'b0000) else $error("SVA a_store_strobe: store tanpa strobe");
  a_load_x0          : assert property (mem_read_o && commit_rd_addr_o == 5'd0 |-> !commit_rd_we_o) else $error("SVA a_load_x0: load ke x0 menulis register");
  a_load_baca        : assert property (disable iff (!rst_ni) is_load && supported_o |-> mem_read_o) else $error("SVA a_load_baca: load sah tanpa permintaan baca");
  a_supported_commits: assert property (supported_o |-> commit_valid_o) else $error("SVA a_supported_commits: diterima tetapi tidak commit");
  a_pc_fetch         : assert property (commit_pc_o == imem_addr_o) else $error("SVA a_pc_fetch: PC jejak bukan PC fetch");
  a_berhenti         : assert property (disable iff (!rst_ni) gagal_terima |=> imem_addr_o == $past(imem_addr_o)) else $error("SVA a_berhenti: PC maju pada status yang tidak ditangani");
  a_pc_rata          : assert property (imem_addr_o[1:0] == 2'b00) else $error("SVA a_pc_rata: PC tidak kelipatan 4");
  a_reset_diam       : assert property (!rst_ni |-> !commit_valid_o && !mem_write_o && !commit_rd_we_o) else $error("SVA a_reset_diam: ada efek selama reset");
endmodule
