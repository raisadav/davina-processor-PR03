# Katalog blok dan potongan HDS

Untuk setiap blok: antarmuka, batas parameter, perilaku ilegal, uji, defect wajib, dan batasan (buku 2.7.1, 4.8.1, 5.8.2). Aturan fungsinya ada di [HDS.md](HDS.md). Semua blok revisi 1.0. Kolom hasil sengaja tidak diulang di sini; lihat [RINGKASAN](../evidence/RINGKASAN.md). Setiap latihan juga memeriksa lint dan sintesis generik tanpa latch atau loop.

## Bab 1 dan 2

| Blok | Antarmuka dan parameter | Kendali ilegal | Uji | Defect wajib | Batasan |
|---|---|---|---|---|---|
| edurv32_logic_unit | a_i, b_i 1 bit; 7 keluaran | tidak ada | RTL01-001 | XOR menjadi OR | 1 bit |
| edurv32_mask_unit32 | a_i, b_i 32; op_i 2 | semua kode sah | RTL01-002 | op 10 memberi OR | op = X tersamar menjadi 0 |
| edurv32_width_review | a_i, b_i 8; count_i 4 | tidak ada | RTL01-003 | F1 sampai F5 | bahan tinjauan, bukan datapath |
| edurv32_bitmask | WIDTH >= 1 | tidak ada | MP01-BITFIELD | mask 16 bit | diuji pada WIDTH = 32 |
| edurv32_mux2_32 | d0_i, d1_i 32; sel_i 1 | tidak ada | LIB02 | masukan tertukar, loop | 2 sumber |
| edurv32_mux_n | WIDTH >= 1; SOURCES 2..16; sel_i `$clog2(SOURCES)` | y_o 0, error_o 1; parameter salah ditolak saat elaborasi | RTL02-001 | kode tak terpakai memilih sumber 0 | kedalaman naik dengan SOURCES |
| edurv32_decoder | N, enable_i; keluaran 2^N | tidak ada | RTL02-002, LIB02 | 31 menjadi 30 | index = X tersamar menjadi 0 |
| edurv32_priority_encoder8 | request_i 8; index_o 3; valid_o | kosong: valid_o 0 | RTL02-003 | prioritas terbalik | request = X dianggap 0 |
| edurv32_compare_u32 | 32 bit; eq, lt, gt | tidak ada | LIB02 | lihat RTL02-004 | unsigned saja |
| edurv32_compare32 | 32 bit; eq, ltu, lt | tidak ada | RTL02-004 | signed menjadi unsigned | tidak ada |
| edurv32_field_router | rs1_i, rs2_i, rd_i 5; sel_i 2 | field 0, one-hot 0, illegal_o 1 | MP02-ROUTER | field tertukar, alias, ilegal lolos | tidak menilai makna field |

## Bab 3

Semua memakai tepi naik; reset sinkron aktif tinggi, kecuali `edurv32_dff`.

| Blok | Antarmuka dan parameter | Kendali ilegal | Uji dan assertion | Defect wajib | Batasan |
|---|---|---|---|---|---|
| edurv32_dff | d_i, q_o 1 | tidak ada | RTL3-001, NP3-GAMBAR31, SVA | tepi turun, latch | tanpa reset |
| edurv32_reg_en | WIDTH; enable_i | tidak ada | RTL3-002, ch03_sva | enable hilang, reset kalah | tidak ada |
| edurv32_counter | WIDTH >= 2; enable_i | tidak ada | RTL3-003, ch03_sva | wrap terlalu cepat | modulo |
| edurv32_updown | WIDTH; enable_i, up_i | tidak ada | RTL3-004, ch03_sva | saturasi di nol, arah terbalik | modulo |
| edurv32_fsm3 | start, complete, ack; state 2 bit | kode 3 ke IDLE | RTL3-005, ch03_sva | transisi hilang, pemulihan dan reset dihapus | menunggu tanpa batas |
| edurv32_sync2 | async_i, sync_o 1 | tidak ada | RTL3-006, ch03_sva | satu tahap dilewati | level satu bit saja |
| edurv32_ctrl_seq | start, load_complete, execute_complete; state 3 bit | kode 4..7 ke IDLE | MP03-SEQUENCER, ch03_sva | transisi, keluaran, pemulihan, tepi, reset | menunggu tanpa batas |

## Bab 4

| Blok | Antarmuka dan parameter | Kontrak | Kendali ilegal | Uji | Defect wajib |
|---|---|---|---|---|---|
| edurv32_full_adder | a, b, carry 1 bit | {carry_o, sum_o} = a + b + carry_i | tidak ada | RTL4-001, 8 kombinasi | satu suku carry hilang |
| edurv32_ripple_adder | WIDTH; carry_i | {carry_o, sum_o} = a + b + carry_i | tidak ada | RTL4-002, lebar 2, 4, 8 habis | rantai carry putus |
| edurv32_addsub | WIDTH; subtract_i | a + b, atau a + ~b + 1; carry_o 1 saat SUB berarti tanpa borrow | tidak ada | RTL4-003 | +1 hilang, carry dipakai sebagai overflow |
| edurv32_shift_compare | operation_i 4 | kode 5..9 seperti ALU; jarak geser b[4:0] | result 0, valid_o 0 | RTL4-004 | SRA isi nol, SLT unsigned |
| edurv32_alu | lihat HDS-ALU, **beku** | HDS-ALU | result 0, illegal_o 1 | RTL4-005, edurv32_alu_invariants | delapan mutan |

## Bab 5

| Blok | Antarmuka | Kontrak | Uji dan assertion | Defect wajib | Batasan |
|---|---|---|---|---|---|
| edurv32_rf_1w1r | 1 tulis, 1 baca | HDS-RF-001, 002, 007, 008, 009 | RTL5-001 | we_i diabaikan, tepi turun | x0 belum istimewa |
| edurv32_rf_1w2r | 1 tulis, 2 baca | tambah HDS-RF-005, 006 | RTL5-002 | port 2 memakai alamat port 1 | x0 belum istimewa |
| edurv32_rf_x0 | sama dengan regfile | tambah HDS-RF-003, 004 | RTL5-003, sva_regfile | x0 biasa | bank mentah di dalamnya |
| edurv32_regfile | HDS-RF, **beku** | HDS-RF-001 sampai 012 | RTL5-004, sva_regfile, rf_kendali_dikenal | tujuh mutan | isi awal tidak terdefinisi |
| edurv32_rf_alu_slice | alamat sumber, port tulis, operation_i | operand ALU = isi rs1 dan rs2; status ALU diteruskan | RTL5-005 | port 2 salah, operand tertukar, SLT unsigned | tulis dikendalikan testbench |

## Bab 6

| Blok | Antarmuka | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|---|
| edurv32_instruction_fields | instruction_i 32 | HDS-DEC-001 sampai 007 | tidak menilai legalitas | RTL6-001 | irisan rs1, rd, funct3 salah |
| edurv32_imm_gen | instruction_i, imm_kind_i 3 | HDS-DEC-008 sampai 010 | jenis 5..7: imm 0, illegal_kind_o 1 | RTL6-002, decode_invariants | tujuh mutan, semua format |
| edurv32_alu_decode | opcode, funct3, funct7 | HDS-DEC-011 sampai 014 | valid_o 0, illegal_o 1 | RTL6-003, 004 | alias SUB dan SRA, LOAD ilegal, kode dinomori ulang, SLLI cacat |
| edurv32_decode_rf_alu_slice | instruction_i, port tulis testbench | HDS-DEC-015; hasil hanya bermakna saat rtype_valid_o = 1 | decode_illegal_o | RTL6-005 | alias SUB, rs1 dan rs2 tertukar, OP-IMM dianggap tipe R |

## Bab 7

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_pc | HDS-PC-001 sampai 002A | tidak ada | RTL7-001, sva_pc | reset sinkron, tepi turun, alamat reset |
| edurv32_branch_compare | HDS-CF-001 sampai 003, 011 | funct3 010, 011: taken 0, illegal 1 | RTL7-002 | signedness, BNE = BEQ |
| edurv32_control_flow | HDS-PC-003, HDS-CF-004 sampai 012 | tanpa redirect | RTL7-003, control_flow_invariants | delapan mutan |
| edurv32_control_decode | kelas branch, JAL, JALR | kelas lain: semua nol | RTL7-004 | immediate salah |
| edurv32_control_flow_slice | HDS-CF-013 | PC ditahan | RTL7-004, 005 | delapan mutan di jejak |

## Bab 8

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_alu_a_select | HDS-DP-002, 003 | kode 2, 3: nol, illegal | RTL8-001 | sumber tertukar |
| edurv32_alu_b_select | HDS-DP-004 | tidak ada (satu bit) | RTL8-002 | selector diabaikan |
| edurv32_wb_select | HDS-DP-006 sampai 009, 013 | kode 3: nol, illegal | RTL8-003 | link dari ALU |
| edurv32_datapath_select | gabungan tiga selector | illegal digabung | RTL8-004 | kabel silang |
| edurv32_single_cycle_datapath | HDS-DP-010 sampai 012 | tulis ditahan | RTL8-004, 005, sva_datapath | sepuluh mutan |

## Bab 9

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_control_unit | HDS-CTL-001 sampai 020 | illegal 1, semua kendali aman | RTL9-001, 002, kontrol_invariants | sembilan mutan Tabel 9.10 |
| edurv32_control_datapath_slice | kontrol + Bab 8 | tidak menulis | RTL9-003 | tiga mutan rute |
| edurv32_exec_slice | kontrol + Bab 7 dan 8 | PC dan register tetap | RTL9-004, 005, MP09, sva_exec | sembilan mutan |

## Bab 10

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_mem_decode | HDS-MEM-004 sampai 006 | illegal 1 | RTL10-001 | LWU diterima |
| edurv32_load_unit | HDS-MEM-008 sampai 013 | ukuran 3: nol | RTL10-002 | tanda, offset, endian |
| edurv32_store_unit | HDS-MEM-014 sampai 016 | ukuran 3: strobe nol | RTL10-003 | strobe, jalur |
| edurv32_mem_path | HDS-MEM-007, 017 sampai 022 | tanpa permintaan | RTL10-004, mem_path_invariants | permintaan tidak ditahan |
| edurv32_mem_compose | HDS-MEM-023 sampai 027 | tanpa commit | RTL10-005, sva_mem | store menulis register |
| edurv32_mem_slice | HDS-MEM-001, 024 sampai 029 | PC, register, memori tetap | RTL10-005, MP10 | sebelas mutan Tabel 10.12 |

## Bab 11

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_status_compose | HDS-CORE-017 sampai 027 | dua sumber ilegal digabung menjadi illegal | RTL11-001, 112 kombinasi sah | lima |
| edurv32_commit_compose | HDS-CORE-015, 016, 028 sampai 030 | tanpa efek | RTL11-002 | empat |
| edurv32_singlecycle_core | HDS-CORE-001 sampai 040 | berhenti di tempat | RTL11-003, 004, 005, MP11-CORE, sva_core | tiga belas, Tabel 11.14 |

## Bab 13

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_mc_controller | HDS-MC-011 sampai 020, 044, 045 | kode 5 sampai 7: enable mati, commit sebagai illegal | RTL13-001 | empat |
| edurv32_mc_state | HDS-MC-003 sampai 010, 032 | tidak ada | RTL13-002, 003 | enam |
| edurv32_mc_commit_gate | HDS-MC-021 sampai 029 | tanpa efek | RTL13-004 | empat |
| edurv32_multicycle_core | HDS-MC-001 sampai 050 | berhenti di tempat | RTL13-005, RTL13-RILIS, sva_mc | tiga belas, Tabel 13.16 |

## Bab 14

| Blok | Kontrak | Kendali ilegal | Uji dan assertion | Defect wajib |
|---|---|---|---|---|
| edurv32_pipe_reg | HDS-PL-016 sampai 019, 031 | tidak ada | RTL14-001 | tiga |
| edurv32_pl_front | HDS-PL-011, 012, 015, 020 sampai 022 | status diteruskan bersama token | RTL14-002 | empat |
| edurv32_pl_back | HDS-PL-013 sampai 015, 024, 026, 027, 034 | status diteruskan bersama token | RTL14-003 | empat |
| edurv32_pl_commit_gate | HDS-PL-005, 006, 008, 025, 028, 029, 035 | tanpa efek | RTL14-004, 1536 kombinasi habis | empat |
| edurv32_pipeline_core | HDS-PL-001 sampai 050, **hanya untuk program bebas hazard** | berhenti, token muda dibatalkan | RTL14-005, RTL14-RILIS, HDS14-001, sva_pl | dua belas, Tabel 14.23 |
