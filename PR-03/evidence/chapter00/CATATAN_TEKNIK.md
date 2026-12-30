# Catatan notebook teknik: baseline Bab 0

**Tanggal:** 2026-12-30 (WIB). **Pertanyaan:** apakah lingkungan ini mampu membedakan desain yang benar dari yang salah, dan bisa diulang?

**Lingkungan.** Laptop Windows 11, RAM 8 GB (3,7 GB untuk Docker). Image `hpretl/iic-osic-tools@sha256:2a21dd4f866df8b10a2ec1754348306339087e0315be6b7915a699a2aa869c19`.

| Alat | Versi | Dipakai untuk |
|---|---|---|
| Icarus Verilog | 14.0 devel, s20260301-1515-g8e688c34-dirty | simulasi fungsi dan mutan (4-state) |
| Verilator | 5.054 | lint, SVA temporal, simulator kedua |
| Yosys | 0.71 | sintesis generik, cek latch dan loop |
| GNU binutils RISC-V | 2.47.20260726 | pemeriksaan silang encoding |
| Python | 3.12.3 | model acuan dan runner |

**Prediksi.** AND lulus empat kombinasi. OR gagal pertama kali pada a=0, b=1.

**Hasil.** PASS (4 pemeriksaan), FAIL `t=2 a=0 b=1 y=1 expected=0`, PASS setelah kembali ke berkas asli dengan hash yang sama.

**Pelajaran.**
1. Uji dengan 00 dan 11 saja tidak membedakan AND dari OR.
2. Lint bersih bukan bukti benar: 4 dari 5 defect lebar di RTL01-003 lolos dari Verilator `-Wall`.
3. Uji yang tidak pernah gagal tidak bisa dipercaya; karena itu setiap latihan RTL punya mutan.
4. Dua simulator menemukan masalah yang satu simulator lewatkan (lihat catatan akar masalah Bab 3).

**Kesimpulan terbatas.** Lingkungan siap untuk simulasi dan sintesis generik. Belum ada klaim timing, FPGA, atau silikon.
