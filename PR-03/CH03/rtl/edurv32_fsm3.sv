// RTL3-005: FSM IDLE -> WORK -> DONE, keluaran Moore. Kode 2'b11 ilegal dan pulih ke IDLE.
module edurv32_fsm3 (
  input  logic       clk_i,
  input  logic       reset_i,
  input  logic       start_i,
  input  logic       complete_i,
  input  logic       ack_i,
  output logic       busy_o,
  output logic       done_o,
  output logic [1:0] state_o
);
  localparam logic [1:0] IDLE = 2'd0, WORK = 2'd1, DONE = 2'd2;
  logic [1:0] state_q, state_d;

  always_ff @(posedge clk_i) begin
    if (reset_i) state_q <= IDLE;
    else         state_q <= state_d;
  end

  always_comb begin
    state_d = state_q;
    unique case (state_q)
      IDLE:    if (start_i)    state_d = WORK;
      WORK:    if (complete_i) state_d = DONE;
      DONE:    if (ack_i)      state_d = IDLE;
      default: state_d = IDLE;
    endcase
  end

  always_comb begin
    busy_o  = (state_q == WORK);
    done_o  = (state_q == DONE);
    state_o = state_q;
  end
endmodule
