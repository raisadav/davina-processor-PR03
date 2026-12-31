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
