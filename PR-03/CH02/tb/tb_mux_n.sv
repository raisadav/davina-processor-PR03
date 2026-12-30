// RTL02-001: 2, 3, 4, 5, dan 16 sumber sekaligus, termasuk semua kode selektor yang tidak terpakai.
module tb_mux_n;
  `include "uji.svh"
  localparam int W = 8;
  logic [16*W-1:0] data;
  logic [3:0]      sel;
  logic [W-1:0]    y2, y3, y4, y5, y16;
  logic            e2, e3, e4, e5, e16;

  edurv32_mux_n #(.WIDTH(W), .SOURCES(2))  u2  (.data_i(data[2*W-1:0]),  .sel_i(sel[0]),   .y_o(y2),  .error_o(e2));
  edurv32_mux_n #(.WIDTH(W), .SOURCES(3))  u3  (.data_i(data[3*W-1:0]),  .sel_i(sel[1:0]), .y_o(y3),  .error_o(e3));
  edurv32_mux_n #(.WIDTH(W), .SOURCES(4))  u4  (.data_i(data[4*W-1:0]),  .sel_i(sel[1:0]), .y_o(y4),  .error_o(e4));
  edurv32_mux_n #(.WIDTH(W), .SOURCES(5))  u5  (.data_i(data[5*W-1:0]),  .sel_i(sel[2:0]), .y_o(y5),  .error_o(e5));
  edurv32_mux_n #(.WIDTH(W), .SOURCES(16)) u16 (.data_i(data[16*W-1:0]), .sel_i(sel),      .y_o(y16), .error_o(e16));

  logic [7:0] isi [0:15];

  task automatic cek(input int sumber, input int kode, input logic [W-1:0] y, input logic e);
    n_cek++;
    if (kode < sumber) begin
      if (y !== isi[kode] || e !== 1'b0)
        gagal($sformatf("SOURCES=%0d sel=%0d dapat=%h/%b harap=%h/0", sumber, kode, y, e, isi[kode]));
    end else if (y !== 8'h00 || e !== 1'b1)
      gagal($sformatf("SOURCES=%0d sel=%0d (kode tak terpakai) dapat=%h/%b harap=00/1", sumber, kode, y, e));
  endtask

  initial begin
    mulai();
    for (int ronde = 0; ronde < 20; ronde++) begin
      for (int k = 0; k < 16; k++) begin
        isi[k] = (ronde == 0) ? 8'(8'hA0 + k) : 8'(acak());
        data[k*W +: W] = isi[k];
      end
      for (int s = 0; s < 16; s++) begin
        sel = s[3:0];
        #1;
        cek(2, s % 2, y2, e2);
        cek(3, s % 4, y3, e3);
        cek(4, s % 4, y4, e4);
        cek(5, s % 8, y5, e5);
        cek(16, s, y16, e16);
      end
    end
    lulus("RTL02-001");
  end
endmodule
