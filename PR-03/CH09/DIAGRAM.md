# Diagram logika dan waveform, Bab 9

## Diagram konsep

### Kontrol menggerakkan blok lama

![Kontrol menggerakkan blok lama](diagram/kontrol.svg)

Tidak ada blok Bab 4 sampai 8 yang disalin atau diubah.

### Supported, deferred, atau illegal

![Supported, deferred, atau illegal](diagram/status.svg)

Tepat satu status untuk setiap kata mesin.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_control_datapath_slice](diagram/rtl/edurv32_control_datapath_slice.svg)
- [edurv32_control_unit](diagram/rtl/edurv32_control_unit.svg)
- [edurv32_exec_slice](diagram/rtl/edurv32_exec_slice.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 9](../evidence/chapter09/gtkwave/09_program.png)

`rf_we_o` turun hanya pada branch; JAL di 0x20 menulis link 0x24.

![GTKWave Bab 9](../evidence/chapter09/gtkwave/09_deferred.png)

LOAD di 0x64: `supported_o` turun, `deferred_o` naik, `commit_o` turun.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| MP09-PROGRAM | [MP09-PROGRAM_benar.vcd](../evidence/chapter09/MP09-PROGRAM_benar.vcd) | [M2.vcd](../evidence/chapter09/MP09-PROGRAM_M2.vcd), [M2_gelombang.svg](../evidence/chapter09/MP09-PROGRAM_M2_gelombang.svg) |
| RTL9-001 | [RTL9-001_benar.vcd.gz](../evidence/chapter09/RTL9-001_benar.vcd.gz) | [M5_gelombang.svg](../evidence/chapter09/RTL9-001_M5_gelombang.svg) |
| RTL9-002 | [RTL9-002_benar.vcd.gz](../evidence/chapter09/RTL9-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter09/RTL9-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter09/RTL9-002_M1_gelombang.svg) |
| RTL9-003 | [RTL9-003_benar.vcd.gz](../evidence/chapter09/RTL9-003_benar.vcd.gz) | [M3.vcd](../evidence/chapter09/RTL9-003_M3.vcd), [M3_gelombang.svg](../evidence/chapter09/RTL9-003_M3_gelombang.svg) |
| RTL9-004 | [RTL9-004_benar.vcd.gz](../evidence/chapter09/RTL9-004_benar.vcd.gz) | [M1_gelombang.svg](../evidence/chapter09/RTL9-004_M1_gelombang.svg) |
| RTL9-005 | [RTL9-005_benar.vcd.gz](../evidence/chapter09/RTL9-005_benar.vcd.gz) | [M5.vcd](../evidence/chapter09/RTL9-005_M5.vcd), [M5_gelombang.svg](../evidence/chapter09/RTL9-005_M5_gelombang.svg) |
