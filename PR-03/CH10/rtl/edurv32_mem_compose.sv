// Lapis komposisi status dan commit (HDS-MEM-023..027). Unit kontrol Bab 9 tidak diubah:
// status "deferred" untuk LOAD/STORE dipakai habis di sini, MISC-MEM dan SYSTEM tetap deferred.
module edurv32_mem_compose (
  input  logic ch9_supported_i,
  input  logic ch9_deferred_i,
  input  logic ch9_illegal_i,
  input  logic ch9_rf_we_i,
  input  logic is_load_i,
  input  logic is_store_i,
  input  logic mem_supported_i,
  input  logic mem_illegal_i,
  input  logic access_misaligned_i,
  input  logic target_misaligned_i,
  output logic supported_o,
  output logic deferred_o,
  output logic illegal_o,
  output logic commit_o,
  output logic load_commit_o,
  output logic rf_we_o
);
  logic mem_diterima;

  assign mem_diterima  = mem_supported_i && !access_misaligned_i;
  assign supported_o   = (ch9_supported_i || mem_diterima) && !illegal_o;
  assign deferred_o    = ch9_deferred_i && !is_load_i && !is_store_i;
  assign illegal_o     = ch9_illegal_i || mem_illegal_i;
  assign commit_o      = supported_o && !target_misaligned_i;
  assign load_commit_o = mem_diterima && is_load_i;
  assign rf_we_o       = commit_o && (ch9_rf_we_i || load_commit_o);   // store tidak pernah menulis register
endmodule
