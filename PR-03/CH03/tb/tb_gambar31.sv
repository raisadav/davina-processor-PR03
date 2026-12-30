// Soal "Notice and Predict" 3.1.1: gelombang clk dan d disalin dari Gambar 3.1 (tepi naik t = 10, 30, 50, 70).
// Harapan diturunkan dari aturan di teks buku, bukan dari q yang digambar: ambil d tepat di tepi naik.
module tb_gambar31;
  `include "uji.svh"
  logic clk_i = 1'b0, d_i = 1'b0, q_o;
  logic [0:3] harap = 4'b1101, gambar_buku = 4'b1011;
  int beda = 0;
  edurv32_dff dut (.*);
  always #10 clk_i = ~clk_i;
  initial begin
    #6 d_i = 1'b1; #10 d_i = 1'b0; #11 d_i = 1'b1; #17 d_i = 1'b0; #18 d_i = 1'b1; #21 d_i = 1'b0;
  end
  initial begin
    mulai();
    for (int k = 0; k < 4; k++) begin
      @(posedge clk_i); #1; n_cek++;
      $display("JEJAK tepi %0d: d=%b q=%b harap=%b digambar di buku=%b", k + 1, d_i, q_o, harap[k], gambar_buku[k]);
      if (q_o !== harap[k]) gagal($sformatf("tepi %0d q=%b harap=%b", k + 1, q_o, harap[k]));
      #18; n_cek++;
      if (q_o !== harap[k]) gagal($sformatf("q berubah di antara tepi setelah tepi %0d: q=%b harap=%b", k + 1, q_o, harap[k]));
      beda += int'(harap[k] != gambar_buku[k]);
    end
    $display("CATATAN gambar buku berbeda dari aturan tepi naik di %0d dari 4 tepi", beda);
    lulus("NP3-GAMBAR31");
  end
endmodule
