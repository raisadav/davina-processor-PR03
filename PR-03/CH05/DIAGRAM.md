# Diagram logika dan waveform, Bab 5

## Diagram konsep

### Register file 2 baca 1 tulis

![Register file 2 baca 1 tulis](diagram/regfile.svg)

Baca kombinasional, tulis di tepi naik, x0 selalu nol.

### Register file ke ALU (mini-project)

![Register file ke ALU (mini-project)](diagram/rf_alu_slice.svg)

Hasil ALU belum ditulis balik; writeback baru di Bab 9.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_regfile](diagram/rtl/edurv32_regfile.svg)
- [edurv32_rf_1w1r](diagram/rtl/edurv32_rf_1w1r.svg)
- [edurv32_rf_1w2r](diagram/rtl/edurv32_rf_1w2r.svg)
- [edurv32_rf_alu_slice](diagram/rtl/edurv32_rf_alu_slice.svg)
- [edurv32_rf_x0](diagram/rtl/edurv32_rf_x0.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: operand dari register file langsung masuk ke ALU (operasi ADD)](../evidence/chapter05/gtkwave/05_slice.png)

GTKWave: operand dari register file langsung masuk ke ALU (operasi ADD).

![GTKWave: x5 dibaca dan ditulis pada siklus yang sama](../evidence/chapter05/gtkwave/05_tabrakan.png)

GTKWave: x5 dibaca dan ditulis pada siklus yang sama.

![GTKWave: DEADBEEF ditulis ke x0, tetapi x0 tetap terbaca nol](../evidence/chapter05/gtkwave/05_x0.png)

GTKWave: DEADBEEF ditulis ke x0, tetapi x0 tetap terbaca nol.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| RTL5-001 | [RTL5-001_benar.vcd.gz](../evidence/chapter05/RTL5-001_benar.vcd.gz) | [M1.vcd](../evidence/chapter05/RTL5-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter05/RTL5-001_M1_gelombang.svg) |
| RTL5-002 | [RTL5-002_benar.vcd.gz](../evidence/chapter05/RTL5-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter05/RTL5-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter05/RTL5-002_M1_gelombang.svg) |
| RTL5-003 | [RTL5-003_benar.vcd.gz](../evidence/chapter05/RTL5-003_benar.vcd.gz) | [M1.vcd](../evidence/chapter05/RTL5-003_M1.vcd), [M1_gelombang.svg](../evidence/chapter05/RTL5-003_M1_gelombang.svg) |
| RTL5-004 | [RTL5-004_benar.vcd.gz](../evidence/chapter05/RTL5-004_benar.vcd.gz) | [M1.vcd](../evidence/chapter05/RTL5-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter05/RTL5-004_M1_gelombang.svg) |
| RTL5-005 | [RTL5-005_benar.vcd.gz](../evidence/chapter05/RTL5-005_benar.vcd.gz) | [M1.vcd](../evidence/chapter05/RTL5-005_M1.vcd), [M1_gelombang.svg](../evidence/chapter05/RTL5-005_M1_gelombang.svg) |
