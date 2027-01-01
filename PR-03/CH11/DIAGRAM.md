# Diagram logika dan waveform, Bab 11

## Diagram konsep

### Inti single-cycle

![Inti single-cycle](diagram/inti.svg)

Kotak oranye adalah bagian baru Bab 11. Semua kotak biru dan kuning berasal dari Bab 4 sampai 10 tanpa perubahan.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_commit_compose](diagram/rtl/edurv32_commit_compose.svg)
- [edurv32_singlecycle_core](diagram/rtl/edurv32_singlecycle_core.svg)
- [edurv32_status_compose](diagram/rtl/edurv32_status_compose.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave Bab 11](../evidence/chapter11/gtkwave/11_program.png)

Program A: satu instruksi selesai di setiap siklus. x1 sampai x5 menerima 5, 7, C, 7, 0.

![GTKWave Bab 11](../evidence/chapter11/gtkwave/11_berhenti.png)

EBREAK di 0x14: `deferred_o` = 1, PC tetap di 0x14 selama tiga siklus, tidak ada commit. Sesudah itu reset untuk program berikutnya.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| MP11-CORE | [MP11-CORE_benar.vcd.gz](../evidence/chapter11/MP11-CORE_benar.vcd.gz) | [M2_gelombang.svg](../evidence/chapter11/MP11-CORE_M2_gelombang.svg) |
| RTL11-001 | [RTL11-001_benar.vcd](../evidence/chapter11/RTL11-001_benar.vcd) | [M1.vcd](../evidence/chapter11/RTL11-001_M1.vcd), [M1_gelombang.svg](../evidence/chapter11/RTL11-001_M1_gelombang.svg) |
| RTL11-002 | [RTL11-002_benar.vcd.gz](../evidence/chapter11/RTL11-002_benar.vcd.gz) | [M1.vcd](../evidence/chapter11/RTL11-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter11/RTL11-002_M1_gelombang.svg) |
| RTL11-003 | [RTL11-003_benar.vcd](../evidence/chapter11/RTL11-003_benar.vcd) | [M12.vcd](../evidence/chapter11/RTL11-003_M12.vcd), [M12_gelombang.svg](../evidence/chapter11/RTL11-003_M12_gelombang.svg) |
| RTL11-004 | [RTL11-004_benar.vcd](../evidence/chapter11/RTL11-004_benar.vcd) | [M1.vcd](../evidence/chapter11/RTL11-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter11/RTL11-004_M1_gelombang.svg) |
| RTL11-005 | [RTL11-005_benar.vcd.gz](../evidence/chapter11/RTL11-005_benar.vcd.gz) | [M7.vcd](../evidence/chapter11/RTL11-005_M7.vcd), [M7_gelombang.svg](../evidence/chapter11/RTL11-005_M7_gelombang.svg) |
