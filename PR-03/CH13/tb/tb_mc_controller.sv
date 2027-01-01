// RTL13-001: semua transisi sah FSM, aliran acak, lalu kode state ilegal 5, 6, 7 dipaksakan.
module tb_mc_controller;
  `include "uji.svh"
  logic clk_i = 1'b0, rst_ni = 1'b0, is_memory_i = 1'b0, early_unhandled_i = 1'b0, mem_complete_i = 1'b1;
  logic ir_we_o, operand_we_o, exec_we_o, mem_phase_o, mdr_we_o, commit_o, internal_illegal_o;
  logic [2:0] state_o, h_state;
  logic [5:0] h_en, en;
  int   lewat [0:4][0:4];
  string berkas;
  int   fd;

  edurv32_mc_controller dut (.*);
  assign en = {ir_we_o, operand_we_o, exec_we_o, mem_phase_o, mdr_we_o, commit_o};
  always #5 clk_i = ~clk_i;

  function automatic string huruf(input logic [2:0] s);
    case (s) 3'd0: return "FETCH"; 3'd1: return "DECODE"; 3'd2: return "EXECUTE"; 3'd3: return "MEMORY"; 3'd4: return "COMMIT"; default: return $sformatf("KODE_%0d", s); endcase
  endfunction

  initial begin
    logic [2:0] dulu;
    mulai();
    foreach (lewat[i, j]) lewat[i][j] = 0;
    if (!$value$plusargs("vec=%s", berkas)) gagal("plusarg vec tidak ada");
    fd = $fopen(berkas, "r");
    if (fd == 0) gagal("berkas vektor tidak terbuka");
    repeat (2) @(posedge clk_i);
    #1 if (state_o !== 3'd0) gagal($sformatf("reset harus FETCH, dapat %s", huruf(state_o)));
    rst_ni = 1'b1;
    dulu = 3'd0;
    while ($fscanf(fd, "%1b%1b%1b %d %b", is_memory_i, early_unhandled_i, mem_complete_i, h_state, h_en) == 5) begin
      @(negedge clk_i);
      n_cek++;
      if (state_o !== h_state) gagal($sformatf("transisi dari %s: memory=%b ditolak=%b harap=%s dapat=%s", huruf(dulu), is_memory_i, early_unhandled_i, huruf(h_state), huruf(state_o)));
      if (en !== h_en || internal_illegal_o !== 1'b0) gagal($sformatf("enable di %s: harap=%b dapat=%b internal_illegal=%b", huruf(state_o), h_en, en, internal_illegal_o));
      if (n_cek > 1) lewat[dulu][state_o]++;
      dulu = state_o;
      @(posedge clk_i);
      #1;
    end
    for (int k = 5; k < 8; k++) begin                                       // gangguan: kode yang tidak pernah dituju
      force dut.state_q = k[2:0];
      #1 n_cek++;
      if (en !== 6'b0 || internal_illegal_o !== 1'b1) gagal($sformatf("kode ilegal %0d: enable=%b internal_illegal=%b, harus 000000 dan 1", k, en, internal_illegal_o));
      @(posedge clk_i);
      #1 release dut.state_q;
      @(posedge clk_i);
      #1;
      if (state_o !== 3'd4 && state_o !== 3'd0) gagal($sformatf("kode ilegal %0d: sesudahnya %s", k, huruf(state_o)));
      while (state_o !== 3'd0) begin @(posedge clk_i); #1; end
    end
    $display("transisi FD=%0d DX=%0d DC=%0d XM=%0d XC=%0d MM=%0d MC=%0d CF=%0d", lewat[0][1], lewat[1][2], lewat[1][4], lewat[2][3], lewat[2][4], lewat[3][3], lewat[3][4], lewat[4][0]);
    if (lewat[0][1] == 0 || lewat[1][2] == 0 || lewat[1][4] == 0 || lewat[2][3] == 0 || lewat[2][4] == 0 || lewat[3][3] == 0 || lewat[3][4] == 0 || lewat[4][0] == 0) gagal("ada transisi sah yang tidak dilewati");
    lulus("RTL13-001");
  end
endmodule
