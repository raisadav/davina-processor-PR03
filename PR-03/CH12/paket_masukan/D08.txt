// RTL14-004: satu-satunya tempat izin mengubah register dan memori diberikan (HDS-PL-005, 006, 008, 025, 028, 029, 035).
//   berhenti_i : ada instruksi lebih tua yang ditolak. Aturan Bab 11 "berhenti bila tidak tertangani" tetap berlaku,
//                jadi instruksi muda yang terlanjur masuk kehilangan izinnya (ADR-PL-003).
module edurv32_pl_commit_gate (
  input  logic       valid_i,
  input  logic       berhenti_i,
  input  logic [4:0] status_i,               // supported, deferred, illegal, access-misaligned, target-misaligned
  input  logic       rf_we_i,
  input  logic [4:0] rd_i,
  input  logic       store_i,
  output logic       retire_o,               // token sampai di batas keputusan, diterima atau ditolak
  output logic       accept_o,
  output logic       rf_we_o,
  output logic       mem_we_o
);
  assign retire_o = valid_i && !berhenti_i;
  assign accept_o = retire_o && (status_i == 5'b10000);
  assign rf_we_o  = accept_o && rf_we_i && (rd_i != 5'd0);
  assign mem_we_o = accept_o && store_i;
endmodule
