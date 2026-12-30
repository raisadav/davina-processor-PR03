// RTL02-001: multiplexer berparameter. Kontrak lengkap: requirements/HDS.md, HDS-MUX.
//   sumber didukung : 2..16, selain itu elaborasi ditolak
//   lebar selektor  : $clog2(SOURCES)
//   kode tak terpakai: y_o = 0 dan error_o = 1
module edurv32_mux_n #(
  parameter  int unsigned WIDTH   = 32,
  parameter  int unsigned SOURCES = 4,
  localparam int unsigned SEL_W   = $clog2(SOURCES)
) (
  input  logic [SOURCES*WIDTH-1:0] data_i,   // sumber ke-k ada di data_i[k*WIDTH +: WIDTH]
  input  logic [SEL_W-1:0]         sel_i,
  output logic [WIDTH-1:0]         y_o,
  output logic                     error_o
);
  if (WIDTH < 1 || SOURCES < 2 || SOURCES > 16) begin : g_tolak
    $fatal(1, "edurv32_mux_n: SOURCES harus 2..16 dan WIDTH minimal 1");
  end

  always_comb begin
    y_o     = '0;
    error_o = 1'b1;
    for (int unsigned k = 0; k < SOURCES; k++) begin
      if (sel_i == SEL_W'(k)) begin
        y_o     = data_i[k*WIDTH +: WIDTH];
        error_o = 1'b0;
      end
    end
  end
endmodule
