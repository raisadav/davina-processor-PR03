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
