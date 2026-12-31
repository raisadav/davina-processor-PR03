// RTL10-004: periksa alignment dan bentuk permintaan ke port memori (HDS-MEM-007, 017..021).
// Akses misaligned adalah instruksi sah yang ditolak kebijakan proyek: dilaporkan, permintaan ditahan.
module edurv32_mem_path (
  input  logic        is_load_i,
  input  logic        is_store_i,
  input  logic        supported_i,
  input  logic [1:0]  size_i,
  input  logic [31:0] effective_addr_i,
  output logic [31:0] mem_addr_o,
  output logic        mem_read_o,
  output logic        mem_write_o,
  output logic        access_misaligned_o
);
  logic rata, akses;

  always_comb
    unique case (size_i)
      2'd0:    rata = 1'b1;
      2'd1:    rata = !effective_addr_i[0];
      2'd2:    rata = (effective_addr_i[1:0] == 2'b00);
      default: rata = 1'b0;
    endcase

  assign akses               = supported_i && (is_load_i || is_store_i);
  assign mem_addr_o          = {effective_addr_i[31:2], 2'b00};
  assign access_misaligned_o = akses && !rata;
  assign mem_read_o          = supported_i && is_load_i  && rata;
  assign mem_write_o         = supported_i && is_store_i && rata;
endmodule
