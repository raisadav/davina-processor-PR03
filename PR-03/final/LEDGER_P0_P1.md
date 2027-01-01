# Ledger P0 dan P1

| Gate | Cakupan | Status | Alasan |
|---|---|---|---|
| Hari 1 | Bab 0 sampai 6 | lihat [GATE_HARI1](GATE_HARI1.md) | bukti teknis ada, bagian Davina OPEN |
| Hari 2 | Bab 7 sampai 10 | lihat [GATE_HARI2](GATE_HARI2.md) | bukti teknis ada, bagian Davina sebagian OPEN |
| Hari 3 | Bab 11 sampai 14 | lihat [GATE_HARI3](GATE_HARI3.md) | bukti teknis ada, bagian Davina OPEN |
| P0, integrasi prosesor | Bab 17 | NOT RUN | dikerjakan Hari 4 |
| P1, SoC di FPGA fisik | Bab 18 | OPEN | butuh board fisik; simulasi saja tidak cukup |

Blok yang siap dipakai menuju P0: ALU, register file, pengekstrak field, pembangkit immediate, dan decode ALU, semuanya revisi 1.0.

## Kandidat inti menuju P0

| Inti | Revisi | Siap dipakai untuk | Yang masih kurang |
|---|---|---|---|
| single-cycle, Bab 11 | 1.0 | acuan perilaku | memori satu siklus tidak cocok |
| multi-cycle, Bab 13 | 1.0 | contoh kendali berurutan | menunggu memori belum diuji di inti |
| pipeline, Bab 14 | 1.0, kandidat | dasar Bab 15 dan 16 | forwarding, stall, flush |

## Sumber yang dipakai

| Dokumen | SHA-256, 16 digit awal |
|---|---|
| Buku, AI-Assisted RISC-V Part I, Bab 0 sampai 26 | `befff9856fa9ab44` |
| WBS Processor Design, 4 hari | `e7a38c97384e58c1` |
