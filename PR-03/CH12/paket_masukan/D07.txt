// RTL11-001: satu status akhir untuk seluruh inti (HDS-CORE-017..019, 025..029).
// Status Bab 9 dan Bab 10 digabung tanpa mengubah modul asalnya: LOAD/STORE yang "deferred" di Bab 9 dipakai habis di sini.
//   aktif_i = 0 selama reset: instruksi yang kebetulan ada di alamat reset belum boleh diterima (ADR-CORE-001).
module edurv32_status_compose (
  input  logic aktif_i,
  input  logic ch9_supported_i,
  input  logic ch9_deferred_i,
  input  logic ch9_illegal_i,
  input  logic is_load_i,
  input  logic is_store_i,
  input  logic mem_supported_i,
  input  logic mem_illegal_i,
  input  logic internal_illegal_i,      // selector, ALU, jenis immediate, atau alur kontrol (HDS-CORE-027)
  input  logic access_misaligned_i,
  input  logic target_misaligned_i,
  output logic raw_supported_o,         // didukung menurut decode, belum melihat alignment
  output logic supported_o,
  output logic deferred_o,
  output logic illegal_o,
  output logic access_misaligned_o,
  output logic target_misaligned_o
);
  logic kelas_mem;

  assign kelas_mem           = is_load_i || is_store_i;
  assign illegal_o           = ch9_illegal_i || mem_illegal_i || internal_illegal_i;
  assign deferred_o          = ch9_deferred_i && !kelas_mem && !illegal_o;
  assign raw_supported_o     = aktif_i && (ch9_supported_i || mem_supported_i);
  assign access_misaligned_o = access_misaligned_i && mem_supported_i && !illegal_o;
  assign target_misaligned_o = target_misaligned_i && ch9_supported_i && !illegal_o;
  assign supported_o         = raw_supported_o && !deferred_o && !illegal_o && !access_misaligned_o && !target_misaligned_o;
endmodule
