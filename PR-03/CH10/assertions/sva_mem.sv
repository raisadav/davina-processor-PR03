// Assertion slice memori Bab 10 (HDS-MEM-014..027, ADR-MEM-002). Dijalankan oleh Verilator.
module sva_mem (
  input logic        clk_i,
  input logic        rst_ni,
  input logic [31:0] instruction_i,
  input logic [4:0]  rd_i,
  input logic [31:0] pc_o,
  input logic [31:0] next_pc_o,
  input logic [31:0] alu_result_o,
  input logic [31:0] rs1_data_o,
  input logic        mem_read_o,
  input logic        mem_write_o,
  input logic [3:0]  mem_wstrb_o,
  input logic        is_load_o,
  input logic        is_store_o,
  input logic [1:0]  size_o,
  input logic [1:0]  wb_sel_o,
  input logic        load_commit_o,
  input logic        rf_we_o,
  input logic        supported_o,
  input logic        deferred_o,
  input logic        illegal_o,
  input logic        access_misaligned_o,
  input logic        commit_o
);
  default clocking @(posedge clk_i); endclocking
  default disable iff (!rst_ni);

  a_eksklusif : assert property (!(mem_read_o && mem_write_o)) else $error("SVA a_eksklusif: baca dan tulis bersamaan");
  a_tahan     : assert property (access_misaligned_o |-> !mem_read_o && !mem_write_o && !load_commit_o && !rf_we_o && !commit_o) else $error("SVA a_tahan: akses misaligned tetap berefek");
  a_store_rf  : assert property (is_store_o |-> !rf_we_o) else $error("SVA a_store_rf: store menulis register");
  a_sw        : assert property (mem_write_o && size_o == 2'd2 |-> mem_wstrb_o == 4'b1111) else $error("SVA a_sw: SW tidak menulis empat byte");
  a_sh        : assert property (mem_write_o && size_o == 2'd1 |-> mem_wstrb_o == 4'b0011 || mem_wstrb_o == 4'b1100) else $error("SVA a_sh: strobe SH salah");
  a_sb        : assert property (mem_write_o && size_o == 2'd0 |-> $onehot(mem_wstrb_o)) else $error("SVA a_sb: SB tidak menulis tepat satu byte");
  a_load_x0   : assert property (is_load_o && supported_o |-> mem_read_o) else $error("SVA a_load_x0: load sah tidak membaca memori (rd=x%0d)", rd_i);
  a_ea        : assert property (is_load_o && supported_o |-> alu_result_o == rs1_data_o + {{20{instruction_i[31]}}, instruction_i[31:20]}) else $error("SVA a_ea: alamat efektif salah");
  a_kode3     : assert property (wb_sel_o != 2'd3) else $error("SVA a_kode3: kode writeback 3 dipakai");
  a_status    : assert property ($onehot({supported_o, deferred_o, illegal_o, access_misaligned_o})) else $error("SVA a_status: status akhir tidak tepat satu");
  a_maju      : assert property (commit_o |=> pc_o == $past(next_pc_o)) else $error("SVA a_maju: PC tidak mengikuti next PC");
  a_berhenti  : assert property (!commit_o |=> pc_o == $past(pc_o)) else $error("SVA a_berhenti: PC maju tanpa commit");
endmodule
