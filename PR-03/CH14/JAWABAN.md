# Jawaban Bab 14: pipeline lima tahap (PR-D3.14)

| Item | Status | Bukti |
|---|---|---|
| NB14-001 sampai 004 | DONE | [notebook](notebook/NB_CH14.ipynb), CSV di [evidence/chapter14](../evidence/chapter14/) |
| HDS14-001 | DONE | bagian di bawah, [HDS14-001.log](../evidence/chapter14/HDS14-001.log) |
| RTL14-001 sampai 005 | DONE | log per ID di [evidence/chapter14](../evidence/chapter14/) |
| ISA14-001 sampai 005 | DONE | [ISA14_GNU_SPIKE.log](../evidence/chapter14/ISA14_GNU_SPIKE.log), [RAW](../evidence/chapter14/ISA14-004_RAW.log), [BRANCH](../evidence/chapter14/ISA14-005_BRANCH.log) |
| Functional Evidence Package, regresi rilis | DONE | [RTL14-RILIS.log](../evidence/chapter14/RTL14-RILIS.log) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

**Batas yang selalu ikut:** pipeline ini hanya benar untuk program *bebas hazard*. Ia kandidat, bukan prosesor siap pakai.

## Gagasannya

Lima instruksi dikerjakan bersamaan, masing-masing di tahap yang berbeda. Setiap instruksi tetap butuh lima siklus. Yang membaik adalah jaraknya: sesudah pipa penuh, satu instruksi selesai di setiap siklus.

| Istilah | Arti | Angka di sini |
|---|---|---|
| latency | dari diambil sampai commit | 5 siklus |
| initiation interval | jarak antarinstruksi yang masuk | 1 siklus |
| throughput | commit per siklus saat pipa penuh | 1 |
| CPI | total siklus dibagi jumlah instruksi | (N + 4) / N |

N instruksi butuh N + 4 siklus. Untuk N = 5: 9 siklus. Untuk N = 20: 24 siklus.

## Profil bebas hazard

| Aturan | Sebab | Pemilik |
|---|---|---|
| sumber tidak boleh ditulis oleh tiga instruksi sebelumnya | hasil baru masuk register di WB | Bab 15 |
| load tidak boleh tepat sesudah store | keduanya butuh port memori di siklus yang sama | Bab 15 |
| lompatan yang diambil hanya boleh instruksi terakhir | instruksi di belakangnya sudah telanjur diambil | Bab 16 |

Larangan kedua datang dari keputusan proyek (ADR-PL-002), bukan dari ISA. Profil diperiksa program `periksa_profil()` sebelum simulasi, jadi bukan anggapan.

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB14-001 | tumpang tindih sebagai jadwal | penjadwal token | Python | N = 1, 2, 5, 20 | majukan satu tahap per siklus | N + 4 siklus | NB14-001_ruang_waktu.csv |
| NB14-002 | arti dan waktu dipisah | dua jejak | Python, RTL | program 10 instruksi | sejajarkan nomor commit | tiap commit = langkah berikutnya | NB14-002_*.csv |
| NB14-003 | profil yang bisa dijalankan | pembangkit program | Python | seed, kelas instruksi | pilih sumber aman | RAW ditolak sebelum simulasi | NB14-003_*.csv |
| NB14-004 | pemeriksa mana yang berbunyi | 12 mutan | Python, RTL | log RTL14-005 | cocokkan prediksi | kelas kegagalan sesuai | NB14-004_mutasi.csv |
| HDS14-001 | satu HDS dari arti sampai bukti | rekonstruksi HDS-PL-026 | diagram, Python, Icarus | ADDI, XOR, ORI | prediksi, mutan, repair | siklus 5: x5 = 17 | HDS14-001_pipa.csv |
| RTL14-001 | valid dan isi bergerak bersama | register pipa | Icarus, Verilator, Yosys | 2000 siklus acak | bandingkan | reset mencabut valid; tahan menahan keduanya | RTL14-001.log |
| RTL14-002 | identitas lewat struct | IF/ID dan ID/EX | Icarus, Verilator, Yosys | instruksi berganti tiap siklus | periksa tiap field | potret satu instruksi | RTL14-002.log |
| RTL14-003 | hasil dan tujuan tetap sepasang | EX/MEM dan MEM/WB | Icarus, Verilator, Yosys | 1500 token berbeda | periksa pemilik | semua field satu token | RTL14-003.log |
| RTL14-004 | izin | gerbang commit | Icarus, Verilator, Yosys | 1536 kombinasi | habis | hanya token sah yang diizinkan | RTL14-004.log |
| RTL14-005 | pipeline utuh | integrasi | Icarus, Verilator, SVA | terarah dan acak bebas hazard | dua pembanding | arti dan jadwal cocok | RTL14-005.log |
| ISA14-001 | arti tetap saat tumpang tindih | 10 instruksi aritmetika | GNU, Spike, RTL | `delapan-alu` | prediksi, bandingkan | commit siklus 5 sampai 14 | ISA14_ringkas.csv |
| ISA14-002 | load membawa datanya sendiri | load dan ALU | GNU, Spike, RTL | `load-dan-alu` | cek jarak | setiap load ke rd-nya | ISA14_ringkas.csv |
| ISA14-003 | store berurutan | SB, SH, SW | GNU, Spike, RTL | `store-bebas` | cek strobe | hanya byte tujuan berubah | ISA14_ringkas.csv, RTL14-005 M6 |
| ISA14-004 | batas, bukan cacat tersembunyi | RAW sengaja | Python, RTL | `addi x5`, lalu `add x6, x5, x5` | periksa profil, amati | ditandai milik Bab 15 | ISA14-004_RAW.log |
| ISA14-005 | jalur yang salah | branch diambil | Python, RTL | branch dan tiga instruksi muda | gambar isi pipa | ditandai milik Bab 16 | ISA14-005_BRANCH.log |

## RTL14-002 dan RTL14-003: setiap field punya pemakai

| Batas | Field | Dipakai di | HDS |
|---|---|---|---|
| IF/ID | pc, insn | ID, jejak | PL-011 |
| ID/EX | rs1_data, rs2_data, imm, alu_op, a_sel, b_sel, wb_sel | EX | PL-012 |
| ID/EX | funct3, is_branch, is_jal, is_jalr | EX, alur kontrol | PL-012, 023 |
| ID/EX | rd, rf_we, is_load, is_store, mem_*, status | MEM dan WB, dibawa saja | PL-015, 034 |
| EX/MEM | result, store_data, mem_size, mem_unsigned | MEM | PL-013, 024 |
| EX/MEM | wb_data, next_pc, rd, rf_we, status, target_mis | WB, dibawa saja | PL-013, 034 |
| MEM/WB | rd, data, rf_we, status | gerbang commit, register file | PL-014, 025, 026 |
| MEM/WB | store, store_addr, store_wdata, store_wstrb | port memori | PL-014, 027, 029 |
| MEM/WB | pc, insn, next_pc, mem_read | catatan commit | PL-030 |
| semua | valid | tahap berikutnya | PL-016 sampai 019 |

Tidak ada field tanpa pemakai. Perhatikan `rd`: EX dan MEM tidak memakainya sama sekali. Ia tetap dibawa, karena di WB decoder sudah mengerjakan instruksi lain.

## HDS14-001: HDS-PL-026 dari arti sampai bukti

**HDS-PL-026: register tujuan dan datanya harus berasal dari token yang sama.**

### Posisi di delapan tingkat

| Tingkat | Isi untuk PL-026 |
|---|---|
| L0 kebutuhan | hasil instruksi masuk ke register yang dimaksud |
| L1 arsitektur prosesor | pipeline lima tahap, commit berurutan |
| L2 tanggung jawab | jaga hubungan instruksi dan hasilnya sampai commit |
| L3 kontrak HDS | tujuan dan data satu token. **PL-026 ada di tingkat ini** |
| L4 blok | decode, register pipa, pemilih writeback, gerbang commit, register file |
| L5 RTL | `rd` di tiga struct, `mem_wb_d.rd = ex_mem_o.rd` |
| L6 bukti | dua model, scoreboard, assertion, mutan |
| L7 fisik | flip-flop dan jalur kawat; belum dikerjakan |

### Empat pemilik

| Pemilik | Siapa | Pertanyaannya |
|---|---|---|
| identitas | decode, lalu ID/EX, EX/MEM, MEM/WB | register mana? |
| nilai | ALU atau MEM, lalu pemilih writeback | berapa? |
| wewenang | gerbang commit: valid dan status | boleh? |
| state arsitektur | register file | di mana disimpan? |

### HDS ke blok tidak satu banding satu

| Pola | Bentuk | Contoh di proyek ini |
|---|---|---|
| A | satu HDS, satu blok utama | PL-006 (x0 tetap nol): register file |
| B | satu HDS, beberapa blok | PL-026: decode, pipa, writeback, commit, register file |
| C | beberapa HDS, satu blok | `edurv32_pipe_reg` memenuhi PL-016 sampai 019 dan 031 |
| D | satu aturan, lintas blok | reset dan identitas instruksi |

Jadi tidak ada modul bernama "PL-026". Menutup PL-026 juga belum menutup prosesornya: masih ada HDS lain, antarmuka, timing, dan paket rilis.

### Empat belas langkah

| Langkah | Isi |
|---|---|
| 1 kebutuhan dan arti | `addi x5, x2, 7` di 0x1000, x2 = 10. Hasil 17, PC berikutnya 0x1004. ISA tidak menyebut siklus |
| 2 stimulus | T0 ADDI x5; T1 `xor x9, x6, x7`; T2 `ori x12, x10, 3`. T1 dan T2 memberi nomor register yang bisa tertukar |
| 3 ramalan | x5 tetap sampai siklus 4; siklus 5: commit, rd = 5, data = 17 |
| 4 arsitektur | rd sudah diketahui di ID, data baru ada sesudah EX. Jadi rd harus disimpan sambil menunggu |
| 5 HDS | PL-026, didukung PL-015, 025, 030 |
| 6 model | `arsitektur.py` menjawab apa; `jadwal_pl.py` menjawab kapan |
| 7 RTL | rd ditangkap di ID/EX, diteruskan dua kali, dipakai gerbang commit |
| 8 verifikasi | scoreboard, jadwal, dan assertion semuanya PASS |
| 9 cacat sengaja | rd diambil dari token yang lebih muda |
| 10 divergensi pertama | baris 0: rd harus 5, ternyata 12; data tetap 17 |
| 11 akar masalah | pasangan tujuan dan data putus di batas MEM/WB. ALU tidak salah |
| 12 repair | rd kembali dari token pemilik; regresi penuh lulus |
| 13 bukti | program, jejak siklus, log FAIL dan PASS, hash |
| 14 arti untuk produk | satu contoh hubungan terbukti. Tidak membuktikan hazard, timing, atau silikon |

### Jalan di setiap siklus, dari RTL

| Siklus | IF | ID | EX | MEM | WB | Yang berubah |
|---|---|---|---|---|---|---|
| 1 | ADDI | - | - | - | - | tidak ada |
| 2 | XOR | ADDI | - | - | - | tidak ada |
| 3 | ORI | XOR | ADDI | - | - | tidak ada, 17 baru dihitung |
| 4 | - | ORI | XOR | ADDI | - | tidak ada |
| 5 | - | - | ORI | XOR | ADDI | **x5 = 17** |
| 6 | - | - | - | ORI | XOR | x9 = 0x101 |
| 7 | - | - | - | - | ORI | x12 = 0xA0B |

### Catatan tentang cacat di buku

Buku menulis rd diambil dari *register ID/EX*, lalu hasilnya rd = 12. Pada saat MEM/WB menangkap ADDI, register ID/EX berisi XOR (rd = 9). Yang berisi ORI (rd = 12) adalah IF/ID. Karena itu kedua versi diuji: mutan M1 memberi 9, mutan M2 memberi 12. Kesimpulan buku tetap sama: nilainya benar, pemiliknya salah.

Divergensinya sudah ada di register MEM/WB sebelum tepi clock tempat register ditulis. Di pembanding commit, ia terlihat di siklus yang sama.

## ISA14-004 dan ISA14-005: kegagalan yang memang milik bab lain

`addi x5, x0, 9`, lalu `add x6, x5, x5`, dengan x5 semula 1000. Seharusnya 18.

| Jarak | Hasil RTL | Putusan pemeriksa profil |
|---|---|---|
| 1, 2, 3 | 2000, memakai x5 lama | ditolak, milik Bab 15 |
| 4 | 18 | boleh |

Untuk `beq` yang diambil ke 0x10, tiga instruksi di 0x4, 0x8, dan 0xC sudah masuk pipa ketika ia sampai di WB. Yang pertama ikut commit (PC 0x4, seharusnya 0x10). Obatnya *flush* di Bab 16.

Keduanya tidak diperbaiki di sini. Menyelipkan NOP lalu menyebut branch sudah didukung akan menyembunyikan batasnya.

## Dua pertanyaan, dua pembanding

| Mutan | Hasil akhir program | Yang menangkap |
|---|---|---|
| M4, valid WB terlambat satu siklus | bisa tetap benar | pembanding jadwal |
| M9, M10, rd dari token lain | salah | pembanding arsitektur |
| M5, slot kosong menulis register | bisa tetap benar | pemeriksa efek tanpa commit |
| M1, valid tidak ikut reset | bisa tetap benar | pemeriksa reset |

## Salah paham yang diluruskan (Tabel 14.26)

| Kalimat yang keliru | Yang benar |
|---|---|
| pipeline berarti satu instruksi satu siklus | latensinya tetap lima |
| lima tahap adalah pilihan produksi yang benar | baru kandidat, dipilih di Bab 19 |
| register akhir cocok berarti waktunya benar | M4 dan M5 membantahnya |
| gelembung adalah NOP | gelembung adalah slot tidak valid; isinya boleh apa saja |
| forwarding sudah termasuk | belum, Bab 15 |
| tumpang tindih di simulasi berarti chip lebih cepat | butuh sintesis dan timing |

## Functional Evidence Package

| Folder di buku | Letak di sini |
|---|---|
| architecture, hds | [HDS](../requirements/HDS.md), [DECISION_RECORD](../requirements/DECISION_RECORD.md) |
| selected_hds, ip_mapping, golden_trace | bagian HDS14-001 |
| reference_model | `CH11/model/arsitektur.py`, `model/jadwal_pl.py` |
| rtl, tb, assertions, programs | `rtl/`, `tb/`, `assertions/`, program di `model/jadwal_pl.py` |
| coverage, mutations, evidence | [evidence/chapter14](../evidence/chapter14/) |
| release_candidate | RTL14-RILIS: 357 program, 6.552 commit, 9.928 siklus |

Isi pipa 0 sampai 5 semuanya pernah terjadi. Reset mendadak diuji pada kelima kedalaman.

## Batasan

- Belum ada forwarding, stall, dan flush. Program biasa buatan compiler **tidak** akan berjalan benar.
- Status memakai lima kategori seperti Bab 11, bukan satu bit `misaligned` seperti contoh struct di buku.
- Buku memulai contoh di PC 0x1000. Nilai reset proyek tetap 0; PC awal contoh dipasang testbench.
- Tidak ada klaim kecepatan, area, daya, atau pemilihan UtilityCore.
