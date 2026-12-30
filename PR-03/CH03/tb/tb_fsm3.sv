// RTL3-005: semua 3 state x 8 kombinasi masukan, reset dari tiap state, dan kode ilegal yang dipaksakan.
module tb_fsm3;
  `include "uji.svh"
  logic clk_i = 1'b0, reset_i = 1'b1, start_i = 1'b0, complete_i = 1'b0, ack_i = 1'b0;
  logic busy_o, done_o;
  logic [1:0] state_o;
  string harap = "IDLE";

  edurv32_fsm3 dut (.*);
`ifdef VERILATOR
  sva_fsm3 a (.*);
`endif
  always #5 clk_i = ~clk_i;

  // Tabel transisi kontrak, memakai nama state, bukan kode biner RTL.
  function automatic string berikut(input string s, input logic st, input logic co, input logic ak);
    if (s == "IDLE" && st) return "WORK";
    if (s == "WORK" && co) return "DONE";
    if (s == "DONE" && ak) return "IDLE";
    return s;
  endfunction

  task automatic cek(input string nama);
    n_cek++;
    if (busy_o !== (harap == "WORK") || done_o !== (harap == "DONE"))
      gagal($sformatf("%s: state=%b busy=%b done=%b harap=%s", nama, state_o, busy_o, done_o, harap));
  endtask

  task automatic siklus(input logic r, input logic [2:0] m, input string nama);
    @(negedge clk_i);
    reset_i = r; {start_i, complete_i, ack_i} = m;
    #1; cek({nama, ", sebelum tepi"});
    @(posedge clk_i);
    harap = r ? "IDLE" : berikut(harap, m[2], m[1], m[0]);
    #1; cek(nama);
  endtask

  task automatic menuju(input string s);
    siklus(1, 3'b000, "reset");
    if (s != "IDLE") siklus(0, 3'b100, "start");
    if (s == "DONE") siklus(0, 3'b010, "complete");
  endtask

  string nama_state [0:2] = '{"IDLE", "WORK", "DONE"};

  initial begin
    mulai();
    @(posedge clk_i); #1;
    foreach (nama_state[i]) begin
      for (int m = 0; m < 8; m++) begin
        menuju(nama_state[i]);
        siklus(0, m[2:0], $sformatf("%s masukan=%b", nama_state[i], m[2:0]));
      end
      menuju(nama_state[i]);
      siklus(1, 3'b111, {"reset dari ", nama_state[i]});
    end
    // Injeksi kode ilegal: harus aman (busy=done=0) lalu kembali ke IDLE pada tepi berikutnya.
    menuju("WORK");
    siklus(0, 3'b000, "diam sebelum injeksi");   // injeksi tidak boleh menimpa transisi sah yang sedang dinilai SVA
    @(negedge clk_i);
    {start_i, complete_i, ack_i} = 3'b000;
    force dut.state_q = 2'b11;
    #1; n_cek++;
    if (busy_o !== 1'b0 || done_o !== 1'b0) gagal("kode ilegal: keluaran tidak aman");
    release dut.state_q;
    @(posedge clk_i); #1; n_cek++;
    if (state_o !== 2'd0) gagal($sformatf("kode ilegal tidak pulih: state=%b harap=IDLE", state_o));
    harap = "IDLE";
    siklus(0, 3'b100, "start setelah pemulihan");
    lulus("RTL3-005");
  end
endmodule
