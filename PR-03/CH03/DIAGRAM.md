# Diagram logika dan waveform, Bab 3

## Diagram konsep

### Register dengan enable dan reset sinkron

![Register dengan enable dan reset sinkron](diagram/reg_en.svg)

Reset berada paling dekat dengan flip-flop, jadi prioritasnya di atas enable.

### Sinkronisator dua flip-flop

![Sinkronisator dua flip-flop](diagram/sync2.svg)

Hanya untuk satu bit level. Simulasi menunjukkan latensi, bukan metastabilitas.

### Susunan FSM

![Susunan FSM](diagram/fsm_umum.svg)

Keluaran hanya bergantung pada state (Moore).

### State sequencer (mini-project)

![State sequencer (mini-project)](diagram/fsm_sequencer.svg)

Kode ilegal selalu kembali ke IDLE.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_counter](diagram/rtl/edurv32_counter.svg)
- [edurv32_ctrl_seq](diagram/rtl/edurv32_ctrl_seq.svg)
- [edurv32_dff](diagram/rtl/edurv32_dff.svg)
- [edurv32_fsm3](diagram/rtl/edurv32_fsm3.svg)
- [edurv32_reg_en](diagram/rtl/edurv32_reg_en.svg)
- [edurv32_sync2](diagram/rtl/edurv32_sync2.svg)
- [edurv32_updown](diagram/rtl/edurv32_updown.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: pencacah 4 bit kembali dari 15 ke 0](../evidence/chapter03/gtkwave/03_counter.png)

GTKWave: pencacah 4 bit kembali dari 15 ke 0.

![GTKWave: gelombang clk dan d dari Gambar 3.1 dijalankan pada RTL](../evidence/chapter03/gtkwave/03_gambar31.png)

GTKWave: gelombang clk dan d dari Gambar 3.1 dijalankan pada RTL.

![GTKWave: register 32 bit dengan enable dan reset sinkron](../evidence/chapter03/gtkwave/03_reg.png)

GTKWave: register 32 bit dengan enable dan reset sinkron.

![GTKWave: satu putaran IDLE, LOAD, EXECUTE, DONE, lalu reset di tengah LOAD](../evidence/chapter03/gtkwave/03_seq.png)

GTKWave: satu putaran IDLE, LOAD, EXECUTE, DONE, lalu reset di tengah LOAD.

![GTKWave: sinkronisator dua flip-flop](../evidence/chapter03/gtkwave/03_sync.png)

GTKWave: sinkronisator dua flip-flop.

![GTKWave: pencacah naik-turun, wrap di kedua arah dan saat arah berganti](../evidence/chapter03/gtkwave/03_updown.png)

GTKWave: pencacah naik-turun, wrap di kedua arah dan saat arah berganti.

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| MP03-SEQUENCER | [MP03-SEQUENCER_benar.vcd](../evidence/chapter03/MP03-SEQUENCER_benar.vcd) | [M1.vcd](../evidence/chapter03/MP03-SEQUENCER_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/MP03-SEQUENCER_M1_gelombang.svg) |
| NP3-GAMBAR31 | [NP3-GAMBAR31_benar.vcd](../evidence/chapter03/NP3-GAMBAR31_benar.vcd) | [M1.vcd](../evidence/chapter03/NP3-GAMBAR31_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/NP3-GAMBAR31_M1_gelombang.svg) |
| RTL3-001 | [RTL3-001_benar.vcd](../evidence/chapter03/RTL3-001_benar.vcd) | [M9.vcd](../evidence/chapter03/RTL3-001_M9.vcd), [M9_gelombang.svg](../evidence/chapter03/RTL3-001_M9_gelombang.svg) |
| RTL3-002 | [RTL3-002_benar.vcd](../evidence/chapter03/RTL3-002_benar.vcd) | [M1.vcd](../evidence/chapter03/RTL3-002_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/RTL3-002_M1_gelombang.svg) |
| RTL3-003 | [RTL3-003_benar.vcd](../evidence/chapter03/RTL3-003_benar.vcd) | [M1.vcd](../evidence/chapter03/RTL3-003_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/RTL3-003_M1_gelombang.svg) |
| RTL3-004 | [RTL3-004_benar.vcd](../evidence/chapter03/RTL3-004_benar.vcd) | [M1.vcd](../evidence/chapter03/RTL3-004_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/RTL3-004_M1_gelombang.svg) |
| RTL3-005 | [RTL3-005_benar.vcd](../evidence/chapter03/RTL3-005_benar.vcd) | [M1.vcd](../evidence/chapter03/RTL3-005_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/RTL3-005_M1_gelombang.svg) |
| RTL3-006 | [RTL3-006_benar.vcd](../evidence/chapter03/RTL3-006_benar.vcd) | [M1.vcd](../evidence/chapter03/RTL3-006_M1.vcd), [M1_gelombang.svg](../evidence/chapter03/RTL3-006_M1_gelombang.svg) |
