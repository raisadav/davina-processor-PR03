# Diagram logika dan waveform, Bab 1

## Diagram konsep

### Tujuh fungsi logika

![Tujuh fungsi logika](diagram/logic_unit.svg)

Semua gerbang bekerja paralel dari masukan yang sama.

### Unit mask 32 bit

![Unit mask 32 bit](diagram/mask_unit32.svg)

Empat operasi dihitung bersamaan, lalu `op_i` memilih satu.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_bitmask](diagram/rtl/edurv32_bitmask.svg)
- [edurv32_logic_unit](diagram/rtl/edurv32_logic_unit.svg)
- [edurv32_mask_unit32](diagram/rtl/edurv32_mask_unit32.svg)
- [edurv32_width_review](diagram/rtl/edurv32_width_review.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: tujuh fungsi logika untuk keempat kombinasi masukan](../evidence/chapter01/gtkwave/01_logic.png)

GTKWave: tujuh fungsi logika untuk keempat kombinasi masukan.

![GTKWave: unit mask 32 bit untuk a = AAAAAAAA dan b = 55555555](../evidence/chapter01/gtkwave/01_mask.png)

GTKWave: unit mask 32 bit untuk a = AAAAAAAA dan b = 55555555.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| MP01-BITFIELD | [MP01-BITFIELD_benar.vcd](../evidence/chapter01/MP01-BITFIELD_benar.vcd) | [log](../evidence/chapter01/MP01-BITFIELD.log) |
| RTL01-001 | [RTL01-001_benar.vcd](../evidence/chapter01/RTL01-001_benar.vcd) | [M1.vcd](../evidence/chapter01/RTL01-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter01/RTL01-001_M1_gelombang.svg) |
| RTL01-002 | [RTL01-002_benar.vcd.gz](../evidence/chapter01/RTL01-002_benar.vcd.gz) | [log](../evidence/chapter01/RTL01-002.log) |
| RTL01-003 | [RTL01-003_benar.vcd.gz](../evidence/chapter01/RTL01-003_benar.vcd.gz) | [log](../evidence/chapter01/RTL01-003.log) |
