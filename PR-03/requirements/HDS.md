# Hardware Design Specification, Hari 1 (Bab 1 sampai 6)

Revisi 1.0. Semua blok: SystemVerilog yang bisa disintesis, tanpa primitif vendor atau foundry, tanpa clock hasil logika. Definisi selesai untuk setiap blok: lint bersih, uji lulus, setiap mutan wajib gagal, RTL asli lulus ulang, sintesis tanpa latch atau loop, dan batasannya tercatat.

## Blok kombinasional

### HDS-LOGIC (Bab 1)

| Field | Isi |
|---|---|
| Tujuan | tujuh fungsi gerbang dan operasi mask 32 bit sebagai blok pertama yang terverifikasi |
| Batas | `edurv32_logic_unit`: a_i, b_i 1 bit. `edurv32_mask_unit32`: a_i, b_i 32 bit, op_i 2 bit. `edurv32_bitmask #(WIDTH)` |
| Fungsi | tabel kebenaran di CH01/JAWABAN.md; op 00 AND, 01 OR, 10 XOR, 11 NOT a |
| Perilaku ilegal | tidak ada, semua kode sah |
| Timing | kombinasional, satu sampai dua tingkat |
| Kewajiban uji | habis untuk 1 bit; nol, satu, selang-seling, one-hot, acak untuk 32 bit |

### HDS-MUX, HDS-DECODER, HDS-PRIO, HDS-CMP (Bab 2)

| Blok | Batas | Fungsi | Perilaku ilegal |
|---|---|---|---|
| `edurv32_mux_n` | WIDTH >= 1, SOURCES 2..16, selector `$clog2(SOURCES)` bit | y_o = sumber ke-sel | kode >= SOURCES: y_o = 0, error_o = 1. Parameter di luar batas ditolak saat elaborasi |
| `edurv32_decoder` | N = 5, enable_i | one-hot 2^index | enable 0: semua nol |
| `edurv32_priority_encoder8` | request_i 8 bit | bit terbesar menang | kosong: index 0, valid 0 |
| `edurv32_compare32` | 32 bit | eq, ltu, lt | tidak ada |

Timing: kombinasional. Kedalaman mux dan decoder tumbuh logaritmis terhadap jumlah pilihan; comparator setara dengan penjumlah.

### HDS-ROUTER (mini-project Bab 2)

| Field | Isi |
|---|---|
| Tujuan | memilih satu dari rs1, rs2, rd dan memberi one-hot untuk pemilih register |
| Batas | rs1_i, rs2_i, rd_i 5 bit; sel_i 2 bit; field_o 5 bit; onehot_o 32 bit; illegal_o |
| Fungsi | sel 00 rs1, 01 rs2, 10 rd; onehot_o = 2^field_o |
| Perilaku ilegal | sel 11: field_o = 0, onehot_o = 0, illegal_o = 1 (ADR-CH02-001) |
| Keamanan | one-hot nol berarti tidak ada register terpilih saat selector rusak |
| Kewajiban uji | semua selector, 32 index, silang dengan model, field tertukar, alias decoder |

### HDS-ALU (Bab 4), interface dibekukan

| Port | Arah | Lebar | Arti |
|---|---|---|---|
| a_i, b_i | masuk | 32 | operand; signedness ditentukan operasi |
| operation_i | masuk | 4 | kode operasi |
| result_o | keluar | 32 | hasil |
| zero_o, negative_o | keluar | 1 | hasil = 0; hasil[31] |
| carry_o | keluar | 1 | carry mentah dari a + b, atau a + ~b + 1 |
| overflow_o | keluar | 1 | hasil signed keluar jangkauan |
| illegal_o | keluar | 1 | kode tidak didukung |

| Kode | Operasi | Hasil | carry | overflow |
|---|---|---|---|---|
| 0 | ADD | a + b mod 2^32 | carry unsigned | tanda operand sama, tanda hasil beda |
| 1 | SUB | a - b mod 2^32 | 1 = tanpa borrow | tanda operand beda, tanda hasil beda dari a |
| 2, 3, 4 | AND, OR, XOR | bitwise | 0 | 0 |
| 5, 6, 7 | SLL, SRL, SRA | geser b[4:0] | 0 | 0 |
| 8, 9 | SLT, SLTU | 0 atau 1 | 0 | 0 |
| A..F | ilegal | 0, zero 1, negative 0 | 0 | 0, illegal 1 |

| Field | Isi |
|---|---|
| Timing | satu siklus kombinasional; jalur terpanjang diperkirakan carry 32 bit lalu mux hasil. Belum diukur |
| Kewajiban uji | nilai batas 0, 1, 2, 7FFFFFFF, 80000000, FFFFFFFE, FFFFFFFF, AAAAAAAA, 55555555; acak per operasi; kode A..F; invariant; delapan mutan |
| Batasan | tidak memunculkan trap; `illegal_o` hanya melaporkan |

### HDS-DEC (Bab 6)

| ID | Requirement |
|---|---|
| HDS-DEC-001 | instruksi 32 bit |
| HDS-DEC-002 .. 007 | opcode [6:0], rd [11:7], funct3 [14:12], rs1 [19:15], rs2 [24:20], funct7 [31:25] |
| HDS-DEC-008 | immediate I, S, B, U, J mengikuti peta bit spesifikasi |
| HDS-DEC-009 | tanda I, S, B, J berasal dari bit 31 |
| HDS-DEC-010 | bit 0 immediate B dan J nol |
| HDS-DEC-011 | kombinasi OP sah ke kode ALU beku |
| HDS-DEC-012 | kombinasi OP-IMM sah ke kode ALU beku |
| HDS-DEC-013 | opcode selain OP/OP-IMM tidak ditandai ilegal aritmetika |
| HDS-DEC-014 | kombinasi OP/OP-IMM yang tidak didukung ditandai ilegal |
| HDS-DEC-015 | interface ALU dan register file tidak berubah |

Jenis immediate: 0 I, 1 S, 2 B, 3 U, 4 J; 5..7 memberi imm 0 dan `illegal_kind_o` 1. Saat decode tidak sah `alu_operation_o` = 0, dan pemakai wajib melihat `valid_o`. `operand_b_is_imm_o` = 1 untuk semua opcode OP-IMM, termasuk yang ilegal.

## Blok berstate

### HDS-SEQ (Bab 3)

| Field | Isi |
|---|---|
| Tujuan | register, pencacah, FSM, dan sinkronisator sebagai dasar PC, register file, dan kontrol |
| Inventaris state | q (WIDTH), count (WIDTH), state 2 bit (fsm3), state 3 bit (ctrl_seq), meta dan sync (sync2) |
| Kejadian pembaruan | tepi naik clk_i; prioritas reset, enable, arah |
| Reset | sinkron, aktif tinggi, nilai 0 atau IDLE; `edurv32_dff` sengaja tanpa reset |
| Next-state | tabel di CH03/JAWABAN.md |
| Pemulihan | kode state ilegal kembali ke IDLE pada tepi berikutnya dengan keluaran nol |
| Batas waktu tunggu | tidak ada; FSM menunggu tanpa batas (dicatat sebagai batasan) |
| CDC/RDC | hanya `edurv32_sync2` yang menerima masukan asinkron, satu bit level. Bus dan pulsa tidak didukung |
| Kewajiban uji | reset, tangkap, tahan, batas, injeksi kode ilegal, SVA, tepi turun sebagai mutan |

### HDS-RF (Bab 5), interface dibekukan

`edurv32_regfile`: clk_i, raddr1_i, raddr2_i, rdata1_o, rdata2_o, we_i, waddr_i, wdata_i.

| ID | Requirement | Asal |
|---|---|---|
| HDS-RF-001 | 32 alamat, 0 sampai 31 | ISA |
| HDS-RF-002 | setiap register 32 bit | ISA |
| HDS-RF-003 | baca x0 selalu 0 | ISA |
| HDS-RF-004 | tulis ke x0 tidak mengubah nilainya | ISA |
| HDS-RF-005 | dua port baca kombinasional yang independen | proyek |
| HDS-RF-006 | kedua port boleh memilih register yang sama dan nilainya sama | proyek |
| HDS-RF-007 | satu port tulis sinkron tepi naik | proyek |
| HDS-RF-008 | register bukan nol berubah hanya bila we_i = 1 di tepi aktif | proyek |
| HDS-RF-009 | alamat sama: lama sebelum tepi, baru sesudahnya | proyek (ADR-RF-002) |
| HDS-RF-010 | tanpa masukan reset fungsional | proyek (ADR-RF-001) |
| HDS-RF-011 | tanpa SRAM foundry, RAM FPGA, atau primitif vendor | proyek |
| HDS-RF-012 | alamat atau kontrol tak dikenal harus terdeteksi, tidak disamarkan | proyek |

State: 31 register 32 bit yang teramati. Isinya tidak terdefinisi sebelum ditulis. Jalur baru: alamat baca, mux 32 ke 1, ALU, hasil, dalam satu siklus.

# Hari 2 (Bab 7 sampai 10)

Revisi 1.1. Definisi selesai tetap sama. Nomor mengikuti tabel di buku; isinya diparafrase.

### HDS-PC dan HDS-CF (Bab 7), interface dibekukan

`edurv32_pc`: clk_i, rst_ni, next_pc_i, pc_o. `edurv32_branch_compare`: rs1_i, rs2_i, funct3_i, taken_o, illegal_o. `edurv32_control_flow`: pc_i, rs1_i, rs2_i, imm_i, funct3_i, tiga kelas, next_pc_o, link_o, dan status.

| ID | Requirement | Asal |
|---|---|---|
| HDS-PC-001 | state PC 32 bit | ISA |
| HDS-PC-002 | reset memberi 0x00000000 | proyek |
| HDS-PC-002A | reset aktif rendah dan asinkron; pelepasan reset dan RDC di luar bukti Bab 7 | proyek |
| HDS-PC-003 | tanpa redirect sah, next PC = PC + 4 | ISA |
| HDS-CF-001 | BEQ dan BNE memakai kesamaan rs1 dan rs2 | ISA |
| HDS-CF-002 | BLT dan BGE memakai banding signed | ISA |
| HDS-CF-003 | BLTU dan BGEU memakai banding unsigned | ISA |
| HDS-CF-004 | target cabang yang diambil = PC + imm B | ISA |
| HDS-CF-005 | target JAL = PC + imm J | ISA |
| HDS-CF-006 | target JALR = rs1 + imm I dengan bit 0 dinolkan | ISA |
| HDS-CF-007 | link JAL dan JALR = PC + 4 | ISA |
| HDS-CF-008 | cabang yang tidak diambil memilih PC + 4 | ISA |
| HDS-CF-009 | alamat target diperiksa terhadap IALIGN = 32 | ISA |
| HDS-CF-010 | misaligned dilaporkan, tanpa klaim trap | proyek |
| HDS-CF-011 | funct3 branch atau JALR yang tidak sah menghasilkan illegal | ISA |
| HDS-CF-012 | lebih dari satu kelas sekaligus adalah illegal | proyek |
| HDS-CF-013 | interface Bab 4 sampai 6 tidak berubah | proyek |

State: 32 bit PC. Jalur baru: register file, pembanding, mux next PC, setup PC.

### HDS-DP (Bab 8), interface dibekukan

`edurv32_alu_a_select`, `edurv32_alu_b_select`, `edurv32_wb_select`, `edurv32_datapath_select`.

| ID | Requirement |
|---|---|
| HDS-DP-001 | dua sumber register dari port baca Bab 5 |
| HDS-DP-002 | ALU-A: 0 rs1, 1 PC |
| HDS-DP-003 | ALU-A kode 2 dan 3: illegal, operand aman |
| HDS-DP-004 | ALU-B: 0 rs2, 1 immediate |
| HDS-DP-005 | operand dan kode operasi masuk ALU Bab 4 tanpa perubahan interface |
| HDS-DP-006 sampai 008 | writeback: 0 hasil ALU, 1 PC + 4, 2 immediate |
| HDS-DP-009 | writeback kode 3: illegal, data aman |
| HDS-DP-010 | bila tulis diminta, data terpilih di-commit sinkron oleh register file |
| HDS-DP-011 | x0 mengandalkan Bab 5, tidak dibuat ulang |
| HDS-DP-012 | rd sama dengan rs1 atau rs2: sumber lama, tujuan baru |
| HDS-DP-013 | PC + 4 konsisten dengan link Bab 7 |
| HDS-DP-014 | semua keluaran pasti |
| HDS-DP-015 | tidak ada transaksi memori |
| HDS-DP-016 | selector diberikan dari luar sampai Bab 9 |
| HDS-DP-017 | interface Bab 4 sampai 7 tidak berubah |

### HDS-CTL (Bab 9), interface dibekukan

`edurv32_control_unit`: opcode_i, funct3_i, tiga sinyal decode ALU; keluaran jenis immediate, operasi, selector, rf_we, kelas alur, dan status.

| ID | Requirement |
|---|---|
| HDS-CTL-001 | kelas diturunkan dari field dan decode Bab 6 |
| HDS-CTL-002, 003 | kode ALU Bab 4 dan selector Bab 8 dipertahankan |
| HDS-CTL-004 | OP: rs1, rs2, writeback ALU, tulis |
| HDS-CTL-005 | OP-IMM: rs1, imm I, writeback ALU, tulis |
| HDS-CTL-006 | LUI: writeback imm U, tulis |
| HDS-CTL-007 | AUIPC: PC, imm U, ADD, writeback ALU, tulis |
| HDS-CTL-008, 009 | JAL dan JALR: kelas alur, writeback PC + 4, tulis |
| HDS-CTL-010 | BRANCH: imm B, kelas branch, tidak menulis |
| HDS-CTL-011 sampai 013 | LOAD, STORE, MISC-MEM, SYSTEM: deferred, tidak commit |
| HDS-CTL-014 sampai 016 | aritmetika, JALR, atau BRANCH yang cacat: illegal |
| HDS-CTL-017 | illegal atau deferred tidak pernah menulis register |
| HDS-CTL-018 | tepat satu status: supported, deferred, atau illegal |
| HDS-CTL-019 | semua keluaran pasti |
| HDS-CTL-020 | eksekusi memori dan trap di luar lingkup |

### HDS-MEM (Bab 10), interface dibekukan

`edurv32_mem_decode`, `edurv32_mem_path`, `edurv32_load_unit`, `edurv32_store_unit`, `edurv32_mem_compose`. Port memori: mem_addr_o, mem_read_o, mem_write_o, mem_wdata_o, mem_wstrb_o, mem_rdata_i.

| ID | Requirement |
|---|---|
| HDS-MEM-001 | alamat efektif = rs1 + immediate 12 bit bertanda, modulo 2^32 |
| HDS-MEM-002, 003 | alamat per byte; little-endian |
| HDS-MEM-004, 005 | LB, LH, LW, LBU, LHU dan SB, SH, SW diterima |
| HDS-MEM-006 | funct3 lain illegal |
| HDS-MEM-007, 008 | alamat port berakhiran 00; dua bit bawah memilih jalur byte |
| HDS-MEM-009 sampai 013 | LB dan LH menyalin tanda; LBU dan LHU mengisi nol; LW utuh |
| HDS-MEM-014 sampai 016 | SB satu strobe, SH dua, SW empat, data digeser ke jalurnya |
| HDS-MEM-017 sampai 019 | byte selalu rata; halfword genap; word kelipatan 4 |
| HDS-MEM-020, 021 | misaligned dilaporkan; permintaan dan commit ditahan |
| HDS-MEM-022 | load rata ke x0 tetap membaca memori |
| HDS-MEM-023 | store tidak pernah menulis register |
| HDS-MEM-024 | load rata memilih data memori untuk writeback akhir |
| HDS-MEM-025 | selector writeback kode 3 tetap cadangan; memakai mux commit tahap kedua |
| HDS-MEM-026 | keluaran kontrol Bab 9 tidak diubah |
| HDS-MEM-027 | load/store rata menjadi supported; misaligned punya status sendiri; kelas lain tetap deferred |
| HDS-MEM-028 | semua keluaran pasti |
| HDS-MEM-029 | data baca datang di siklus yang sama |
| HDS-MEM-030 | cache, bus, FENCE, trap, dan timing di luar lingkup |

## Hari 3 (Bab 11 sampai 14)

Port inti, sama untuk ketiga organisasi: `clk_i`, `rst_ni`, `imem_addr_o`, `imem_rdata_i`, `mem_addr_o`, `mem_read_o`, `mem_write_o`, `mem_wdata_o`, `mem_wstrb_o`, `mem_rdata_i`, ditambah port jejak. Pipeline menambah `fetch_valid_i` dan `occupancy_o`.

### HDS-CORE (Bab 11), `edurv32_singlecycle_core`

| ID | Requirement |
|---|---|
| HDS-CORE-001, 002 | alamat instruksi = PC; kata datang di siklus yang sama |
| HDS-CORE-003, 004 | reset PC 0; x0 tetap milik register file |
| HDS-CORE-005 sampai 008 | field, immediate, kontrol, dan selector dari blok beku Bab 6, 8, 9; LOAD/STORE dipetakan dari status deferred Bab 9 |
| HDS-CORE-009, 016 | selector writeback kode 3 tetap cadangan; data load lewat mux commit tahap kedua |
| HDS-CORE-010, 011 | alamat efektif = rs1 + immediate memakai ALU yang sama |
| HDS-CORE-012, 013 | alur kendali Bab 7 dan port memori Bab 10 tidak berubah |
| HDS-CORE-014, 015 | load ke x0 tetap membaca; store tidak menulis register |
| HDS-CORE-017, 018 | FENCE, ECALL, EBREAK deferred; kata tak dikenal illegal |
| HDS-CORE-019, 020 | diterima hanya bila supported dan tanpa status lain; PC maju ke calon Bab 7 |
| HDS-CORE-021 | instruksi yang tidak tertangani menahan PC (berhenti di tempat) |
| HDS-CORE-022 | instruksi yang tidak tertangani menahan tulis register |
| HDS-CORE-023 | instruksi yang tidak tertangani menahan tulis memori |
| HDS-CORE-024, 025 | data misaligned dan target misaligned dilaporkan terpisah dari illegal dan deferred |
| HDS-CORE-026, 027 | lima status saling meniadakan; kendali internal yang ilegal dilaporkan illegal |
| HDS-CORE-028 sampai 030 | commit load, non-memori, dan store masing-masing hanya punya efeknya sendiri |
| HDS-CORE-031 sampai 034 | jejak: PC, instruksi, register, memori; semuanya pasti |
| HDS-CORE-035 sampai 037 | model independen; bandingkan divergensi pertama; cacat sengaja harus tertangkap |
| HDS-CORE-038 sampai 040 | memori zero-wait; batas klaim; blok beku tidak disunting |

### HDS-MC (Bab 13), `edurv32_multicycle_core`

| ID | Requirement |
|---|---|
| HDS-MC-001, 002 | hasil arsitektur sama dengan Bab 11; hanya satu instruksi aktif |
| HDS-MC-003 sampai 006, 010 | FETCH menangkap instruksi dan PC-nya; keduanya stabil sampai COMMIT; decode memakai tangkapan itu |
| HDS-MC-007 sampai 009 | DECODE menangkap operand dan immediate; register sementara bukan register arsitektur |
| HDS-MC-011 sampai 020 | reset ke FETCH; F, D, X, lalu M hanya untuk LOAD/STORE, lalu C; yang ditolak boleh D langsung ke C |
| HDS-MC-021 sampai 024 | tulis register, tulis store, dan pembaruan PC hanya di COMMIT |
| HDS-MC-025, 026 | efek dilepas hanya bila diterima |
| HDS-MC-027 sampai 030 | kode 3 tetap cadangan; load ke x0 membaca; store tidak menulis register; PC + 4 dari PC yang ditangkap |
| HDS-MC-031 sampai 037 | perilaku memori dan lompatan sama dengan Bab 7 dan 10; target boleh dihitung lebih awal, tidak boleh dipakai lebih awal |
| HDS-MC-038 sampai 040 | tidak ada handshake memori baru; latensi tidak boleh mengubah hasil |
| HDS-MC-041 sampai 043 | bandingkan di batas commit; periksa urutan fase; 4, 5, atau 3 siklus |
| HDS-MC-044, 045 | enable pasti untuk setiap state; kode state asing dibuang dengan aman **dan dilaporkan illegal** |
| HDS-MC-046 sampai 050 | dua model terpisah; cacat waktu harus tertangkap; bukan bukti pipeline atau timing |

### HDS-PL (Bab 14), `edurv32_pipeline_core`

| ID | Requirement |
|---|---|
| HDS-PL-001 sampai 004 | arti instruksi tetap; token maju dan commit berurutan; commit beda dari hitungan internal |
| HDS-PL-005 sampai 008 | slot kosong tanpa efek; x0 tetap nol; perilaku memori dan penolakan diwarisi |
| HDS-PL-009, 010 | jejak commit dibandingkan dengan model sekuensial; jadwal bukan definisi perilaku ISA |
| HDS-PL-011 sampai 014 | isi IF/ID, ID/EX, EX/MEM, MEM/WB |
| HDS-PL-015 sampai 020 | satu bundle = satu token; tahan berarti data dan valid ditahan bersama; gelembung = valid 0, bukan NOP |
| HDS-PL-021 sampai 024 | tugas IF, ID, EX, MEM hanya untuk token miliknya |
| HDS-PL-025 | WB/COMMIT memberi izin hanya untuk token valid yang diterima |
| **HDS-PL-026** | **register tujuan dan datanya berasal dari token yang sama** |
| HDS-PL-027 sampai 030 | alamat, data, strobe store satu token; register dan memori tidak ditulis sebelum commit; catatan commit punya identitas |
| HDS-PL-031 sampai 035 | reset mengosongkan semua tahap; status ikut token; slot kosong tetap diam walau isinya basi |
| HDS-PL-036 sampai 040 | program uji dinyatakan di dalam atau di luar profil; RAW milik Bab 15; lompatan diambil milik Bab 16; batas ini selalu ditulis |
| HDS-PL-041 sampai 050 | dua model terpisah, uji isi/kuras/reset/status, acak dalam profil, assertion, coverage, mutasi, divergensi pertama, catatan alat |
