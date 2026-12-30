// Mini-project Bab 2: Instruction Field Router. Kombinasional murni.
//   sel_i: 00=rs1 01=rs2 10=rd 11=ilegal (field 0, one-hot 0, illegal_o=1; lihat ADR-CH02-001)
module edurv32_field_router (
  input  logic [4:0]  rs1_i,
  input  logic [4:0]  rs2_i,
  input  logic [4:0]  rd_i,
  input  logic [1:0]  sel_i,
  output logic [4:0]  field_o,
  output logic [31:0] onehot_o,
  output logic        illegal_o
);
  always_comb begin
    field_o   = 5'd0;
    illegal_o = 1'b0;
    unique case (sel_i)
      2'b00:   field_o = rs1_i;
      2'b01:   field_o = rs2_i;
      2'b10:   field_o = rd_i;
      default: illegal_o = 1'b1;
    endcase
  end

  // Enable mati saat ilegal supaya field 0 tidak terbaca sebagai "x0 dipilih".
  edurv32_decoder #(.N(5)) u_decoder (
    .index_i  (field_o),
    .enable_i (~illegal_o),
    .onehot_o (onehot_o)
  );
endmodule
