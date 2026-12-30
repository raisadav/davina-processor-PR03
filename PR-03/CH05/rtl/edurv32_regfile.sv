// RTL5-004: register file EduRV-32 (listing buku 5.5). INTERFACE DIBEKUKAN setelah Bab 5.
//   ADR-RF-001: tanpa reset fungsional; isi register sebelum ditulis tidak dijamin.
//   ADR-RF-002: baca kombinasional; alamat sama memberi nilai LAMA sebelum tepi, BARU sesudah tepi.
module edurv32_regfile (
  input  logic        clk_i,
  input  logic [4:0]  raddr1_i,
  input  logic [4:0]  raddr2_i,
  output logic [31:0] rdata1_o,
  output logic [31:0] rdata2_o,
  input  logic        we_i,
  input  logic [4:0]  waddr_i,
  input  logic [31:0] wdata_i
);
  logic [31:0] regs_q [0:31];

  always_ff @(posedge clk_i) begin
    if (we_i && (waddr_i != 5'd0))
      regs_q[waddr_i] <= wdata_i;
  end

  always_comb begin
    if (raddr1_i == 5'd0) rdata1_o = 32'b0;
    else                  rdata1_o = regs_q[raddr1_i];
  end

  always_comb begin
    if (raddr2_i == 5'd0) rdata2_o = 32'b0;
    else                  rdata2_o = regs_q[raddr2_i];
  end
endmodule
