# Keterlacakan requirement ke bukti

| Requirement | RTL | Model independen | Uji utama | Defect yang membuktikan uji peka |
|---|---|---|---|---|
| Fungsi gerbang | edurv32_logic_unit | tabel literal | RTL01-001 | XOR menjadi OR |
| Lebar dan signedness | edurv32_width_review | integer | RTL01-003 | F1..F5 |
| HDS-MUX kode tak terpakai | edurv32_mux_n | combinational.py | RTL02-001 | M1 |
| HDS-DECODER one-hot | edurv32_decoder | 2^index | RTL02-002 | alias 31 ke 30 |
| HDS-PRIO | edurv32_priority_encoder8 | definisi maksimum | RTL02-003 | prioritas terbalik |
| HDS-ROUTER ilegal | edurv32_field_router | combinational.py | MP02-ROUTER | M3 |
| HDS-SEQ reset, tahan, tangkap | reg_en, counter, updown | sequential.py, integer | RTL3-002..004 dan SVA | enable hilang, reset kalah |
| HDS-SEQ pemulihan | fsm3, ctrl_seq | Enum State | RTL3-005, MP03 dan SVA | pemulihan dihapus |
| HDS-ALU operasi dan status | edurv32_alu | alu_model.py | RTL4-005 | M1..M7 |
| HDS-ALU kode ilegal | edurv32_alu | alu_model.py | RTL4-005, invariant | M8 |
| HDS-RF-001, 002 | edurv32_regfile | regfile_model.py | RTL5-004, 32 index ditulis dan dibaca | indeks bergeser |
| HDS-RF-003, 004 | edurv32_regfile | regfile_model.py | RTL5-003, 004 dan SVA | x0 biasa |
| HDS-RF-005, 006 | edurv32_regfile | regfile_model.py | RTL5-002, 004 dan SVA | port 2 = port 1 |
| HDS-RF-007, 008 | edurv32_regfile | regfile_model.py | RTL5-001, 004 dan SVA | we diabaikan, tepi turun |
| HDS-RF-009 | edurv32_regfile | regfile_model.py | RTL5-004 sebelum dan sesudah tepi | write-through |
| HDS-RF-010, 011 | edurv32_regfile | tidak berlaku | inspeksi: tidak ada port reset atau primitif | tidak ada |
| HDS-RF-012 | edurv32_regfile | tidak berlaku | injeksi we = x, alamat x | X disamarkan |
| HDS-DEC-002..007 | edurv32_instruction_fields | irisan teks | RTL6-001 | slice rs1, rd, funct3 |
| HDS-DEC-008..010 | edurv32_imm_gen | integer asal, silang GNU | RTL6-002 dan invariant | M1..M7 |
| HDS-DEC-011 | edurv32_alu_decode | tabel | RTL6-003, matriks habis | SUB ke ADD, SRA ke SRL, kode dinomori ulang |
| HDS-DEC-012 | edurv32_alu_decode | tabel | RTL6-004, matriks habis | SRAI ke SRLI |
| HDS-DEC-013 | edurv32_alu_decode | tabel | RTL6-003 | LOAD ditandai ilegal |
| HDS-DEC-014 | edurv32_alu_decode | tabel | RTL6-004 | SLLI cacat diterima |
| HDS-DEC-015 | alu, regfile | tidak berlaku | hash berkas di log RTL6-005 | tidak ada |

## Hari 2

| Requirement | RTL | Oracle | Bukti | Defect |
|---|---|---|---|---|
| HDS-PC-001, 002, 002A | edurv32_pc | nilai literal | RTL7-001 dan SVA | reset sinkron, alamat reset 4 |
| HDS-PC-003 | edurv32_control_flow | control_flow_model.py | RTL7-003 | PC+8 |
| HDS-CF-001 sampai 003 | edurv32_branch_compare | control_flow_model.py | RTL7-002 | BLT unsigned, BNE = BEQ |
| HDS-CF-004 sampai 008 | edurv32_control_flow | control_flow_model.py, Spike | RTL7-003, 005 | dasar PC+4, bit 0, link, keputusan terbalik |
| HDS-CF-009, 010 | edurv32_control_flow, slice | control_flow_model.py | RTL7-003 M8, RTL7-004 M3 | misaligned disembunyikan atau di-commit |
| HDS-CF-011, 012 | edurv32_control_flow | control_flow_model.py | RTL7-002 M2, RTL7-003 M7 | diterima diam-diam |
| HDS-CF-013, HDS-DP-017 | Bab 4 sampai 7 | tidak berlaku | hash RTL di [RINGKASAN](../evidence/RINGKASAN.md) | tidak ada |
| HDS-DP-001 sampai 003 | edurv32_alu_a_select | datapath_model.py | RTL8-001 | sumber tertukar, kode ilegal diteruskan |
| HDS-DP-004, 005 | edurv32_alu_b_select | datapath_model.py | RTL8-002, 004 | selector diabaikan |
| HDS-DP-006 sampai 009, 013 | edurv32_wb_select | datapath_model.py | RTL8-003 | link dari ALU, link = PC |
| HDS-DP-010 sampai 012 | single_cycle_datapath | datapath_model.py | RTL8-005 dan SVA | M8, M9, M10 |
| HDS-DP-014 | semua selector | tidak berlaku | Yosys tanpa latch | tidak ada |
| HDS-DP-015, 016 | tidak ada port memori | tidak berlaku | inspeksi | tidak ada |
| HDS-CTL-001 sampai 010 | edurv32_control_unit | kontrol_model.py | RTL9-001 habis, RTL9-005 | M1 sampai M5, M9 |
| HDS-CTL-011 sampai 013 | edurv32_control_unit | kontrol_model.py | RTL9-001, 004, 005 | M7 |
| HDS-CTL-014 sampai 016 | edurv32_control_unit | kontrol_model.py | RTL9-001, 004 | M6, M8 |
| HDS-CTL-017, 018 | control_unit, exec_slice | kontrol_model.py | RTL9-002, sva_exec | tulis saat deferred, status ganda |
| HDS-CTL-019, 020 | edurv32_control_unit | tidak berlaku | Yosys, inspeksi | tidak ada |
| HDS-MEM-001 sampai 030 | Bab 10 | memori_model.py | [NB10-001_matriks.csv](../evidence/chapter10/NB10-001_matriks.csv) per requirement | sebelas mutan Tabel 10.12 |

## Hari 3

| Requirement | RTL | Oracle | Bukti | Defect |
|---|---|---|---|---|
| HDS-CORE-001 sampai 004 | edurv32_singlecycle_core | arsitektur.py | RTL11-003, 004 | PC selalu + 4, jejak melaporkan PC sesudah pembaruan |
| HDS-CORE-005 sampai 013 | blok beku + core | arsitektur.py, GNU, Spike | RTL11-004, MP11-CORE, ISA11_GNU_SPIKE | M4, M5, M11 |
| HDS-CORE-014 sampai 016 | commit_compose, core | arsitektur.py | RTL11-002, 005 | M4, M6, M7 |
| HDS-CORE-017 sampai 027 | status_compose | penyusun_model.py (habis) | RTL11-001, 005, sva_core | M8, M9, M10 |
| HDS-CORE-028 sampai 030 | commit_compose | penyusun_model.py (habis) | RTL11-002 | tiga sumber efek tertukar |
| HDS-CORE-031 sampai 037 | port jejak | arsitektur.py | NB11-002, RTL11-005 | M12 |
| HDS-CORE-038 sampai 040 | model memori testbench | tidak berlaku | inspeksi, hash di [RINGKASAN](../evidence/RINGKASAN.md) | tidak ada |
| HDS-MC-001, 002 | edurv32_multicycle_core | arsitektur.py | RTL13-005, RTL13-RILIS | semua mutan |
| HDS-MC-003 sampai 010 | edurv32_mc_state | jadwal_mc.py | RTL13-002, 005 | M4, M5, M8 |
| HDS-MC-011 sampai 020 | edurv32_mc_controller | jadwal_mc.py | RTL13-001, 005 | M7, M11 |
| HDS-MC-021 sampai 030 | edurv32_mc_commit_gate | jadwal_mc.py, arsitektur.py | RTL13-004, 005, sva_mc | M1, M2, M3, M9, M10 |
| HDS-MC-031 sampai 040 | blok beku + state | arsitektur.py | RTL13-003, 005 | M6, M8 |
| HDS-MC-041 sampai 045 | testbench, controller | jadwal_mc.py | RTL13-001, 005 | M7, M12, M13 |
| HDS-MC-046 sampai 050 | tidak berlaku | dua model | NB13, [CHANGE_CONTROL](CHANGE_CONTROL.md) | tidak ada |
| HDS-PL-001 sampai 010 | edurv32_pipeline_core | arsitektur.py, jadwal_pl.py | RTL14-005, RTL14-RILIS, GATE3 | M5, M7, M11 |
| HDS-PL-011 sampai 020 | pipe_reg, pl_front, pl_back | jadwal_pl.py | RTL14-001, 002, 003 | M1, M2, M3, M9 |
| HDS-PL-021 sampai 024 | pl_front, core, pl_back | jadwal_pl.py | RTL14-002, 003 | M2, M6 |
| HDS-PL-025 sampai 030 | pl_commit_gate | jadwal_pl.py (habis) | RTL14-004, 005, HDS14-001 | M5, M9, M10, M12 |
| HDS-PL-031 sampai 035 | pipe_reg, pl_commit_gate | jadwal_pl.py | RTL14-005 reset di lima kedalaman, sva_pl | M1, M8 |
| HDS-PL-036 sampai 040 | tidak berlaku | periksa_profil() | NB14-003, [GATE3.log](../evidence/hari3/GATE3.log) | tujuh program di luar profil |
| HDS-PL-041 sampai 050 | tidak berlaku | dua model | RTL14-005, RTL14-RILIS_coverage.csv | dua belas mutan |

HDS-PL adalah satu keluarga dari seluruh HDS proyek. Asalnya tetap: kebutuhan, arsitektur, lalu HDS. Rincian HDS-PL-026 dari kebutuhan sampai bukti ada di [CH14/JAWABAN](../CH14/JAWABAN.md).
