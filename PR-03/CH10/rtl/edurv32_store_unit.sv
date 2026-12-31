// RTL10-003: letakkan bit rendah rs2 pada jalur byte yang benar dan nyalakan strobe-nya (HDS-MEM-014..016).
// Data dan strobe adalah pasangan: keduanya bergeser dengan offset yang sama.
module edurv32_store_unit (
  input  logic [31:0] rs2_data_i,
  input  logic [1:0]  byte_offset_i,
  input  logic [1:0]  size_i,
  output logic [31:0] mem_wdata_o,
  output logic [3:0]  mem_wstrb_o
);
  logic [31:0] isi;
  logic [3:0]  jalur;

  always_comb begin
    isi   = 32'd0;
    jalur = 4'b0000;
    unique case (size_i)
      2'd0: begin isi = {24'd0, rs2_data_i[7:0]};  jalur = 4'b0001; end
      2'd1: begin isi = {16'd0, rs2_data_i[15:0]}; jalur = 4'b0011; end
      2'd2: begin isi = rs2_data_i;                jalur = 4'b1111; end
      default: ;
    endcase
  end

  // word tidak pernah digeser; offset selain nol ditolak oleh edurv32_mem_path
  assign mem_wdata_o = (size_i == 2'd2) ? isi   : isi << {byte_offset_i, 3'b000};
  assign mem_wstrb_o = (size_i == 2'd2) ? jalur : jalur << byte_offset_i;
endmodule
