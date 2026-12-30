# Gate Hari 1

Gate per bab dari buku dinilai terpisah di [READINESS_GATES](READINESS_GATES.md). Gate WBS: komponen diturunkan dari spesifikasi, kata mesin mengaktifkan operasi ALU yang benar, dan setiap blok punya oracle serta uji yang mendeteksi defect.

**Penilaian teknis: terpenuhi pada simulasi.** Penilaian akhir tetap milik pembimbing, dan bagian Davina masih OPEN.

| Syarat | Hasil | Bukti |
|---|---|---|
| Komponen dari spesifikasi | ya | [HDS](../requirements/HDS.md), [keterlacakan](../requirements/KETERLACAKAN.md) |
| Kata mesin mengaktifkan ALU yang benar | ya, sepuluh operasi tipe R | [RTL6-005.log](../evidence/chapter06/RTL6-005.log) |
| Setiap blok punya oracle | ya, tabel, integer, atau model Python | [RINGKASAN](../evidence/RINGKASAN.md) |
| Uji mendeteksi defect | ya, semua mutan tertangkap | [RINGKASAN](../evidence/RINGKASAN.md) |

## Jejak satu kata mesin

Register diisi testbench: x5 = 7, x12 = 11.

| Tahap | Blok | `0x00C283B3` | `0x40C283B3` |
|---|---|---|---|
| Field | edurv32_instruction_fields | rd 7, rs1 5, rs2 12, funct3 0, funct7 00 | sama, funct7 20 |
| Niat | edurv32_alu_decode | ADD (0), valid | SUB (1), valid |
| Operand | edurv32_regfile | a = 7, b = 11 | a = 7, b = 11 |
| Hasil | edurv32_alu | 00000012 | FFFFFFFC |
| rd | hanya metadata | x7 tidak ditulis | x7 tidak ditulis |

## Batas klaim

Yang terbukti: perilaku fungsional blok pada vektor yang tercatat, di dua simulator untuk blok ber-SVA, dan sintesis generik tanpa latch atau loop.

Yang **tidak** diklaim: prosesor lengkap, writeback, PC, memori, RV32IMAC, privileged, FPGA, timing, ASIC, GDSII.
