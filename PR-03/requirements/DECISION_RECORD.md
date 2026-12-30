# Decision record, Hari 1

Status setiap keputusan: diusulkan dan dipakai di paket ini. Persetujuan Davina dan pembimbing: OPEN.

| ADR | Keputusan | Requirement | Alternatif | Bukti | Trade-off | Ditinjau ulang bila |
|---|---|---|---|---|---|---|
| ADR-CH01-001 | Bitfield Inspector menyimpan kata sebagai integer Python dan mengubahnya ke teks biner hanya untuk tampilan dan pemeriksaan | lebar tetap 32 bit, rekonstruksi persis | teks biner; daftar bit | 1000 kata acak terekonstruksi; MP01-BITFIELD | integer tidak menyimpan lebar, jadi setiap fungsi harus menerima `width` | lebar menjadi campuran, atau butuh nilai X/Z |
| ADR-CH02-001 | selector ilegal: keluaran nol dan `illegal_o` = 1 | perilaku pasti dan terlihat | nol saja; pilih sumber aman | MP02-ROUTER mutan M3 | satu sinyal tambahan yang harus dipakai pemakai blok | bab kontrol menetapkan jalur trap |
| ADR-CH03-001 | sequencer bergaya Moore; kode ilegal kembali ke IDLE | keluaran bebas glitch masukan; pulih sendiri | Mealy; berhenti dan memberi galat | MP03-SEQUENCER M2, M3, SVA | reaksi satu siklus lebih lambat; kejadian ilegal tidak dilaporkan | butuh latensi lebih rendah atau pencatatan galat |
| ADR-ALU-001 | satu penjumlah inferensi 33 bit dipakai ADD dan SUB | sepuluh operasi, carry, overflow | ripple manual; dua penjumlah | RTL4-005; RTL4-002 menunjukkan struktur ripple | struktur ditentukan alat sintesis | STA menunjukkan adder sebagai jalur kritis |
| ADR-ALU-002 | kode A..F memberi hasil nol dan `illegal_o` | kontrol rusak tidak boleh diam | jalankan ADD; keluaran X | mutan M8, invariant | logika default kecil | decoder menjamin kode sah dan area menjadi masalah |
| ADR-RF-001 | register file tanpa reset fungsional | ISA tidak menjanjikan nilai awal | reset semua ke nol | HDS-RF-010; uji memberi tanda "belum ditulis" | perangkat lunak wajib menulis dulu; simulasi 4-state diperlukan | target butuh isi awal pasti atau alasan keamanan |
| ADR-RF-002 | baca kombinasional; lama sebelum tepi, baru sesudahnya; tanpa bypass | HDS-RF-009 | write-through; baca sinkron | mutan M5 | jalur baca ke ALU panjang | pipeline Bab 13 ke atas, atau makro SRAM |
| ADR-DEC-001 | field diambil dengan irisan tetap | posisi field stabil RV32I | decode per format | RTL6-001 | rs2 dan rd keluar walau tidak bermakna | dukungan instruksi 16 bit |
| ADR-DEC-002 | pembangkit immediate terpisah, dipilih `imm_kind_i` | HDS-DEC-008..010 | digabung dalam decoder | RTL6-002, silang GNU | jenis harus dikirim kontrol | area atau timing menuntut penggabungan |
| ADR-DEC-003 | lingkup decode hanya OP dan OP-IMM; opcode lain tidak sah dan tidak ilegal | HDS-DEC-013, 014 | tandai semua opcode lain ilegal | RTL6-003 mutan M3 | legalitas menyeluruh belum ada | kontrol terpadu Bab 8 dan 9 |
| ADR-DEC-004 | `rd` hanya metadata, tanpa writeback; OP-IMM hanya niat | batas Bab 6 | langsung menulis balik | RTL6-005 mutan M3 | hasil OP-IMM belum bisa dipakai | Bab 8 (mux operand) dan Bab 9 (commit) |

## Baseline buku yang diikuti

Tabel keputusan di akhir tiap bab, dan cara paket ini memenuhinya. Tidak ada penyimpangan.

| Bab | Keputusan | Dipilih | Bukti di paket | Ditinjau ulang bila |
|---|---|---|---|---|
| 2 | kendali tidak didukung | keluaran aman dan tanda galat bila antarmuka punya tempat | mux_n, field_router | blok harus sekecil mungkin |
| 3 | kejadian state | tepi naik | mutan tepi turun gagal | IP atau target luar menuntut lain |
| 3 | penugasan | nonblocking untuk semua state | RTL3-006 M2 | tidak dilonggarkan |
| 3 | reset kontrol | sinkron aktif tinggi | RTL3-002 M2, M3 | arsitektur reset produk |
| 3 | reset datapath | hanya bila dituntut | regfile dan dff tanpa reset | nilai awal bisa lolos sebelum ditulis |
| 3 | encoding FSM | biner eksplisit | fsm3, ctrl_seq | timing, daya, atau keamanan menuntut lain |
| 3 | CDC level satu bit | dua tahap | RTL3-006 | pulsa, bus, reset, atau aliran data |
| 3 | menahan aktivitas | clock enable, bukan clock gating | reg_en, counter | sel gating khusus target dipakai |
| 3 | state FSM ilegal | pulih ke IDLE | RTL3-005 M2, MP03 M3 | kebijakan berhenti saat galat |
| 4 | lebar data | 32 bit | ALU | varian RV64 |
| 4 | penjumlah | inferensi 33 bit; ripple hanya model belajar | RTL4-005, RTL4-002 | bukti sintesis atau STA |
| 4 | penggeser | geser variabel, b[4:0] | M6 | bukti PPA atau varian ISA |
| 4 | perbandingan | SLT signed dan SLTU unsigned eksplisit | M4 | hanya dengan bukti ekuivalen |
| 4 | carry dan overflow | dua status terpisah | M3 | lewat ADR |
| 4 | state di ALU | tidak ada | Yosys tanpa latch | multi-siklus atau pipeline |
| 5 | jumlah, lebar, alamat | 32 register, 32 bit, 5 bit | HDS-RF-001, 002 | profil ISA lain |
| 5 | port | dua baca kombinasional, satu tulis tepi naik | RTL5-004 M2, M7; RTL5-001 M2 | mikroarsitektur atau makro |
| 5 | x0 | baca dipaksa nol dan tulis ditahan | RTL5-003, 004 M1 | tidak pernah untuk RV32I |
| 5 | parameterisasi | tetap untuk RV32I | antarmuka beku | kebutuhan pakai ulang nyata |
| 5 | ikatan teknologi | tidak ada | inspeksi | makro disetujui saat implementasi |
| 6 | lebar instruksi | 32 bit | ISA6-005 dengan rv32i | dukungan instruksi terkompresi |
| 6 | field dan immediate | irisan tetap; blok immediate terpisah | ADR-DEC-001, 002 | ISA atau datapath berubah |
| 6 | nomor kode ALU | peta beku Bab 4 | RTL6-003 M4 | ADR yang disetujui |
| 6 | opcode lain, OP-IMM, writeback | tidak ilegal; hanya niat; tidak ada | ADR-DEC-003, 004 | Bab 8 dan 9 |
