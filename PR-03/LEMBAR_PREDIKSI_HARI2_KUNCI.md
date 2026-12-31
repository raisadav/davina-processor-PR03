# Kunci belajar lembar prediksi Hari 2

**Dijawab dengan bantuan AI**, dinyatakan Davina pada 2026-12-31. Ini bukan prediksi mandiri. Prediksi mandirinya ada di [LEMBAR_PREDIKSI_HARI2_B.md](LEMBAR_PREDIKSI_HARI2_B.md), dengan soal yang berbeda.

Angkanya dihitung ulang dengan model Bab 6 sampai 10, dan jawaban konsep dicocokkan dengan RTL dan HDS: 16 soal dan 5 kasus benar.

| No | Bab | Soal | Jawaban |
|---|---|---|---|
| 1 | 7 | PC = 0x200 menjalankan `add`. Berapa PC berikutnya, dan mengapa bukan PC + 1? | 0x204. PC adalah alamat byte dan satu instruksi 4 byte. |
| 2 | 7 | `beq x5, x6, .-8` di PC 0x100, x5 = x6. Ke mana PC? Bila x5 berbeda dari x6? | Sama: 0x100 - 8 = 0x0F8. Berbeda: lanjut ke 0x104. |
| 3 | 7 | rs1 = FFFFFFFF, rs2 = 1. BLT diambil? BLTU diambil? | BLT: ya (-1 < 1). BLTU: tidak (4294967295 > 1). |
| 4 | 7 | `jal x1, .+32` di PC 0x200. Berapa target dan berapa isi x1? | Target: 0x200 + 0x20 = 0x220. x1 = PC + 4 = 0x204. |
| 5 | 7 | `jalr x1, 4(x5)` dengan x5 = 0x1001. Berapa targetnya? | 0x1001 + 4 = 0x1005, bit 0 dinolkan, jadi 0x1004. |
| 6 | 8 | Untuk ADD, ADDI, AUIPC, LUI: apa isi ALU-A, ALU-B, dan apa yang ditulis ke rd? | ADD: rs1, rs2; hasil ALU. ADDI: rs1, imm; hasil ALU. AUIPC: PC, imm; hasil ALU. LUI: tanpa ALU; immediate U. |
| 7 | 8 | x5 = 7, x12 = 11. `add x5, x5, x12`: nilai x5 sebelum dan sesudah tepi clock? | Sebelum: 7. Sesudah tepi naik: 18. |
| 8 | 8 | Selector writeback bernilai 3. Apa yang terjadi pada rd? | rd tidak berubah. Kode 3 ilegal, jadi tulis register ditahan. |
| 9 | 9 | `lw` di Bab 9: supported, deferred, atau illegal? Mengapa? | Deferred: sah di RV32I, tetapi jalur memorinya di Bab 10. |
| 10 | 9 | BEQ punya bit [11:7] = 12. Apakah x12 ditulis? | Tidak. Di format B bit itu bagian immediate, dan rf_we = 0. |
| 11 | 9 | Mutan "BRANCH menulis rd" diuji dengan `beq x0, x0, .+8`. Apakah ketahuan? | Ya: rf_we = 1 dan bit [11:7] = 8, jadi x8 ikut ditulis. |
| 12 | 10 | Word di 0x2000 = A1B2C3D4. Hasil LBU di 0x2000, 0x2001, 0x2002, 0x2003? | D4, C3, B2, A1 (little-endian), 24 bit atas nol. |
| 13 | 10 | Byte 0x80 dibaca LB dan LBU. Apa hasilnya? | LB: FFFFFF80 (-128). LBU: 00000080 (128). |
| 14 | 10 | `sb x6, 1(x5)` dengan x6 = 11223344. Berapa wdata dan wstrb? | wdata = 00004400 wstrb = 0010 |
| 15 | 10 | `lw` pada alamat 0x2002. Apa yang dilakukan prosesor ini? | Ditolak (misaligned): memori, register, dan PC tidak berubah. |
| 16 | 10 | `lw x0, 0(x5)`. Apakah memori tetap dibaca? | Ya, memori tetap dibaca. Hasilnya dibuang, x0 tetap 0. |

## Kasus demonstrasi (ringkas)

| No | Jawaban |
|---|---|
| 1 | `bne x5, x6, .-8`; bila diambil 0x40 - 8 = 0x38 |
| 2 | AUIPC: immediate U, ADD, ALU-A = PC, ALU-B = immediate, writeback = hasil ALU, rf_we = 1, tanpa lompat, supported; x3 = PC + 0x1000 |
| 3 | alamat efektif 0x1004, alamat port 0x1004, offset 0, tidak ditolak |
| 4 | `lui x1, 0x10` di PC 0: butuh wb_sel = 2, yang tertulis hasil ALU (x2 + x0) |
| 5 | register x5 -> ALU (x5 + 1) -> port memori, alamat word -> unit load, offset 1, isi nol -> mux writeback -> x7; PC + 4 |
