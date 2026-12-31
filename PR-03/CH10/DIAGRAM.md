# Diagram logika dan waveform, Bab 10

## Diagram konsep

### Jalur load dan store

![Jalur load dan store](diagram/jalur_memori.svg)

Alamat efektif memakai ALU Bab 4. Data load masuk lewat mux kedua, jadi selector Bab 8 tidak berubah.

### Peta byte little-endian

![Peta byte little-endian](diagram/jalur_byte.svg)

Alamat terkecil memegang byte paling rendah.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_load_unit](diagram/rtl/edurv32_load_unit.svg)
- [edurv32_mem_compose](diagram/rtl/edurv32_mem_compose.svg)
- [edurv32_mem_decode](diagram/rtl/edurv32_mem_decode.svg)
- [edurv32_mem_path](diagram/rtl/edurv32_mem_path.svg)
- [edurv32_mem_slice](diagram/rtl/edurv32_mem_slice.svg)
- [edurv32_store_unit](diagram/rtl/edurv32_store_unit.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 10](../evidence/chapter10/gtkwave/10_program.png)

SB lalu LBU dan LB dari byte yang sama: 00000080 dan FFFFFF80. SH di offset 2 memakai strobe C.

![GTKWave Bab 10](../evidence/chapter10/gtkwave/10_misaligned.png)

`lw` dengan alamat 0x2002: tidak ada permintaan baca, tidak ada tulis register, tidak commit.

Garis merah `xxxxxxxx` pada instruksi LUI adalah isi register yang belum pernah ditulis. Nilainya tidak dipakai: LUI menulis immediate dan `mem_read_o` = 0.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| MP10-PROGRAM | [MP10-PROGRAM_benar.vcd](../evidence/chapter10/MP10-PROGRAM_benar.vcd) | [M2.vcd](../evidence/chapter10/MP10-PROGRAM_M2.vcd), [M2_gelombang.svg](../evidence/chapter10/MP10-PROGRAM_M2_gelombang.svg) |
| RTL10-001 | [RTL10-001_benar.vcd](../evidence/chapter10/RTL10-001_benar.vcd) | [M1.vcd](../evidence/chapter10/RTL10-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter10/RTL10-001_M1_gelombang.svg) |
| RTL10-002 | [RTL10-002_benar.vcd.gz](../evidence/chapter10/RTL10-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter10/RTL10-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter10/RTL10-002_M1_gelombang.svg) |
| RTL10-003 | [RTL10-003_benar.vcd.gz](../evidence/chapter10/RTL10-003_benar.vcd.gz) | [M1.vcd](../evidence/chapter10/RTL10-003_M1.vcd), [M1_gelombang.svg](../evidence/chapter10/RTL10-003_M1_gelombang.svg) |
| RTL10-004 | [RTL10-004_benar.vcd.gz](../evidence/chapter10/RTL10-004_benar.vcd.gz) | [M1.vcd](../evidence/chapter10/RTL10-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter10/RTL10-004_M1_gelombang.svg) |
| RTL10-005 | [RTL10-005_benar.vcd.gz](../evidence/chapter10/RTL10-005_benar.vcd.gz) | [M9.vcd](../evidence/chapter10/RTL10-005_M9.vcd), [M9_gelombang.svg](../evidence/chapter10/RTL10-005_M9_gelombang.svg) |
