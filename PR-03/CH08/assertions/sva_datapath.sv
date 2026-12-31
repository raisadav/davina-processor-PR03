// Assertion rute dan commit datapath (HDS-DP). Dijalankan oleh Verilator.
module sva_datapath (
  input logic        clk_i,
  input logic [31:0] pc_i,
  input logic [31:0] imm_i,
  input logic [4:0]  rs1_addr_i,
  input logic [4:0]  rd_addr_i,
  input logic [1:0]  alu_a_sel_i,
  input logic        alu_b_sel_i,
  input logic [1:0]  wb_sel_i,
  input logic        rf_we_i,
  input logic [31:0] rs1_data_o,
  input logic [31:0] rs2_data_o,
  input logic [31:0] alu_a_o,
  input logic [31:0] alu_b_o,
  input logic [31:0] alu_result_o,
  input logic [31:0] wb_data_o,
  input logic        illegal_o
);
  a_a_rs1  : assert property (@(posedge clk_i) alu_a_sel_i == 2'd0 |-> alu_a_o == rs1_data_o) else $error("SVA a_a_rs1: ALU-A bukan rs1");
  a_a_pc   : assert property (@(posedge clk_i) alu_a_sel_i == 2'd1 |-> alu_a_o == pc_i) else $error("SVA a_a_pc: ALU-A bukan PC");
  a_b_rs2  : assert property (@(posedge clk_i) !alu_b_sel_i |-> alu_b_o == rs2_data_o) else $error("SVA a_b_rs2: ALU-B bukan rs2");
  a_b_imm  : assert property (@(posedge clk_i) alu_b_sel_i |-> alu_b_o == imm_i) else $error("SVA a_b_imm: ALU-B bukan immediate");
  a_wb_alu : assert property (@(posedge clk_i) wb_sel_i == 2'd0 |-> wb_data_o == alu_result_o) else $error("SVA a_wb_alu: writeback bukan hasil ALU");
  a_wb_link: assert property (@(posedge clk_i) wb_sel_i == 2'd1 |-> wb_data_o == pc_i + 32'd4) else $error("SVA a_wb_link: writeback bukan PC+4");
  a_wb_imm : assert property (@(posedge clk_i) wb_sel_i == 2'd2 |-> wb_data_o == imm_i) else $error("SVA a_wb_imm: writeback bukan immediate");
  a_ilegal : assert property (@(posedge clk_i) (alu_a_sel_i > 2'd1 || wb_sel_i == 2'd3) |-> illegal_o) else $error("SVA a_ilegal: selector ilegal tidak dilaporkan");
  a_x0     : assert property (@(posedge clk_i) rs1_addr_i == 5'd0 |-> rs1_data_o == 32'b0) else $error("SVA a_x0: x0 tidak nol");
  a_commit : assert property (@(posedge clk_i) rf_we_i && !illegal_o && rd_addr_i != 5'd0 |=> rs1_addr_i != $past(rd_addr_i) || rs1_data_o == $past(wb_data_o))
    else $error("SVA a_commit: hasil tidak masuk ke rd");
endmodule
