# Diagram logika dan waveform, Bab 13

## Diagram konsep

### Urutan fase

![Urutan fase](diagram/fsm_fase.svg)

Kode 5 sampai 7 tidak pernah dituju. Bila muncul karena gangguan, kejadiannya dilaporkan dan tidak ada yang berubah.

### Register sementara

![Register sementara](diagram/register_sementara.svg)

Kotak kuning menahan nilai sampai fase yang memakainya. Program tidak bisa membacanya.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_mc_commit_gate](diagram/rtl/edurv32_mc_commit_gate.svg)
- [edurv32_mc_controller](diagram/rtl/edurv32_mc_controller.svg)
- [edurv32_mc_state](diagram/rtl/edurv32_mc_state.svg)
- [edurv32_multicycle_core](diagram/rtl/edurv32_multicycle_core.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 13](../evidence/chapter13/gtkwave/13_fase.png)

ADDI dan ADDI: empat siklus per instruksi. `commit_valid_o` dan PC hanya berubah karena COMMIT.

![GTKWave Bab 13](../evidence/chapter13/gtkwave/13_store.png)

SW di 0xC: alamat sudah ada di MEMORY, tetapi `mem_write_o` baru 1 di COMMIT.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| RTL13-001 | [RTL13-001_benar.vcd](../evidence/chapter13/RTL13-001_benar.vcd) | [M1.vcd](../evidence/chapter13/RTL13-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter13/RTL13-001_M1_gelombang.svg) |
| RTL13-002 | [RTL13-002_benar.vcd.gz](../evidence/chapter13/RTL13-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter13/RTL13-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter13/RTL13-002_M1_gelombang.svg) |
| RTL13-003 | [RTL13-003_benar.vcd.gz](../evidence/chapter13/RTL13-003_benar.vcd.gz) | [M1.vcd](../evidence/chapter13/RTL13-003_M1.vcd), [M1_gelombang.svg](../evidence/chapter13/RTL13-003_M1_gelombang.svg) |
| RTL13-004 | [RTL13-004_benar.vcd](../evidence/chapter13/RTL13-004_benar.vcd) | [M1.vcd](../evidence/chapter13/RTL13-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter13/RTL13-004_M1_gelombang.svg) |
| RTL13-005 | [RTL13-005_benar.vcd.gz](../evidence/chapter13/RTL13-005_benar.vcd.gz) | [M3.vcd](../evidence/chapter13/RTL13-005_M3.vcd), [M3_gelombang.svg](../evidence/chapter13/RTL13-005_M3_gelombang.svg) |
| RTL13-RILIS | [RTL13-RILIS_benar.vcd.gz](../evidence/chapter13/RTL13-RILIS_benar.vcd.gz) | [M1.vcd](../evidence/chapter13/RTL13-RILIS_M1.vcd), [M1_gelombang.svg](../evidence/chapter13/RTL13-RILIS_M1_gelombang.svg) |
