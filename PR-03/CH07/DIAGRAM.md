# Diagram logika dan waveform, Bab 7

## Diagram konsep

### Pilihan next PC

![Pilihan next PC](diagram/next_pc.svg)

Garis putus-putus adalah kendali. Link selalu PC + 4, tidak pernah target.

### Putaran PC

![Putaran PC](diagram/pc_loop.svg)

PC lama dipakai menghitung PC baru; nilai baru masuk di tepi naik.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_branch_compare](diagram/rtl/edurv32_branch_compare.svg)
- [edurv32_control_decode](diagram/rtl/edurv32_control_decode.svg)
- [edurv32_control_flow](diagram/rtl/edurv32_control_flow.svg)
- [edurv32_control_flow_slice](diagram/rtl/edurv32_control_flow_slice.svg)
- [edurv32_pc](diagram/rtl/edurv32_pc.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 7](../evidence/chapter07/gtkwave/07_reset.png)

`rst_ni` turun: PC langsung 0 tanpa menunggu tepi clock. Setelah reset dilepas, PC berubah hanya di tepi naik.

![GTKWave Bab 7](../evidence/chapter07/gtkwave/07_pc.png)

PC maju 4 sampai BEQ di 0x0C diambil dan melompat ke 0x1C; BNE di 0x24 kembali ke 0x20.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| RTL7-001 | [RTL7-001_benar.vcd](../evidence/chapter07/RTL7-001_benar.vcd) | [M1.vcd](../evidence/chapter07/RTL7-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter07/RTL7-001_M1_gelombang.svg) |
| RTL7-002 | [RTL7-002_benar.vcd](../evidence/chapter07/RTL7-002_benar.vcd) | [M1.vcd](../evidence/chapter07/RTL7-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter07/RTL7-002_M1_gelombang.svg) |
| RTL7-003 | [RTL7-003_benar.vcd.gz](../evidence/chapter07/RTL7-003_benar.vcd.gz) | [M2.vcd](../evidence/chapter07/RTL7-003_M2.vcd), [M2_gelombang.svg](../evidence/chapter07/RTL7-003_M2_gelombang.svg) |
| RTL7-004 | [RTL7-004_benar.vcd.gz](../evidence/chapter07/RTL7-004_benar.vcd.gz) | [M2.vcd](../evidence/chapter07/RTL7-004_M2.vcd), [M2_gelombang.svg](../evidence/chapter07/RTL7-004_M2_gelombang.svg) |
| RTL7-005 | [RTL7-005_benar.vcd.gz](../evidence/chapter07/RTL7-005_benar.vcd.gz) | [M2.vcd](../evidence/chapter07/RTL7-005_M2.vcd), [M2_gelombang.svg](../evidence/chapter07/RTL7-005_M2_gelombang.svg) |
