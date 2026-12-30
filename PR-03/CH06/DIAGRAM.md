# Diagram logika dan waveform, Bab 6

## Diagram konsep

### Pembangkit immediate

![Pembangkit immediate](diagram/imm_gen.svg)

Bit 31 selalu menjadi bit tanda untuk I, S, B, dan J.

### Kata mesin sampai hasil ALU (mini-project)

![Kata mesin sampai hasil ALU (mini-project)](diagram/decode_rf_alu.svg)

`rd` hanya diteruskan sebagai metadata.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_alu_decode](diagram/rtl/edurv32_alu_decode.svg)
- [edurv32_decode_rf_alu_slice](diagram/rtl/edurv32_decode_rf_alu_slice.svg)
- [edurv32_imm_gen](diagram/rtl/edurv32_imm_gen.svg)
- [edurv32_instruction_fields](diagram/rtl/edurv32_instruction_fields.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: field dari sembilan kata mesin; kata 1 dan 2 hanya berbeda pada funct7](../evidence/chapter06/gtkwave/06_field.png)

GTKWave: field dari sembilan kata mesin; kata 1 dan 2 hanya berbeda pada funct7.

![GTKWave: immediate format B dari -4096 sampai 4092; imm_o sama dengan harapan h](../evidence/chapter06/gtkwave/06_imm.png)

GTKWave: immediate format B dari -4096 sampai 4092; imm_o sama dengan harapan h.

![GTKWave: kata mesin memilih operasi ALU](../evidence/chapter06/gtkwave/06_slice.png)

GTKWave: kata mesin memilih operasi ALU.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| RTL6-001 | [RTL6-001_benar.vcd.gz](../evidence/chapter06/RTL6-001_benar.vcd.gz) | [M1.vcd](../evidence/chapter06/RTL6-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter06/RTL6-001_M1_gelombang.svg) |
| RTL6-002 | [RTL6-002_benar.vcd.gz](../evidence/chapter06/RTL6-002_benar.vcd.gz) | [M2.vcd](../evidence/chapter06/RTL6-002_M2.vcd), [M2_gelombang.svg](../evidence/chapter06/RTL6-002_M2_gelombang.svg) |
| RTL6-003 | [RTL6-003_benar.vcd](../evidence/chapter06/RTL6-003_benar.vcd) | [M3.vcd](../evidence/chapter06/RTL6-003_M3.vcd), [M4.vcd](../evidence/chapter06/RTL6-003_M4.vcd), [M3_gelombang.svg](../evidence/chapter06/RTL6-003_M3_gelombang.svg), [M4_gelombang.svg](../evidence/chapter06/RTL6-003_M4_gelombang.svg) |
| RTL6-004 | [RTL6-004_benar.vcd](../evidence/chapter06/RTL6-004_benar.vcd) | [M2.vcd](../evidence/chapter06/RTL6-004_M2.vcd), [M2_gelombang.svg](../evidence/chapter06/RTL6-004_M2_gelombang.svg) |
| RTL6-005 | [RTL6-005_benar.vcd.gz](../evidence/chapter06/RTL6-005_benar.vcd.gz) | [M1.vcd](../evidence/chapter06/RTL6-005_M1.vcd), [M1_gelombang.svg](../evidence/chapter06/RTL6-005_M1_gelombang.svg) |
