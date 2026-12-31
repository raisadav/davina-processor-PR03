# Diagram logika dan waveform, Bab 8

## Diagram konsep

### Datapath satu siklus

![Datapath satu siklus](diagram/datapath.svg)

Angka pada garis adalah kode selector. Garis putus-putus adalah kendali.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_alu_a_select](diagram/rtl/edurv32_alu_a_select.svg)
- [edurv32_alu_b_select](diagram/rtl/edurv32_alu_b_select.svg)
- [edurv32_datapath_select](diagram/rtl/edurv32_datapath_select.svg)
- [edurv32_single_cycle_datapath](diagram/rtl/edurv32_single_cycle_datapath.svg)
- [edurv32_wb_select](diagram/rtl/edurv32_wb_select.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 8](../evidence/chapter08/gtkwave/08_datapath.png)

Enam rute. Saat `alu_a_sel_i` = 1 operand A adalah PC (0x1000); `wb_sel_i` = 2 menulis immediate, 1 menulis link 0x204.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| RTL8-001 | [RTL8-001_benar.vcd.gz](../evidence/chapter08/RTL8-001_benar.vcd.gz) | [M1.vcd](../evidence/chapter08/RTL8-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter08/RTL8-001_M1_gelombang.svg) |
| RTL8-002 | [RTL8-002_benar.vcd.gz](../evidence/chapter08/RTL8-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter08/RTL8-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter08/RTL8-002_M1_gelombang.svg) |
| RTL8-003 | [RTL8-003_benar.vcd.gz](../evidence/chapter08/RTL8-003_benar.vcd.gz) | [M1.vcd](../evidence/chapter08/RTL8-003_M1.vcd), [M1_gelombang.svg](../evidence/chapter08/RTL8-003_M1_gelombang.svg) |
| RTL8-004 | [RTL8-004_benar.vcd](../evidence/chapter08/RTL8-004_benar.vcd) | [M2.vcd](../evidence/chapter08/RTL8-004_M2.vcd), [M2_gelombang.svg](../evidence/chapter08/RTL8-004_M2_gelombang.svg) |
| RTL8-005 | [RTL8-005_benar.vcd.gz](../evidence/chapter08/RTL8-005_benar.vcd.gz) | [M9.vcd](../evidence/chapter08/RTL8-005_M9.vcd), [M9_gelombang.svg](../evidence/chapter08/RTL8-005_M9_gelombang.svg) |
