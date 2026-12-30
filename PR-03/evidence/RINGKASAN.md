# Ringkasan bukti

Dibuat `tools/ringkas.py`, 2026-12-29 18:24 UTC.

**34/34 latihan RTL lulus, 96 mutan diuji.** Kolom SVA: uji temporal atau invariant di simulator kedua (Verilator).

| Latihan | Hasil | Pemeriksaan | Mutan tertangkap | SVA | Bukti |
|---|---|---|---|---|---|
| CH00-AND | LULUS | 4 | 1/1 | - | [log](chapter00/CH00-AND.log) |
| RTL01-001 | LULUS | 28 | 2/2 | - | [log](chapter01/RTL01-001.log) |
| RTL01-002 | LULUS | 1404 | 1/1 | - | [log](chapter01/RTL01-002.log) |
| RTL01-003 | LULUS | 327680 | 5/5 | - | [log](chapter01/RTL01-003.log) |
| MP01-BITFIELD | LULUS | 240 | 2/2 | - | [log](chapter01/MP01-BITFIELD.log) |
| LIB02 | LULUS | 1018 | 4/4 | - | [log](chapter02/LIB02.log) |
| RTL02-001 | LULUS | 1600 | 2/2 | - | [log](chapter02/RTL02-001.log) |
| RTL02-002 | LULUS | 1088 | 2/2 | - | [log](chapter02/RTL02-002.log) |
| RTL02-003 | LULUS | 256 | 1/1 | - | [log](chapter02/RTL02-003.log) |
| RTL02-004 | LULUS | 1025 | 2/2 | - | [log](chapter02/RTL02-004.log) |
| MP02-ROUTER | LULUS | 552 | 3/3 | - | [log](chapter02/MP02-ROUTER.log) |
| NP3-GAMBAR31 | LULUS | 8 | 1/1 | - | [log](chapter03/NP3-GAMBAR31.log) |
| RTL3-001 | LULUS | 1201 | 2/2 | OK | [log](chapter03/RTL3-001.log) |
| RTL3-002 | LULUS | 614 | 4/4 | OK | [log](chapter03/RTL3-002.log) |
| RTL3-003 | LULUS | 6391 | 2/2 | OK | [log](chapter03/RTL3-003.log) |
| RTL3-004 | LULUS | 2045 | 3/3 | OK | [log](chapter03/RTL3-004.log) |
| RTL3-005 | LULUS | 172 | 4/4 | OK | [log](chapter03/RTL3-005.log) |
| RTL3-006 | LULUS | 508 | 3/3 | OK | [log](chapter03/RTL3-006.log) |
| MP03-SEQUENCER | LULUS | 428 | 5/5 | OK | [log](chapter03/MP03-SEQUENCER.log) |
| RTL4-001 | LULUS | 8 | 1/1 | - | [log](chapter04/RTL4-001.log) |
| RTL4-002 | LULUS | 131616 | 1/1 | - | [log](chapter04/RTL4-002.log) |
| RTL4-003 | LULUS | 3210 | 2/2 | - | [log](chapter04/RTL4-003.log) |
| RTL4-004 | LULUS | 9616 | 2/2 | - | [log](chapter04/RTL4-004.log) |
| RTL4-005 | LULUS | 5072 | 8/8 | OK | [log](chapter04/RTL4-005.log) |
| RTL5-001 | LULUS | 4296 | 2/2 | - | [log](chapter05/RTL5-001.log) |
| RTL5-002 | LULUS | 4296 | 1/1 | - | [log](chapter05/RTL5-002.log) |
| RTL5-003 | LULUS | 4296 | 1/1 | OK | [log](chapter05/RTL5-003.log) |
| RTL5-004 | LULUS | 4297 | 7/7 | OK | [log](chapter05/RTL5-004.log) |
| RTL5-005 | LULUS | 1396 | 3/3 | - | [log](chapter05/RTL5-005.log) |
| RTL6-001 | LULUS | 1108 | 3/3 | - | [log](chapter06/RTL6-001.log) |
| RTL6-002 | LULUS | 1166 | 7/7 | OK | [log](chapter06/RTL6-002.log) |
| RTL6-003 | LULUS | 2032 | 4/4 | - | [log](chapter06/RTL6-003.log) |
| RTL6-004 | LULUS | 2032 | 2/2 | - | [log](chapter06/RTL6-004.log) |
| RTL6-005 | LULUS | 1020 | 3/3 | - | [log](chapter06/RTL6-005.log) |

## SHA-256 RTL

| Berkas | Hash |
|---|---|
| `CH00/rtl/and_gate.sv` | `79456fe4532ca86e3341aa64c5c21c52095c184b8f6d4940c16820622cb99239` |
| `CH01/rtl/edurv32_bitmask.sv` | `66fb78d8e49bb0b63c2347d0d946043ce4c560809000c08bffc4c47307ea309b` |
| `CH01/rtl/edurv32_logic_unit.sv` | `e8181459bb5bb9c7c1e293e1b4af883246f22e11533feceaea5b361648e2beb7` |
| `CH01/rtl/edurv32_mask_unit32.sv` | `5d5f7442a96ff9599debaee7c31d93dd66ef31cc10252d8918b67ca24be1a49c` |
| `CH01/rtl/edurv32_width_review.sv` | `c8ab328e600ffcb362e2a164b1ee2abdb3c1a45b5cc9959ec1c08e5c597bb816` |
| `CH02/rtl/edurv32_compare32.sv` | `3ebd77f7f11006acadae900198c9552604ed4bf88263119f593fa26e2266ddb5` |
| `CH02/rtl/edurv32_compare_u32.sv` | `6f0aa138e1887bd0595996977659cc7ab0eec1336386889d0dd35a5b62e58e26` |
| `CH02/rtl/edurv32_decoder.sv` | `ce86096f1351702661aac414b7a15bbd7472163f59f0464c62cb1770b8e3e4b9` |
| `CH02/rtl/edurv32_field_router.sv` | `e313952e0209e407456906921cdc96e4fe913481c8e275b36c4f8738acd4e038` |
| `CH02/rtl/edurv32_lib2_top.sv` | `2922438349d7043c9886190d2c82ec38bc630221a38ed44673a6684cfbcf577d` |
| `CH02/rtl/edurv32_mux2_32.sv` | `28443071b9841f3558ca4e8a6d15b829334dbe00ea982c8fbea594518603c26b` |
| `CH02/rtl/edurv32_mux_n.sv` | `1d3efcd83bc891cb4444b6f49ff6a0370b1a40d65a9426656d6a354bd39bccc3` |
| `CH02/rtl/edurv32_priority_encoder8.sv` | `a396235503a99d60327aa05c56cd0ae16bf0913723d6607ef29d379b1ff74e29` |
| `CH03/rtl/edurv32_counter.sv` | `edef1c6459c912a633851dc1963e29a18e20da48be896c311801875d1ef97eff` |
| `CH03/rtl/edurv32_ctrl_seq.sv` | `ff0a0ca397222ce9ee099d75756de5b18985fbcec413f860debd79e180f0a4b1` |
| `CH03/rtl/edurv32_dff.sv` | `7cfaccb1e86ed861c3592cf8c23c53efb8dff78405a9ee414f4db473cf6dadab` |
| `CH03/rtl/edurv32_fsm3.sv` | `3e553359571f7311422d4d250caefa3216df011975c54c34e24ebd2270f7b48d` |
| `CH03/rtl/edurv32_reg_en.sv` | `3beb56d3a1d16eec612cd94af1184752a3ed57b97ee20468d70c9cd278889c6f` |
| `CH03/rtl/edurv32_sync2.sv` | `e8eec619116a1a74278f60f33804ad81736013b01def6ba0120746c11ba4c039` |
| `CH03/rtl/edurv32_updown.sv` | `e0dcd32764f601ed0caf437f68127434de858eaef33567591219bfaa66b83d6b` |
| `CH04/rtl/edurv32_addsub.sv` | `56c17ee7e8f87e037e94eef3fd3d5fd4c6d1efbc7fa57225cedb1574ddb30e35` |
| `CH04/rtl/edurv32_alu.sv` | `4999884ff5b1c3dba3a64ed5e5bbd392073c90f7e4904fc9a6dd5ae4860cf492` |
| `CH04/rtl/edurv32_full_adder.sv` | `468c3bf52f528809844dc5f7c1bece72a9a9169417791c70e66c3ba3cf334349` |
| `CH04/rtl/edurv32_ripple_adder.sv` | `9a3d342e858704121cf6ac1acfc6b54370bd656360fd28b286e22b59d5d0818c` |
| `CH04/rtl/edurv32_shift_compare.sv` | `73e7b2273573e1d0db14a760cc50877e9937558f352a83a06427f2a22e7cf7ea` |
| `CH05/rtl/edurv32_regfile.sv` | `49d147dfacb32b74381b94cf724cf5985bef178b195867fda625c2e5208ea03c` |
| `CH05/rtl/edurv32_rf_1w1r.sv` | `c2ab9b677be3564a768ee77a0e66b2f7ab718583a06978d37b7ffe89367ceb3b` |
| `CH05/rtl/edurv32_rf_1w2r.sv` | `f9e19bcc5caa2240353cda1a72c56bc9ab58156961a84a5525933142e475664a` |
| `CH05/rtl/edurv32_rf_alu_slice.sv` | `ae4dc3c537a79302d87c57b49c6a3acd3aa29bd7cb0662d0bfcc336bba7f2273` |
| `CH05/rtl/edurv32_rf_x0.sv` | `7eaaf659483446f1cea1a9fe2f72ff8f0eeb8afe04d8c256ec9558ca0562cfc1` |
| `CH06/rtl/edurv32_alu_decode.sv` | `478a85a65906f8c65f042f5f37171f95121296733abec921f8ca5875df478e17` |
| `CH06/rtl/edurv32_decode_rf_alu_slice.sv` | `4a60b30eec7b405045afdb9fbe0f0f3d4f9a971561a8394105e6d16cd1b3f95c` |
| `CH06/rtl/edurv32_imm_gen.sv` | `9a8ba5e81cea6d8039563e2d1354677054d70d9548d7a7a85621895bb7b97add` |
| `CH06/rtl/edurv32_instruction_fields.sv` | `1d7f6b480d407994cefc0f3484efa8bc54dac8b2c969c2e217bc1fa9a216efc6` |
