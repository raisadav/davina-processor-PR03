// Assertion keamanan pipeline (Listing 14.8, HDS-PL-003..006, 025..035). Dijalankan Verilator.
// Antrean PC di sini hanya untuk verifikasi: token yang di-fetch harus commit dengan urutan yang sama.
module sva_pl (
  input logic        clk_i,
  input logic        rst_ni,
  input logic        if_valid,
  input logic        load_read,
  input logic [31:0] imem_addr_o,
  input logic [4:0]  occupancy_o,
  input logic        retire_o,
  input logic [4:0]  commit_status_o,
  input logic [31:0] commit_pc_o,
  input logic        commit_rd_we_o,
  input logic [4:0]  commit_rd_addr_o,
  input logic        mem_write_o,
  input logic [3:0]  mem_wstrb_o
);
  logic [31:0] antre [0:7];
  logic [2:0]  masuk, keluar;
  always_ff @(posedge clk_i or negedge rst_ni)
    if (!rst_ni) begin masuk <= 3'd0; keluar <= 3'd0; end
    else begin
      if (if_valid) begin antre[masuk] <= imem_addr_o; masuk <= masuk + 3'd1; end
      if (occupancy_o[0]) keluar <= keluar + 3'd1;
    end
  default clocking @(posedge clk_i); endclocking

  a_invalid_diam : assert property (!occupancy_o[0] |-> !commit_rd_we_o && !mem_write_o && !retire_o) else $error("SVA a_invalid_diam: slot WB kosong mengubah state");
  a_reset_diam   : assert property (!rst_ni |-> occupancy_o[3:0] == 4'b0 && !commit_rd_we_o && !mem_write_o) else $error("SVA a_reset_diam: masih ada wewenang saat reset");
  a_urut         : assert property (disable iff (!rst_ni) occupancy_o[0] |-> commit_pc_o == antre[keluar]) else $error("SVA a_urut: urutan commit berbeda dari urutan fetch");
  a_geser        : assert property (disable iff (!rst_ni) 1'b1 |=> occupancy_o[3:0] == $past(occupancy_o[4:1])) else $error("SVA a_geser: valid tidak maju satu tahap");
  a_status       : assert property (disable iff (!rst_ni) retire_o |-> $onehot(commit_status_o)) else $error("SVA a_status: status commit tidak tepat satu");
  a_ditolak      : assert property (disable iff (!rst_ni) retire_o && !commit_status_o[4] |-> !commit_rd_we_o && !mem_write_o) else $error("SVA a_ditolak: instruksi ditolak tetap berefek");
  a_henti        : assert property (disable iff (!rst_ni) retire_o && !commit_status_o[4] |=> !retire_o && !if_valid) else $error("SVA a_henti: masih ada commit atau fetch sesudah instruksi ditolak");
  a_x0           : assert property (commit_rd_we_o |-> commit_rd_addr_o != 5'd0) else $error("SVA a_x0: x0 ditulis");
  a_store_strobe : assert property (mem_write_o |-> mem_wstrb_o != 4'b0) else $error("SVA a_store_strobe: store tanpa strobe");
  a_port_tunggal : assert property (disable iff (!rst_ni) !(load_read && mem_write_o)) else $error("SVA a_port_tunggal: load dan store berebut port, program di luar profil");
endmodule
