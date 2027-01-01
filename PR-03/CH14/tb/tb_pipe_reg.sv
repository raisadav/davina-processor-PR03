// RTL14-001: urutan acak reset, enable, valid, dan payload 40 bit dibandingkan dengan model keadaan kecil.
module tb_pipe_reg;
  `include "uji.svh"
  logic clk_i = 1'b0, rst_ni = 1'b0, en_i = 1'b0, valid_i = 1'b0, valid_o, rst, h_valid;
  logic [39:0] payload_i = '0, payload_o, h_payload;
  string berkas;
  int    fd, n_tahan = 0, n_reset = 0;
  edurv32_pipe_reg #(.W(40)) dut (.*);
  always #5 clk_i = ~clk_i;

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    repeat (2) @(posedge clk_i);
    #1 rst_ni = 1'b1;
    while ($fscanf(fd, "%1b%1b%1b %h %b %h", rst, en_i, valid_i, payload_i, h_valid, h_payload) == 6) begin
      if (rst) begin                                                       // reset asinkron: valid harus hilang sebelum tepi clock
        n_reset++;
        #2 rst_ni = 1'b0;
        #1 if (valid_o !== 1'b0) gagal($sformatf("reset: valid=%b belum dicabut", valid_o));
      end
      n_tahan += int'(!rst && !en_i);
      @(posedge clk_i);
      #1 n_cek++;
      if ({valid_o, payload_o} !== {h_valid, h_payload}) gagal($sformatf("%s: valid_i=%b harap valid=%b payload=%h dapat valid=%b payload=%h", rst ? "reset" : en_i ? "perbarui" : "tahan", valid_i, h_valid, h_payload, valid_o, payload_o));
      rst_ni = 1'b1;
    end
    $display("%0d siklus ditahan, %0d kali reset", n_tahan, n_reset);
    if (n_cek != 2000) gagal("vektor terpotong");
    lulus("RTL14-001");
  end
endmodule
