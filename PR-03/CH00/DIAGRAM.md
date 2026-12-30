# Diagram logika dan waveform, Bab 0

## Diagram konsep

### Gerbang AND

![Gerbang AND](diagram/and_gate.svg)

`y_o = a_i AND b_i`. Keluaran 1 hanya ketika kedua masukan 1.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [and_gate](diagram/rtl/and_gate.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: y bernilai 1 hanya ketika a dan b keduanya 1](../evidence/chapter00/gtkwave/00_and.png)

GTKWave: y bernilai 1 hanya ketika a dan b keduanya 1.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| CH00-AND | [CH00-AND_benar.vcd](../evidence/chapter00/CH00-AND_benar.vcd) | [M1.vcd](../evidence/chapter00/CH00-AND_M1.vcd), [M1_gelombang.svg](../evidence/chapter00/CH00-AND_M1_gelombang.svg) |
