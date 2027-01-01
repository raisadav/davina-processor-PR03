// Memori data pengajaran: baca kombinasional, tulis per byte pada tepi naik (buku 11.5, kontrak port Bab 10).
module edurv32_dmem_model #(parameter int WORDS = 4096) (
  input  logic        clk_i,
  input  logic [31:0] addr_i,
  input  logic        read_i,
  input  logic        write_i,
  input  logic [31:0] wdata_i,
  input  logic [3:0]  wstrb_i,
  output logic [31:0] rdata_o
);
  localparam int AW = $clog2(WORDS);
  logic [31:0] words [0:WORDS-1];
  assign rdata_o = read_i ? words[addr_i[AW+1:2]] : 32'b0;
  always @(posedge clk_i)
    if (write_i) for (int i = 0; i < 4; i++) if (wstrb_i[i]) words[addr_i[AW+1:2]][8*i +: 8] <= wdata_i[8*i +: 8];
endmodule
