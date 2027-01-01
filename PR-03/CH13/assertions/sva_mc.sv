// Assertion temporal inti multi-cycle (Listing 13.6, HDS-MC-002..024, 043). Dijalankan Verilator.
module sva_mc (
  input logic        clk_i,
  input logic        rst_ni,
  input logic [2:0]  state_o,
  input logic [31:0] imem_addr_o,
  input logic [31:0] instr_q,
  input logic        is_memory_i,
  input logic        rf_we,
  input logic        pc_we,
  input logic        mem_read_o,
  input logic        mem_write_o,
  input logic        retire_o,
  input logic        supported_o,
  input logic        deferred_o,
  input logic        illegal_o,
  input logic        access_misaligned_o,
  input logic        target_misaligned_o
);
  localparam logic [2:0] F = 3'd0, D = 3'd1, X = 3'd2, M = 3'd3, C = 3'd4;
  default clocking @(posedge clk_i); endclocking
  default disable iff (!rst_ni);

  a_efek_di_commit : assert property (state_o != C |-> !rf_we && !mem_write_o && !pc_we) else $error("SVA a_efek_di_commit: efek arsitektur sebelum COMMIT");
  a_instr_diam     : assert property (state_o inside {D, X, M} |=> $stable(instr_q)) else $error("SVA a_instr_diam: instruksi yang ditangkap berubah");
  a_pc_diam        : assert property (state_o != C |=> $stable(imem_addr_o)) else $error("SVA a_pc_diam: PC berubah sebelum COMMIT");
  a_lewat_memory   : assert property (state_o == X && is_memory_i |=> state_o == M) else $error("SVA a_lewat_memory: load/store melewati MEMORY");
  a_non_memori     : assert property (state_o == X && !is_memory_i |=> state_o == C) else $error("SVA a_non_memori: non-memori tidak langsung COMMIT");
  a_commit_fetch   : assert property (state_o == C |=> state_o == F) else $error("SVA a_commit_fetch: COMMIT tidak kembali ke FETCH");
  a_fetch_decode   : assert property (state_o == F |=> state_o == D || state_o > C) else $error("SVA a_fetch_decode: FETCH tidak ke DECODE");
  // force di testbench menahan kode asing satu siklus lebih lama, karena itu "state_o > C" boleh berulang
  a_state_asing    : assert property (state_o > C |=> state_o > C || (retire_o && illegal_o)) else $error("SVA a_state_asing: kode state asing tidak dilaporkan");
  a_satu_status    : assert property (retire_o |-> $onehot({supported_o, deferred_o, illegal_o, access_misaligned_o, target_misaligned_o})) else $error("SVA a_satu_status: status commit tidak tepat satu");
  a_baca_memory    : assert property (mem_read_o |-> state_o == M) else $error("SVA a_baca_memory: load membaca di luar MEMORY");
  a_maks_lima      : assert property (state_o == F |-> ##[2:4] retire_o) else $error("SVA a_maks_lima: instruksi lebih dari lima siklus");
endmodule
