# Diagram logika dan waveform, Bab 2

## Diagram konsep

### Instruction Field Router (mini-project)

![Instruction Field Router (mini-project)](diagram/field_router.svg)

Saat `sel_i = 3`, decoder dimatikan supaya field 0 tidak terbaca sebagai x0 dipilih.

### Pustaka LIB02

![Pustaka LIB02](diagram/lib2_top.svg)

Mux, decoder, dan comparator berdiri sendiri; tidak ada jalur balik.

## Rangkaian dari RTL

Dibuat Yosys langsung dari kode (`proc; opt`), jadi bentuknya mengikuti RTL, bukan gambar tangan.

- [edurv32_compare32](diagram/rtl/edurv32_compare32.svg)
- [edurv32_compare_u32](diagram/rtl/edurv32_compare_u32.svg)
- [edurv32_decoder](diagram/rtl/edurv32_decoder.svg)
- [edurv32_field_router](diagram/rtl/edurv32_field_router.svg)
- [edurv32_lib2_top](diagram/rtl/edurv32_lib2_top.svg)
- [edurv32_mux2_32](diagram/rtl/edurv32_mux2_32.svg)
- [edurv32_mux_n](diagram/rtl/edurv32_mux_n.svg)
- [edurv32_priority_encoder8](diagram/rtl/edurv32_priority_encoder8.svg)

## Waveform

RTL yang benar, tangkapan GTKWave:

![GTKWave: decoder 5 ke 32 pada index 27 sampai 31](../evidence/chapter02/gtkwave/02_decoder.png)

GTKWave: decoder 5 ke 32 pada index 27 sampai 31.

![GTKWave: pustaka LIB02, decoder 2 ke 4, mux, dan comparator](../evidence/chapter02/gtkwave/02_lib.png)

GTKWave: pustaka LIB02, decoder 2 ke 4, mux, dan comparator.

![GTKWave: priority encoder memilih bit terbesar; valid_o = 0 saat tidak ada permintaan](../evidence/chapter02/gtkwave/02_priority.png)

GTKWave: priority encoder memilih bit terbesar; valid_o = 0 saat tidak ada permintaan.

![GTKWave: router untuk kata 003100B3 (rs1 = 2, rs2 = 3, rd = 1)](../evidence/chapter02/gtkwave/02_router.png)

GTKWave: router untuk kata 003100B3 (rs1 = 2, rs2 = 3, rd = 1).

Data mentah (VCD), dibuka dengan GTKWave. Berkas `.gz` diekstrak dulu.

| Latihan | RTL benar | RTL yang dirusak |
|---|---|---|
| LIB02 | [LIB02_benar.vcd.gz](../evidence/chapter02/LIB02_benar.vcd.gz) | [log](../evidence/chapter02/LIB02.log) |
| MP02-ROUTER | [MP02-ROUTER_benar.vcd](../evidence/chapter02/MP02-ROUTER_benar.vcd) | [M1.vcd](../evidence/chapter02/MP02-ROUTER_M1.vcd), [M1_gelombang.svg](../evidence/chapter02/MP02-ROUTER_M1_gelombang.svg) |
| RTL02-001 | [RTL02-001_benar.vcd](../evidence/chapter02/RTL02-001_benar.vcd) | [log](../evidence/chapter02/RTL02-001.log) |
| RTL02-002 | [RTL02-002_benar.vcd](../evidence/chapter02/RTL02-002_benar.vcd) | [log](../evidence/chapter02/RTL02-002.log) |
| RTL02-003 | [RTL02-003_benar.vcd](../evidence/chapter02/RTL02-003_benar.vcd) | [log](../evidence/chapter02/RTL02-003.log) |
| RTL02-004 | [RTL02-004_benar.vcd.gz](../evidence/chapter02/RTL02-004_benar.vcd.gz) | [log](../evidence/chapter02/RTL02-004.log) |
