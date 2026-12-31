// RTL10-002: ambil byte/halfword dari word memori lalu perluas ke 32 bit (HDS-MEM-008..013).
// Alignment tidak diperiksa di sini; itu tugas edurv32_mem_path. size 3 menghasilkan nol.
module edurv32_load_unit (
  input  logic [31:0] mem_rdata_i,
  input  logic [1:0]  byte_offset_i,
  input  logic [1:0]  size_i,
  input  logic        unsigned_i,
  output logic [31:0] load_data_o
);
  logic [15:0] geser;
  logic        tanda_b, tanda_h;

  assign geser   = 16'(mem_rdata_i >> {byte_offset_i, 3'b000});       // 8 x offset; offset 0 = byte paling rendah
  assign tanda_b = geser[7]  && !unsigned_i;                            // LB menyalin bit 7, LBU mengisi nol
  assign tanda_h = geser[15] && !unsigned_i;                            // LH menyalin bit 15, LHU mengisi nol

  always_comb
    unique case (size_i)
      2'd0:    load_data_o = {{24{tanda_b}}, geser[7:0]};
      2'd1:    load_data_o = {{16{tanda_h}}, geser[15:0]};
      2'd2:    load_data_o = mem_rdata_i;
      default: load_data_o = 32'd0;
    endcase
endmodule
