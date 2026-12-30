// Kontrol register file tidak boleh x/z saat tepi aktif. Bermakna di Icarus (4-state); Verilator 2-state.
module rf_kendali_dikenal (
  input logic       clk_i,
  input logic       we_i,
  input logic [4:0] waddr_i,
  input logic [4:0] raddr1_i,
  input logic [4:0] raddr2_i
);
  always @(posedge clk_i) begin
    a_kendali : assert (!$isunknown({we_i, raddr1_i, raddr2_i}) && (we_i !== 1'b1 || !$isunknown(waddr_i)))
      else begin
        $display("FAIL t=%0t kendali tidak dikenal: we=%b wa=%b ra1=%b ra2=%b", $time, we_i, waddr_i, raddr1_i, raddr2_i);
        $fatal(1, "a_kendali");
      end
  end
endmodule
