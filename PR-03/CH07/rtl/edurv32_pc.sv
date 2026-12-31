// RTL7-001: register program counter. Reset asinkron aktif rendah ke 0x00000000 (kontrak proyek, ADR-PC-001).
// Blok ini hanya menyimpan. Pilihan alamat berikutnya dibuat edurv32_control_flow.
module edurv32_pc (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic [31:0] next_pc_i,
  output logic [31:0] pc_o
);
  localparam logic [31:0] PC_RESET = 32'h0000_0000;

  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) pc_o <= PC_RESET;
    else         pc_o <= next_pc_i;
  end
endmodule
