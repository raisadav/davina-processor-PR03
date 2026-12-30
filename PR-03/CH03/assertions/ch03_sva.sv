// Assertion temporal Bab 3 (SVA). Dijalankan oleh Verilator; Icarus belum mendukung |=> dan $past.
module sva_reg #(parameter int unsigned WIDTH = 32) (
  input logic clk_i, input logic reset_i, input logic enable_i,
  input logic [WIDTH-1:0] d_i, input logic [WIDTH-1:0] q_o
);
  a_reset : assert property (@(posedge clk_i) reset_i |=> q_o == '0)
    else $error("SVA a_reset: reset tidak menolkan register");
  a_tahan : assert property (@(posedge clk_i) disable iff (reset_i) !enable_i |=> $stable(q_o))
    else $error("SVA a_tahan: nilai berubah saat enable=0");
  a_tangkap : assert property (@(posedge clk_i) disable iff (reset_i) enable_i |=> q_o == $past(d_i))
    else $error("SVA a_tangkap: data siklus sebelumnya tidak tertangkap");
endmodule

module sva_hitung #(parameter int unsigned WIDTH = 4) (
  input logic clk_i, input logic reset_i, input logic enable_i, input logic up_i,
  input logic [WIDTH-1:0] count_o
);
  a_reset : assert property (@(posedge clk_i) reset_i |=> count_o == '0)
    else $error("SVA a_reset: reset tidak menolkan pencacah");
  a_tahan : assert property (@(posedge clk_i) disable iff (reset_i) !enable_i |=> $stable(count_o))
    else $error("SVA a_tahan: pencacah bergerak saat enable=0");
  a_naik : assert property (@(posedge clk_i) disable iff (reset_i) (enable_i && up_i) |=> count_o == WIDTH'($past(count_o) + 1))
    else $error("SVA a_naik: langkah naik salah");
  a_turun : assert property (@(posedge clk_i) disable iff (reset_i) (enable_i && !up_i) |=> count_o == WIDTH'($past(count_o) - 1))
    else $error("SVA a_turun: langkah turun salah");
endmodule

module sva_fsm3 (
  input logic clk_i, input logic reset_i, input logic start_i, input logic complete_i, input logic ack_i,
  input logic busy_o, input logic done_o, input logic [1:0] state_o
);
  a_reset : assert property (@(posedge clk_i) reset_i |=> state_o == 2'd0)
    else $error("SVA a_reset: reset tidak menuju IDLE");
  a_eksklusif : assert property (@(posedge clk_i) !(busy_o && done_o))
    else $error("SVA a_eksklusif: busy dan done aktif bersamaan");
  a_mulai : assert property (@(posedge clk_i) disable iff (reset_i) (state_o == 2'd0 && start_i) |=> state_o == 2'd1)
    else $error("SVA a_mulai: IDLE+start harus ke WORK");
  a_selesai : assert property (@(posedge clk_i) disable iff (reset_i) (state_o == 2'd1 && complete_i) |=> state_o == 2'd2)
    else $error("SVA a_selesai: WORK+complete harus ke DONE");
  a_ack : assert property (@(posedge clk_i) disable iff (reset_i) (state_o == 2'd2 && ack_i) |=> state_o == 2'd0)
    else $error("SVA a_ack: DONE+ack harus ke IDLE");
endmodule

module sva_sync2 (input logic clk_i, input logic reset_i, input logic async_i, input logic sync_o);
  a_reset : assert property (@(posedge clk_i) reset_i |=> sync_o == 1'b0)
    else $error("SVA a_reset: keluaran tidak nol setelah reset");
  a_latensi : assert property (@(posedge clk_i) disable iff (reset_i) !reset_i ##1 !reset_i |=> sync_o == $past(async_i, 2))
    else $error("SVA a_latensi: keluaran bukan masukan dua tepi sebelumnya");
endmodule

module sva_seq (
  input logic clk_i, input logic reset_i, input logic start_i, input logic load_complete_i, input logic execute_complete_i,
  input logic load_enable_o, input logic execute_enable_o, input logic done_o, input logic [2:0] state_o
);
  a_reset : assert property (@(posedge clk_i) reset_i |=> state_o == 3'd0)
    else $error("SVA a_reset: reset tidak menuju IDLE");
  a_onehot0 : assert property (@(posedge clk_i) $onehot0({load_enable_o, execute_enable_o, done_o}))
    else $error("SVA a_onehot0: lebih dari satu keluaran aktif");
  a_ke_execute : assert property (@(posedge clk_i) disable iff (reset_i) (state_o == 3'd1 && load_complete_i) |=> state_o == 3'd2)
    else $error("SVA a_ke_execute: LOAD+complete harus ke EXECUTE");
  a_done_satu : assert property (@(posedge clk_i) disable iff (reset_i) done_o |=> !done_o)
    else $error("SVA a_done_satu: DONE lebih dari satu siklus");
  a_pulih : assert property (@(posedge clk_i) disable iff (reset_i) (state_o > 3'd3) |=> state_o == 3'd0)
    else $error("SVA a_pulih: kode ilegal tidak pulih ke IDLE");
endmodule
