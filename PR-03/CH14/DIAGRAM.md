# Diagram logika dan waveform, Bab 14

## Diagram konsep

### Lima tahap dan empat register pipa

![Lima tahap dan empat register pipa](diagram/pipa.svg)

`rd` ikut berjalan bersama hasilnya sampai WB.

### Tiga organisasi, tiga instruksi yang sama

![Tiga organisasi, tiga instruksi yang sama](diagram/tiga_inti.svg)

Oranye adalah siklus commit. Hasilnya sama, waktunya berbeda. Lebar kotak tidak menggambarkan lama satu siklus.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_pipe_reg](diagram/rtl/edurv32_pipe_reg.svg)
- [edurv32_pipeline_core](diagram/rtl/edurv32_pipeline_core.svg)
- [edurv32_pl_back](diagram/rtl/edurv32_pl_back.svg)
- [edurv32_pl_commit_gate](diagram/rtl/edurv32_pl_commit_gate.svg)
- [edurv32_pl_front](diagram/rtl/edurv32_pl_front.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 14](../evidence/chapter14/gtkwave/14_golden.png)

Golden trace: valid bergerak 10000, 11000, 11100, 01110, 00111, 00011, 00001. Siklus 5 menulis x5 = 11 (heksadesimal, yaitu 17).

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| HDS14-001 | [HDS14-001_benar.vcd](../evidence/chapter14/HDS14-001_benar.vcd) | [M2.vcd](../evidence/chapter14/HDS14-001_M2.vcd), [M2_gelombang.svg](../evidence/chapter14/HDS14-001_M2_gelombang.svg) |
| RTL14-001 | [RTL14-001_benar.vcd.gz](../evidence/chapter14/RTL14-001_benar.vcd.gz) | [M1.vcd](../evidence/chapter14/RTL14-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter14/RTL14-001_M1_gelombang.svg) |
| RTL14-002 | [RTL14-002_benar.vcd.gz](../evidence/chapter14/RTL14-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter14/RTL14-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter14/RTL14-002_M1_gelombang.svg) |
| RTL14-003 | [RTL14-003_benar.vcd.gz](../evidence/chapter14/RTL14-003_benar.vcd.gz) | [M1.vcd](../evidence/chapter14/RTL14-003_M1.vcd), [M1_gelombang.svg](../evidence/chapter14/RTL14-003_M1_gelombang.svg) |
| RTL14-004 | [RTL14-004_benar.vcd](../evidence/chapter14/RTL14-004_benar.vcd) | [M1.vcd](../evidence/chapter14/RTL14-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter14/RTL14-004_M1_gelombang.svg) |
| RTL14-005 | [RTL14-005_benar.vcd.gz](../evidence/chapter14/RTL14-005_benar.vcd.gz) | [M9.vcd](../evidence/chapter14/RTL14-005_M9.vcd), [M9_gelombang.svg](../evidence/chapter14/RTL14-005_M9_gelombang.svg) |
| RTL14-RILIS | [RTL14-RILIS_benar.vcd.gz](../evidence/chapter14/RTL14-RILIS_benar.vcd.gz) | [M1.vcd](../evidence/chapter14/RTL14-RILIS_M1.vcd), [M1_gelombang.svg](../evidence/chapter14/RTL14-RILIS_M1_gelombang.svg) |
