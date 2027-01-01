// RTL13-004: gerbang efek samping (HDS-MC-021..026). Fase COMMIT dan status diterima, keduanya wajib.
module edurv32_mc_commit_gate (
  input  logic commit_phase_i,
  input  logic final_accept_i,
  input  logic rf_write_i,
  input  logic store_i,
  output logic rf_we_o,
  output logic mem_write_o,
  output logic pc_we_o
);
  always_comb begin
    rf_we_o     = 1'b0;
    mem_write_o = 1'b0;
    pc_we_o     = 1'b0;
    if (commit_phase_i && final_accept_i) begin
      rf_we_o     = rf_write_i;
      mem_write_o = store_i;
      pc_we_o     = 1'b1;
    end
  end
endmodule
