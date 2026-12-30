// Konfigurasi terlarang: elaborasi harus berhenti dengan pesan, bukan diam-diam membuat hardware.
module tb_mux_n_tolak;
  localparam int S = `SUMBER;
  logic [S*8-1:0] d;
  logic [((S > 1) ? $clog2(S) : 1)-1:0] sel;
  logic [7:0] y;
  logic e;
  edurv32_mux_n #(.WIDTH(8), .SOURCES(S)) u (.data_i(d), .sel_i(sel), .y_o(y), .error_o(e));
endmodule
