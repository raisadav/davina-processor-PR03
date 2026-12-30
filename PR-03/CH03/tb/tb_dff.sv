// RTL3-001: data berubah beberapa kali di antara tepi; hanya nilai saat tepi naik yang boleh tertangkap.
module tb_dff;
  `include "uji.svh"
  logic clk_i = 1'b0, d_i = 1'b0, q_o, harap;

  edurv32_dff dut (.*);
  always #5 clk_i = ~clk_i;
`ifdef VERILATOR
  logic terisi = 1'b0;
  always @(posedge clk_i) terisi <= 1'b1;
  a_tangkap : assert property (@(posedge clk_i) terisi |-> q_o == $past(d_i))
    else $error("SVA a_tangkap: q bukan d pada tepi naik sebelumnya");
`endif

  task automatic cek(input string kapan);
    n_cek++;
    if (q_o !== harap) gagal($sformatf("%s d=%b q=%b harap=%b", kapan, d_i, q_o, harap));
  endtask

  initial begin
    mulai();
    @(posedge clk_i); harap = 1'b0; #1; cek("tangkap awal");
    repeat (200) begin
      d_i = ~d_i;       #1; cek("d berubah saat clk tinggi");
      d_i = acak();     #1; cek("d berubah saat clk tinggi");
      @(negedge clk_i); #1; cek("setelah tepi turun");
      d_i = ~d_i;       #1; cek("d berubah saat clk rendah");
      d_i = acak();     #1; cek("d berubah saat clk rendah");
      harap = d_i;
      @(posedge clk_i); #1; cek("setelah tepi naik");
    end
    lulus("RTL3-001");
  end
endmodule
