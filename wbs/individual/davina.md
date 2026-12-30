# Davina | Processor | SoC integration / FPGA / CI

R4 - 30 hari; individual, 8 jam efektif/hari. R4 AI contract: ../../ai/README.md. Gate HW dan AI terpisah. Semua bukti harus dimiliki dan dijelaskan oleh peserta.

## DAVINA-D01 - Hari 01 
- Tugas: Bab 0-6: logic, ALU, register, decoder; seluruh latihan asli
- Acceptance: Diagram logic, RTL testbench, model independen dan waveform CH00-06
- Manifest: `evidence/davina/day-01/manifest.json`

## DAVINA-D02 - Hari 02 
- Tugas: Bab 7-10: PC, datapath, control, memory; semua latihan
- Acceptance: Trace instruksi/memory, fault dan repair CH07-10
- Manifest: `evidence/davina/day-02/manifest.json`

## DAVINA-D03 - Hari 03 
- Tugas: Bab 11-14: single/multi-cycle, pipeline; semua latihan
- Acceptance: Core model, trace commit dan test CH11-14
- Manifest: `evidence/davina/day-03/manifest.json`

## DAVINA-D04 - Hari 04 (UJIAN)
- Tugas: Bab 15-18: hazard, precise commit, P0/P1; semua latihan + ujian. G1: ujian knowledge, skill dan defense. Bekukan board, part/revisi, toolchain dan slot bench bersama mentor.
- Acceptance: Bukti core dan FPGA terpisah; test kasus baru, CH15-18; bukti pengadaan/akses board (jika belum: BLOCKED, bukan PASS FPGA).
- Manifest: `evidence/davina/day-04/manifest.json`

## DAVINA-D05 - Hari 05 
- Tugas: Bekukan board target, pin/clock constraints dan toolchain; buat project Tcl
- Acceptance: Board inventory, vendor part/revision, build script dan pin map
- Manifest: `evidence/davina/day-05/manifest.json`

## DAVINA-D06 - Hari 06 
- Tugas: Buat RTL LED counter/reset, synth/place-route, program board
- Acceptance: JTAG program log, physical LED/timing, SHA
- Manifest: `evidence/davina/day-06/manifest.json`

## DAVINA-D07 - Hari 07 
- Tugas: Implementasikan UART echo/smoke dan BRAM signature pada board
- Acceptance: Physical UART bytes, bitstream SHA dan cold reboot
- Manifest: `evidence/davina/day-07/manifest.json`

## DAVINA-D08 - Hari 08 (UJIAN)
- Tugas: G2 - Spesifikasi dan model: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Implementasikan UART echo/smoke dan BRAM signature pada board. Knowledge: turunkan persamaan/kontrak dari kebutuhan; sebut asumsi dan batas model. Skill: bangun ulang satu model dari spesifikasi, uji input normal dan boundary. HW: LED/UART board smoke. AI: kontrak state/action, sumber data dan batas hardware sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-08/manifest.json`

## DAVINA-D09 - Hari 09 
- Tugas: Bangun ROM/RAM, simple interconnect dan register bank
- Acceptance: Directed access, out-of-range, synthesis
- Manifest: `evidence/davina/day-09/manifest.json`

## DAVINA-D10 - Hari 10 
- Tugas: Integrasi CPU skeleton, UART dan timer; simulation harness
- Acceptance: Boot signature and reset cycle; no mock claims
- Manifest: `evidence/davina/day-10/manifest.json`

## DAVINA-D11 - Hari 11 
- Tugas: Synthesis/place-route SoC awal; check constraints dan resource headroom
- Acceptance: WNS/TNS, LUT/FF/BRAM/DSP and unconstrained paths
- Manifest: `evidence/davina/day-11/manifest.json`

## DAVINA-D12 - Hari 12 (UJIAN)
- Tugas: G3 - Implementasi komponen: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Synthesis/place-route SoC awal; check constraints dan resource headroom. Knowledge: telusuri input ke output, keadaan internal, timing dan error budget. Skill: ubah satu parameter atau interface; jalankan golden check dan fault test. HW: CPU/DSP unit tests + synth. AI: golden telemetry, baseline rule dan validasi environment sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-12/manifest.json`

## DAVINA-D13 - Hari 13 
- Tugas: Integrasi boot ROM/ELF dan clock/reset dengan Chessy
- Acceptance: Clean build bitstream and program log
- Manifest: `evidence/davina/day-13/manifest.json`

## DAVINA-D14 - Hari 14 
- Tugas: Program FPGA CPU+UART+timer bersama Fahmi/Johannes
- Acceptance: Actual boot string + board ID + SHA; memory signature
- Manifest: `evidence/davina/day-14/manifest.json`

## DAVINA-D15 - Hari 15 
- Tugas: Uji board firmware startup dan bus timeout reset
- Acceptance: 3 cold boots plus negative test; evidence archive
- Manifest: `evidence/davina/day-15/manifest.json`

## DAVINA-D16 - Hari 16 (UJIAN)
- Tugas: G4 - Integrasi awal: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Uji board firmware startup dan bus timeout reset. Knowledge: jelaskan data/control flow dan penyebab mismatch lintas interface. Skill: integrasikan fixture dari tim lain; diagnosis first divergence dan ulangi test. HW: CPU firmware boot board. AI: alur telemetry-predict-policy, data split dan fallback sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-16/manifest.json`

## DAVINA-D17 - Hari 17 
- Tugas: Hubungkan DSP BRAM/MMIO dan bounded scheduler control/readback; DMA ditunda
- Acceptance: Register integration test dan bus error handling
- Manifest: `evidence/davina/day-17/manifest.json`

## DAVINA-D18 - Hari 18 
- Tugas: Synthesize/place-route combined CPU/DSP; program board
- Acceptance: Bitstream SHA, hardware FFT/IFFT vectors, WNS/TNS
- Manifest: `evidence/davina/day-18/manifest.json`

## DAVINA-D19 - Hari 19 
- Tugas: Perbaiki critical paths dan cek resource/CDC/fault cases
- Acceptance: Timing target met; negative tests with actual traces
- Manifest: `evidence/davina/day-19/manifest.json`

## DAVINA-D20 - Hari 20 (UJIAN)
- Tugas: G5 - Robustness: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Perbaiki critical paths dan cek resource/CDC/fault cases. Knowledge: jelaskan latency, error, variasi atau fault yang dominan; nilai trade-off. Skill: uji nominal dan dua failure cases baru; buktikan recovery atau buka issue. HW: CPU-triggered FFT/IFFT board. AI: bounded action, readback dan no direct LLM access sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-20/manifest.json`

## DAVINA-D21 - Hari 21 
- Tugas: Integrasi PHY loopback dan UART control/data path; atomic config apply antar frame
- Acceptance: Board ACK/readback dan frame boundaries
- Manifest: `evidence/davina/day-21/manifest.json`

## DAVINA-D22 - Hari 22 
- Tugas: Uji IRQ/polling, backpressure, invalid length dan reset
- Acceptance: Actual UART logs, timeout and recovery
- Manifest: `evidence/davina/day-22/manifest.json`

## DAVINA-D23 - Hari 23 
- Tugas: Program integrated modem FPGA candidate dan 10 frames
- Acceptance: Real board payload roundtrip incl CPU + DSP FFT/IFFT
- Manifest: `evidence/davina/day-23/manifest.json`

## DAVINA-D24 - Hari 24 (UJIAN)
- Tugas: G6 - Verifikasi: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Program integrated modem FPGA candidate dan 10 frames. Knowledge: jelaskan coverage, batas validitas, resource dan bukti yang belum tersedia. Skill: replay clean environment, jalankan random/edge test dan catat seed/coverage. HW: 10-frame physical OFDM loopback. AI: 3 skenario replay policy dengan board atau stub berlabel sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-24/manifest.json`

## DAVINA-D25 - Hari 25 
- Tugas: Jalankan >=100 frames/6400 bits nominal di FPGA
- Acceptance: Actual tx/rx files and SHA, BER=0; cycles/frame
- Manifest: `evidence/davina/day-25/manifest.json`

## DAVINA-D26 - Hari 26 
- Tugas: 3 cold boots, 3 fault cases, replay konfigurasi AI di board yang sama
- Acceptance: Raw hardware logs, recovery, actual scheduler metrics
- Manifest: `evidence/davina/day-26/manifest.json`

## DAVINA-D27 - Hari 27 
- Tugas: Clean clone reproduce bitstream; peer review timing/constraints
- Acceptance: Build logs, DRC/CDC, WNS>=0/TNS=0 at frozen frequency
- Manifest: `evidence/davina/day-27/manifest.json`

## DAVINA-D28 - Hari 28 (UJIAN)
- Tugas: G7 - Release readiness: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Clean clone reproduce bitstream; peer review timing/constraints. Knowledge: jelaskan gap terhadap ISO/3GPP/O-RAN dan batas klaim produk. Skill: replay cross-team integration, telusuri satu failing case dan perbaiki atau laporkan. HW: 100-frame physical acceptance. AI: held-out benchmark, safety guard, physical ACK dan batas klaim sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-28/manifest.json`

## DAVINA-D29 - Hari 29 
- Tugas: Freeze bitstream; reprogram board dan replay policy apply serta modem
- Acceptance: Bitstream SHA, UART/JTAG dan witness
- Manifest: `evidence/davina/day-29/manifest.json`

## DAVINA-D30 - Hari 30 (UJIAN)
- Tugas: G8 - Final defense: fokus soc integration / fpga / ci; materi sejak gate sebelumnya, termasuk: Freeze bitstream; reprogram board dan replay policy apply serta modem. Knowledge: jelaskan arsitektur end-to-end dan kontribusi pribadi; defend satu keputusan teknis. Skill: demonstrasi ulang tugas individual dan payload end-to-end dari commit terkunci; jawab live case. HW: reprogram board and live demo. AI: live replay AI policy plus FPGA demo dan defense kontribusi sesuai peran.
- Acceptance: Skor K dan S terpisah; soal/hasil pada repo asesmen private; manifest, commit dan rekaman bukti; skor minimum masing-masing 80/100. HW gate terpisah. Catat bukti AI yang relevan per peran.
- Manifest: `evidence/davina/day-30/manifest.json`
