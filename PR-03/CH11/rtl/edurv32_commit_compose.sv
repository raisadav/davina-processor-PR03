// RTL11-002: satu keputusan "boleh mengubah state atau tidak" (HDS-CORE-016, 019..024, 028..030).
// Data load masuk lewat mux kedua; kode writeback 3 milik Bab 8 tetap cadangan.
module edurv32_commit_compose (
  input  logic        raw_supported_i,
  input  logic        deferred_i,
  input  logic        illegal_i,
  input  logic        access_misaligned_i,
  input  logic        target_misaligned_i,
  input  logic        legacy_rf_we_i,
  input  logic [31:0] legacy_wb_i,
  input  logic        load_i,
  input  logic [31:0] load_data_i,
  output logic        accept_o,
  output logic        rf_we_o,
  output logic [31:0] rf_wdata_o
);
  assign accept_o   = raw_supported_i && !deferred_i && !illegal_i && !access_misaligned_i && !target_misaligned_i;
  assign rf_wdata_o = load_i ? load_data_i : legacy_wb_i;
  assign rf_we_o    = accept_o && (load_i || legacy_rf_we_i);     // x0 dijaga register file Bab 5, bukan di sini
endmodule
