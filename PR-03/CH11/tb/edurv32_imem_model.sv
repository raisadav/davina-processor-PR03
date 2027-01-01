// Memori instruksi pengajaran tanpa wait state (buku 11.5). Model verifikasi, bukan makro memori.
module edurv32_imem_model #(parameter int WORDS = 256) (
  input  logic [31:0] addr_i,
  output logic [31:0] rdata_o
);
  localparam int AW = $clog2(WORDS);
  logic [31:0] words [0:WORDS-1];
  assign rdata_o = words[addr_i[AW+1:2]];
endmodule
