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
