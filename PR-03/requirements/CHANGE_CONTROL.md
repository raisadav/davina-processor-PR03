# Change control

Interface di bawah **beku** sejak akhir babnya. Perubahan port, arti kode, atau semantik butuh ADR baru, nomor revisi naik, dan regresi penuh CH00 sampai bab terakhir.

| Blok | Berkas | Beku sejak | Revisi | Dipakai oleh |
|---|---|---|---|---|
| ALU | CH04/rtl/edurv32_alu.sv | Bab 4 | 1.0 | RTL5-005, RTL6-005 |
| Register file | CH05/rtl/edurv32_regfile.sv | Bab 5 | 1.0 | RTL5-005, RTL6-005 |
| Peta kode ALU 0..9 | requirements/HDS.md | Bab 4 | 1.0 | decoder Bab 6 |
| Pengekstrak field, immediate, decode ALU | CH06/rtl/ | Bab 6 | 1.0 | Bab 7 ke atas |
| PC, pembanding cabang, alur kontrol | CH07/rtl/ | Bab 7 | 1.0 | Bab 9, 10 |
| Selector datapath dan kode selector | CH08/rtl/ | Bab 8 | 1.0 | Bab 9, 10 |
| Unit kontrol | CH09/rtl/edurv32_control_unit.sv | Bab 9 | 1.0 | Bab 10 |
| Jalur memori dan port memori | CH10/rtl/ | Bab 10 | 1.0 | Bab 11 ke atas |
| Penyusun status dan commit, inti single-cycle | CH11/rtl/ | Bab 11 | 1.0 | Bab 13, 14; acuan semua inti sesudahnya |
| Inti multi-cycle | CH13/rtl/ | Bab 13 | 1.0 | pembanding Bab 15 ke atas |
| Pipeline lima tahap tanpa hazard | CH14/rtl/ | Bab 14 | 1.0 | dasar Bab 15 dan 16 |

Blok beku dipakai langsung dari berkas aslinya, tidak disalin, sehingga hash di log tiap bab bisa dibandingkan.

## Catatan perubahan

| Tanggal | Perubahan | Alasan | Regresi |
|---|---|---|---|
| 2026-12-30 | Testbench RTL3-005 dan MP03: satu siklus diam sebelum injeksi kode ilegal | kegagalan palsu di Verilator; RTL tidak berubah | RTL3-005 dan MP03, dua simulator |
| 2026-12-30 | `edurv32_alu_decode`: `operand_b_is_imm_o` tetap 1 untuk OP-IMM ilegal | disamakan dengan kontrak buku sebelum dibekukan | RTL6-003, 004, 005 |
| 2026-12-30 | Uji temporal dipisah ke `--sva` | kompilasi Verilator berat di laptop ini | semua uji SVA dijalankan ulang |
| 2026-12-30 | Uji: 8 mutan baru (RTL3-005, MP03, RTL5-004, RTL6-002, RTL6-003, Gambar 3.1), CSV hasil RTL, matriks tugas | audit terhadap tugas asli di buku; tidak ada RTL yang berubah | semua bab, dua simulator |
| 2026-12-30 | Laporan Word dan PDF Hari 1 (`tools/laporan`), tabel coverage | permintaan bentuk laporan; tidak ada RTL atau uji yang berubah | tidak ada |
| 2026-12-30 | Waveform mentah RTL yang benar (34 latihan), diagram tiap bab, model acuan Bab 0 | mencocokkan dengan acceptance `DAVINA-D01` di WBS R4; tidak ada RTL atau testbench yang berubah | regresi penuh diulang |
| 2026-12-31 | Bab 7 sampai 10 ditambahkan; alat bersama (diagram, matriks, ringkas, tinjauan X, uji_semua) mencakup bab baru | Hari 2, `DAVINA-D02`; RTL Bab 1 sampai 6 tidak berubah | regresi penuh Bab 0 sampai 10 |
| 2027-01-01 | Bab 11 sampai 14 ditambahkan | Hari 3, `DAVINA-D03`; RTL Bab 1 sampai 10 tidak berubah | regresi penuh Bab 0 sampai 14 |
| 2027-01-01 | `tools/regresi.py`: uji SVA memakai berkas program sendiri; desain yang memakai package dibaca Yosys lewat slang | dua uji yang berjalan bersamaan pernah menimpa berkas program yang sama sehingga gagal palsu | 13 uji SVA Bab 4 sampai 14 |
