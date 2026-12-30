// Mini-project Bab 3: Verified Control Sequencer, IDLE -> LOAD -> EXECUTE -> DONE -> IDLE.
//   Keluaran Moore. State 3 bit supaya ada kode ilegal (4..7) yang pemulihannya bisa diuji.
//   DONE berlangsung tepat satu siklus.
module edurv32_ctrl_seq (
  input  logic       clk_i,
  input  logic       reset_i,             // sinkron, aktif tinggi, menuju IDLE
  input  logic       start_i,
  input  logic       load_complete_i,
  input  logic       execute_complete_i,
  output logic       load_enable_o,
  output logic       execute_enable_o,
  output logic       done_o,
  output logic [2:0] state_o
);
  localparam logic [2:0] IDLE = 3'd0, LOAD = 3'd1, EXECUTE = 3'd2, DONE = 3'd3;
  logic [2:0] state_q, state_d;

  always_ff @(posedge clk_i) begin
    if (reset_i) state_q <= IDLE;
    else         state_q <= state_d;
  end

  always_comb begin
    state_d = state_q;
    unique case (state_q)
      IDLE:    if (start_i)            state_d = LOAD;
      LOAD:    if (load_complete_i)    state_d = EXECUTE;
      EXECUTE: if (execute_complete_i) state_d = DONE;
      DONE:    state_d = IDLE;
      default: state_d = IDLE;
    endcase
  end

  assign load_enable_o    = (state_q == LOAD);
  assign execute_enable_o = (state_q == EXECUTE);
  assign done_o           = (state_q == DONE);
  assign state_o          = state_q;
endmodule
