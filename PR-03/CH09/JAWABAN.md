# Jawaban Bab 9: unit kontrol dan eksekusi RV32I non-memori (PR-D2.09)

| Item | Status | Bukti |
|---|---|---|
| NB9-001 sampai 004 | DONE | [notebook](notebook/NB_CH09.ipynb), CSV di [evidence/chapter09](../evidence/chapter09/) |
| RTL9-001 sampai 005 | DONE | log per ID di [evidence/chapter09](../evidence/chapter09/) |
| ISA9-001 sampai 005 | DONE | [ISA9_GNU.log](../evidence/chapter09/ISA9_GNU.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log), notebook |
| Mini-project program digerakkan instruksi | DONE | [MP09-PROGRAM.log](../evidence/chapter09/MP09-PROGRAM.log), [jejak RTL](../evidence/chapter09/MP09-PROGRAM_jejak.csv) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB9-001 | satu kelas, satu kata kontrol | tabel kontrol | Python, spesifikasi, HDS | 13 kata | dekode, turunkan kontrol | tepat satu status per kata | nb9_001_control_table.csv |
| NB9-002 | oracle independen | unit test oracle | Python | kata sah, cacat, deferred | uji, pasang satu harapan salah, perbaiki | harapan salah gagal, lalu PASS | notebook |
| NB9-003 | cacat dikenali dari field pertama | sembilan mutasi | Python, RTL9-005 | calon kata terpendek | mutasi, cari pengaktif | field pertama yang berbeda tercatat | NB9-003_mutasi.csv |
| NB9-004 | instruksi menjadi perubahan state | jejak program | Python, Icarus, Spike | program mini-project | jejak per instruksi | sama dengan RTL dan Spike | NB9-004_jejak.csv |
| RTL9-001 | kontrol kombinasional | unit kontrol | Icarus, Verilator, Yosys | 4096 kombinasi habis dan terarah | matriks | sama dengan tabel kelas | RTL9-001_matriks.csv |
| RTL9-002 | status eksklusif | assertion status | Icarus, Verilator | habis | invariant dan injeksi | tidak ada tulis saat deferred atau ilegal | RTL9-002.log |
| RTL9-003 | kontrol menggerakkan datapath | kontrol + Bab 8 | Icarus, Verilator, Python | kelas aritmetika, acak | bandingkan operand dan writeback | rute sesuai kelas | RTL9-003.log |
| RTL9-004 | kontrol menggerakkan alur | kontrol + Bab 7 | Icarus, Verilator, Python | branch dan jump | bandingkan PC dan link | cabang tidak menulis rd | RTL9-004.log |
| RTL9-005 | commit aman | slice non-memori | Icarus, Verilator, Python | terarah dan acak | scoreboard semua register dan PC | sembilan mutan tertangkap | RTL9-005.log |
| ISA9-001 | operasi sama, B berbeda | ADD dan ADDI | GNU, Python | x5 = 7, x12 = 11, imm = 12 | dekode, jalankan | 18 dan 19 | ISA9_kontrol.csv |
| ISA9-002 | dua rute immediate U | LUI dan AUIPC | GNU, Spike | PC 0x100 | hitung | 12345000 dan 12345100 | ISA9_kontrol.csv |
| ISA9-003 | redirect dan link | JAL dan JALR 8(x5) | GNU, Python | x5 = 0x1001 | hitung target dan link | 240/204 dan 1008/208 | notebook |
| ISA9-004 | bit rd bukan izin tulis | BEQ | GNU, Python | bit [11:7] = 12 | sapu semua nilai | rf_we selalu 0 | notebook |
| ISA9-005 | deferred bukan ilegal | LW | GNU, Python | `lw x10, 12(x5)` | status dan kewajiban Bab 10 | deferred, tidak menulis | notebook |

Perintah: `python3 tools/regresi.py --id <ID>` dan `python3 tools/isa_hari2.py`.

## Tabel kontrol

| Kelas | imm | Operasi | A | B | Writeback | rf_we | Alur | Status |
|---|---|---|---|---|---|---|---|---|
| OP | - | decode Bab 6 | rs1 | rs2 | ALU | 1 | - | supported |
| OP-IMM | I | decode Bab 6 | rs1 | imm | ALU | 1 | - | supported |
| LUI | U | ADD (tidak dipakai) | rs1 | rs2 | imm | 1 | - | supported |
| AUIPC | U | ADD | PC | imm | ALU | 1 | - | supported |
| JAL | J | ADD (tidak dipakai) | rs1 | rs2 | PC+4 | 1 | jal | supported |
| JALR | I | ADD (tidak dipakai) | rs1 | rs2 | PC+4 | 1 | jalr | supported bila funct3 = 000 |
| BRANCH | B | ADD (tidak dipakai) | rs1 | rs2 | - | 0 | branch | supported kecuali funct3 010, 011 |
| LOAD, STORE, MISC-MEM, SYSTEM | - | - | - | - | - | 0 | - | deferred |
| lainnya atau cacat | - | - | - | - | - | 0 | - | illegal |

**Supported, deferred, illegal.** Supported: sah dan bisa dijalankan. Deferred: sah menurut ISA, tetapi prosesor ini belum punya jalurnya. Illegal: bukan pengkodean yang sah. Deferred dan illegal sama-sama tidak boleh mengubah state.

## Prediksi 9.1.2

| Instruksi | ALU-A | ALU-B | Yang ditulis ke rd |
|---|---|---|---|
| ADDI | rs1 | immediate I | hasil ALU |
| LUI | tidak dipakai | tidak dipakai | immediate U |
| AUIPC | PC | immediate U | hasil ALU |
| JAL | target dihitung alur kontrol | - | PC+4 |
| BEQ | rs1 ke pembanding | rs2 ke pembanding | tidak ada |

## Program mini-project dan state akhir

Program buku, ditambah loop, BLT/BLTU, panggil dan kembali, serta satu LOAD penutup.

| Register | Nilai | Asal |
|---|---|---|
| x1 | 00000054 | link dari `jal x1, .+12` |
| x3 | 00010008 | 0x10005 + 3 |
| x4 | 1 | sltu 3 < 0x10008 |
| x5 | 00000014 | auipc dengan imm 0 = PC |
| x7, x8 | 00000024 | link JAL, lalu disalin |
| x10 | 6 | loop 3 + 2 + 1 |
| x12 | 0 | instruksinya dilewati BLT |
| x15 | 41 | 40 + 1 sesudah kembali dari jalr |
| PC | 00000064 | berhenti di LOAD (deferred) |

30 instruksi pertama sama dengan Spike. Instruksi ke-31 adalah LOAD: Spike bisa menjalankannya, EduRV-32 Bab 9 menahannya.

## Catatan akar masalah: BRANCH merusak register

- **Tanda:** sesudah `bne`, x12 berubah padahal branch tidak punya rd (RTL9-005 M5).
- **Yang tetap benar:** keputusan cabang dan PC.
- **Divergensi pertama:** `rf_we_o` pada kelas BRANCH.
- **Akar masalah:** write enable dianggap ada karena bit [11:7] terisi. Pada format B, bit itu bagian immediate.
- **Requirement yang dilanggar:** HDS-CTL-010 dan HDS-CTL-017.
- **Perbaikan:** `rf_we` = 0 untuk BRANCH.
- **Regresi:** RTL9-001, 002, 004, 005; RTL asli lulus lagi.
- **Pelajaran uji:** bila bit [11:7] kebetulan 0, mutan ini tidak terlihat karena x0 tidak bisa ditulis. Vektornya harus memakai bit [11:7] bukan nol.

## Batasan

- LOAD dan STORE deferred sampai Bab 10. FENCE, ECALL, EBREAK tetap deferred.
- Tidak ada trap. Instruksi yang ditahan membuat PC diam (ADR-CTL-002).
