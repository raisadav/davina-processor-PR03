// Mini-project Bab 3: jejak siklus dari model Python (Enum) + injeksi kode ilegal 4..7.
module tb_ctrl_seq;
  `include "uji.svh"
  logic clk_i = 1'b0, reset_i = 1'b1, start_i = 1'b0, load_complete_i = 1'b0, execute_complete_i = 1'b0;
  logic load_enable_o, execute_enable_o, done_o;
  logic [2:0] state_o;
  logic r, s, l, x, h_l, h_x, h_d;
  logic [2:0] h_state;
  int fd;
  string berkas;

  edurv32_ctrl_seq dut (.*);
`ifdef VERILATOR
  sva_seq a (.*);
`endif
  always #5 clk_i = ~clk_i;

  initial begin
    mulai();
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    while ($fscanf(fd, "%b %b %b %b %d %b %b %b", r, s, l, x, h_state, h_l, h_x, h_d) == 8) begin
      @(negedge clk_i);
      {reset_i, start_i, load_complete_i, execute_complete_i} = {r, s, l, x};
      @(posedge clk_i); #1;
      n_cek++;
      if ({state_o, load_enable_o, execute_enable_o, done_o} !== {h_state, h_l, h_x, h_d})
        gagal($sformatf("siklus %0d: r=%b start=%b load=%b exec=%b state=%0d l/x/d=%b%b%b harap=%0d %b%b%b", n_cek,
                        r, s, l, x, state_o, load_enable_o, execute_enable_o, done_o, h_state, h_l, h_x, h_d));
    end
    if (n_cek < 100) gagal("jejak terlalu pendek");
    // Injeksi semua kode ilegal dengan masukan yang tidak meminta transisi apa pun.
    for (int k = 4; k < 8; k++) begin
      @(negedge clk_i);
      {reset_i, start_i, load_complete_i, execute_complete_i} = 4'b0000;
      @(posedge clk_i); @(negedge clk_i);          // satu siklus diam: injeksi tidak menimpa transisi sah yang dinilai SVA
      force dut.state_q = k[2:0];
      #1; n_cek++;
      if ({load_enable_o, execute_enable_o, done_o} !== 3'b000) gagal($sformatf("kode ilegal %0d: keluaran tidak aman", k));
      release dut.state_q;
      @(posedge clk_i); #1; n_cek++;
      if (state_o !== 3'd0) gagal($sformatf("kode ilegal %0d tidak pulih: state=%0d harap=0", k, state_o));
    end
    lulus("MP03-SEQUENCER");
  end
endmodule
