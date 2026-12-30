# Diagram logika dan waveform, Bab 4

## Diagram konsep

### Full adder satu bit

![Full adder satu bit](diagram/full_adder.svg)

Carry keluar bila paling sedikit dua masukan 1.

### Ripple-carry adder

![Ripple-carry adder](diagram/ripple_adder.svg)

Carry merambat dari bit 0; karena itu jalurnya memanjang mengikuti lebar data.

### ALU 32 bit

![ALU 32 bit](diagram/alu.svg)

SUB memakai penjumlah yang sama: b dibalik lalu ditambah 1.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_addsub](diagram/rtl/edurv32_addsub.svg)
- [edurv32_alu](diagram/rtl/edurv32_alu.svg)
- [edurv32_full_adder](diagram/rtl/edurv32_full_adder.svg)
- [edurv32_ripple_adder](diagram/rtl/edurv32_ripple_adder.svg)
- [edurv32_shift_compare](diagram/rtl/edurv32_shift_compare.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: kode operasi A menghasilkan nol dan illegal_o = 1](../evidence/chapter04/gtkwave/04_ilegal.png)

GTKWave: kode operasi A menghasilkan nol dan illegal_o = 1.

![GTKWave: 7FFFFFFF + 1 memunculkan overflow tanpa carry](../evidence/chapter04/gtkwave/04_status.png)

GTKWave: 7FFFFFFF + 1 memunculkan overflow tanpa carry.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| RTL4-001 | [RTL4-001_benar.vcd](../evidence/chapter04/RTL4-001_benar.vcd) | [M1.vcd](../evidence/chapter04/RTL4-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter04/RTL4-001_M1_gelombang.svg) |
| RTL4-002 | [RTL4-002_benar.vcd.gz](../evidence/chapter04/RTL4-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter04/RTL4-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter04/RTL4-002_M1_gelombang.svg) |
| RTL4-003 | [RTL4-003_benar.vcd.gz](../evidence/chapter04/RTL4-003_benar.vcd.gz) | [M1_gelombang.svg](../evidence/chapter04/RTL4-003_M1_gelombang.svg) |
| RTL4-004 | [RTL4-004_benar.vcd.gz](../evidence/chapter04/RTL4-004_benar.vcd.gz) | [M1.vcd](../evidence/chapter04/RTL4-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter04/RTL4-004_M1_gelombang.svg) |
| RTL4-005 | [RTL4-005_benar.vcd.gz](../evidence/chapter04/RTL4-005_benar.vcd.gz) | [M4_gelombang.svg](../evidence/chapter04/RTL4-005_M4_gelombang.svg) |
