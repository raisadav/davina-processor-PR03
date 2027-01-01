// RTL13-001: kontroler fase inti multi-cycle (HDS-MC-011..020, 044, 045).
//   FETCH -> DECODE -> EXECUTE -> [MEMORY untuk load/store] -> COMMIT -> FETCH
//   Instruksi yang sudah pasti ditolak di DECODE langsung ke COMMIT (tiga siklus).
// Kode state 5..7 tidak pernah dituju. Bila muncul karena gangguan: semua enable mati, lalu COMMIT dengan
// internal_illegal_o = 1, jadi kejadiannya dilaporkan dan tidak ada state arsitektur yang berubah (ADR-MC-003).
module edurv32_mc_controller (
  input  logic       clk_i,
  input  logic       rst_ni,
  input  logic       is_memory_i,
  input  logic       early_unhandled_i,
  input  logic       mem_complete_i,
  output logic [2:0] state_o,
  output logic       ir_we_o,
  output logic       operand_we_o,
  output logic       exec_we_o,
  output logic       mem_phase_o,
  output logic       mdr_we_o,
  output logic       commit_o,
  output logic       internal_illegal_o
);
  localparam logic [2:0] ST_FETCH = 3'd0, ST_DECODE = 3'd1, ST_EXECUTE = 3'd2, ST_MEMORY = 3'd3, ST_COMMIT = 3'd4;
  logic [2:0] state_q, state_d;
  logic       asing, asing_q;

  always_comb begin
    state_d      = state_q;
    ir_we_o      = 1'b0;
    operand_we_o = 1'b0;
    exec_we_o    = 1'b0;
    mem_phase_o  = 1'b0;
    mdr_we_o     = 1'b0;
    commit_o     = 1'b0;
    asing        = 1'b0;
    unique case (state_q)
      ST_FETCH:   begin ir_we_o      = 1'b1; state_d = ST_DECODE; end
      ST_DECODE:  begin operand_we_o = 1'b1; state_d = early_unhandled_i ? ST_COMMIT : ST_EXECUTE; end
      ST_EXECUTE: begin exec_we_o    = 1'b1; state_d = is_memory_i ? ST_MEMORY : ST_COMMIT; end
      ST_MEMORY:  begin
        mem_phase_o = 1'b1;
        mdr_we_o    = mem_complete_i;
        if (mem_complete_i) state_d = ST_COMMIT;
      end
      ST_COMMIT:  begin commit_o = 1'b1; state_d = ST_FETCH; end
      default:    begin asing = 1'b1; state_d = ST_COMMIT; end
    endcase
  end

  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      state_q <= ST_FETCH;
      asing_q <= 1'b0;
    end else begin
      state_q <= state_d;
      asing_q <= asing;
    end
  end

  assign state_o            = state_q;
  assign internal_illegal_o = asing || asing_q;
endmodule
