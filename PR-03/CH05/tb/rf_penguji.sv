// Pemacu + scoreboard bersama untuk RTL5-001 s.d. RTL5-004. Harapan dari CH05/model/regfile_model.py.
// Keluaran baca diperiksa SEBELUM dan SESUDAH tepi naik, jadi semantik tabrakan ikut teruji.
module rf_penguji #(
  parameter string ID    = "",
  parameter bit    CEK_X = 1'b0
) (
  output logic        clk_o,
  output logic [4:0]  raddr1_o,
  output logic [4:0]  raddr2_o,
  output logic        we_o,
  output logic [4:0]  waddr_o,
  output logic [31:0] wdata_o,
  input  logic [31:0] rdata1_i,
  input  logic [31:0] rdata2_i
);
  `include "uji.svh"
  localparam int N_BIN = 16;
  logic [31:0] b1, b2, a1, a2, wd;
  logic [4:0]  wa, r1, r2;
  logic [3:0]  kenal;                 // {sebelum1, sebelum2, sesudah1, sesudah2}; 0 = belum pernah ditulis
  logic        we;
  string       berkas, nama;
  int          fd, bin [0:N_BIN-1];
  logic [31:0] ditulis = '0, dibaca1 = '0, dibaca2 = '0;

  initial begin clk_o = 1'b0; forever #5 clk_o = ~clk_o; end

  task automatic banding(input string kapan, input int port, input logic tahu, input logic [31:0] dapat, input logic [31:0] harap);
    n_cek++;
    if (tahu ? (dapat !== harap) : 1'b0)
      gagal($sformatf("%s port%0d %s tepi: we=%b wa=%0d wd=%h ra1=%0d ra2=%0d dapat=%h harap=%h",
                      nama, port, kapan, we_o, waddr_o, wdata_o, raddr1_o, raddr2_o, dapat, harap));
`ifndef VERILATOR
    if (!tahu && !$isunknown(dapat))
      gagal($sformatf("%s port%0d %s tepi: register belum ditulis tetapi terbaca %h", nama, port, kapan, dapat));
`endif
  endtask

  task automatic catat();
    bin[0]  += int'(r1 == 0);              bin[1]  += int'(r1 >= 1 && r1 <= 15);  bin[2]  += int'(r1 >= 16);
    bin[3]  += int'(r2 == 0);              bin[4]  += int'(r2 >= 1 && r2 <= 15);  bin[5]  += int'(r2 >= 16);
    bin[6]  += int'(wa == 0);              bin[7]  += int'(wa >= 1 && wa <= 15);  bin[8]  += int'(wa >= 16);
    bin[9]  += int'(we);                   bin[10] += int'(!we);
    bin[11] += int'(we && wa == r1);       bin[12] += int'(we && wa == r2);
    bin[13] += int'(r1 == r2);             bin[14] += int'(we && wa == 0);       bin[15] += int'(!we && wa != 0 && wa == r1);
    if (we) ditulis[wa] = 1'b1;
    dibaca1[r1] = 1'b1; dibaca2[r2] = 1'b1;
  endtask

  initial begin
    {raddr1_o, raddr2_o, we_o, waddr_o, wdata_o} = '0;
    for (int i = 0; i < N_BIN; i++) bin[i] = 0;
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%b %h %h %h %h %b %h %h %h %h %s", we, wa, wd, r1, r2, kenal, b1, b2, a1, a2, nama) == 11) begin
      @(negedge clk_o);
      we_o = we; waddr_o = wa; wdata_o = wd; raddr1_o = r1; raddr2_o = r2;
      #1;
      banding("sebelum", 1, kenal[3], rdata1_i, b1);
      banding("sebelum", 2, kenal[2], rdata2_i, b2);
      @(posedge clk_o); #1;
      banding("sesudah", 1, kenal[1], rdata1_i, a1);
      banding("sesudah", 2, kenal[0], rdata2_i, a2);
      catat();
      if (n_cek == 400 && $test$plusargs("injeksi_x")) begin
        @(negedge clk_o); we_o = 1'bx; @(posedge clk_o); #1;
      end
    end
    if (n_cek < 400) gagal("vektor terlalu sedikit");
    @(negedge clk_o); we_o = 1'b0;
`ifndef VERILATOR
    if (CEK_X) begin                       // alamat x harus terlihat sebagai x, tidak disamarkan menjadi nol
      raddr1_o = 'x; #1; n_cek++;
      if (!$isunknown(rdata1_i)) gagal($sformatf("alamat baca x disamarkan menjadi %h", rdata1_i));
      raddr1_o = '0; #1;
    end
`endif
    $display("CAKUPAN ra1 x0/rendah/tinggi=%0d/%0d/%0d ra2=%0d/%0d/%0d wa=%0d/%0d/%0d we 1/0=%0d/%0d", bin[0], bin[1], bin[2],
             bin[3], bin[4], bin[5], bin[6], bin[7], bin[8], bin[9], bin[10]);
    $display("CAKUPAN tabrakan p1/p2=%0d/%0d alamat sama=%0d tulis x0=%0d tahan terlihat=%0d; ditulis=%h dibaca1=%h dibaca2=%h",
             bin[11], bin[12], bin[13], bin[14], bin[15], ditulis, dibaca1, dibaca2);
    for (int i = 0; i < N_BIN; i++) if (bin[i] == 0) gagal($sformatf("bin cakupan %0d kosong", i));
    if (&ditulis !== 1'b1 || &dibaca1 !== 1'b1 || &dibaca2 !== 1'b1) gagal("ada register yang tidak pernah ditulis atau dibaca");
    lulus(ID);
  end
endmodule
