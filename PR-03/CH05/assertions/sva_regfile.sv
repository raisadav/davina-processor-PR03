// Assertion temporal register file (HDS-RF-003, 004, 006, 007, 009). Dijalankan oleh Verilator.
module sva_regfile (
  input logic        clk_i,
  input logic [4:0]  raddr1_i,
  input logic [4:0]  raddr2_i,
  input logic [31:0] rdata1_o,
  input logic [31:0] rdata2_o,
  input logic        we_i,
  input logic [4:0]  waddr_i,
  input logic [31:0] wdata_i
);
  a_x0_port1 : assert property (@(posedge clk_i) (raddr1_i == 5'd0) |-> (rdata1_o == 32'b0))
    else $error("SVA a_x0_port1: x0 tidak nol di port 1");
  a_x0_port2 : assert property (@(posedge clk_i) (raddr2_i == 5'd0) |-> (rdata2_o == 32'b0))
    else $error("SVA a_x0_port2: x0 tidak nol di port 2");
  a_tulis1 : assert property (@(posedge clk_i) (we_i && waddr_i != 5'd0) |=> (raddr1_i != $past(waddr_i)) || (rdata1_o == $past(wdata_i)))
    else $error("SVA a_tulis1: data yang ditulis tidak terbaca di port 1");
  a_tulis2 : assert property (@(posedge clk_i) (we_i && waddr_i != 5'd0) |=> (raddr2_i != $past(waddr_i)) || (rdata2_o == $past(wdata_i)))
    else $error("SVA a_tulis2: data yang ditulis tidak terbaca di port 2");
  a_tahan : assert property (@(posedge clk_i) !we_i |=> (raddr1_i != $past(raddr1_i)) || (rdata1_o == $past(rdata1_o)))
    else $error("SVA a_tahan: isi berubah tanpa write enable");
  a_sama : assert property (@(posedge clk_i) (raddr1_i == raddr2_i) |-> (rdata1_o == rdata2_o))
    else $error("SVA a_sama: dua port berbeda untuk alamat yang sama");
endmodule
