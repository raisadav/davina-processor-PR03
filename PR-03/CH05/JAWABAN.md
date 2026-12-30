# Jawaban Bab 5: register file (PR-D1.05)

| Item | Status | Bukti |
|---|---|---|
| NB5-001 sampai 004 | DONE | [notebook](notebook/NB_CH05.ipynb), CSV di [evidence/chapter05](../evidence/chapter05/) |
| RTL5-001 sampai 005 | DONE | log per ID di [evidence/chapter05](../evidence/chapter05/) |
| ISA5-001 sampai 004 | DONE | notebook |
| Mini-project Verified Register-ALU Slice | DONE, kecuali reproduksi rekan | [RTL5-005.log](../evidence/chapter05/RTL5-005.log) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## RTL5

| ID | Isi | Verifikasi |
|---|---|---|
| 001 | satu tulis, satu baca | pewaktuan tepi, `we_i`, dan tepi turun sebagai mutan |
| 002 | dua port baca | alamat berbeda dan sama; port 2 memakai alamat port 1 |
| 003 | pelindung x0 di sekitar bank mentah | upaya tulis x0, SVA x0 di dua port |
| 004 | `edurv32_regfile` lengkap | 1074 siklus, 16 bin cakupan, 7 mutan, injeksi `we_i = x`, 6 SVA |
| 005 | register file dan ALU beku | nilai awal soal, semua kelas operasi, x0, kode ilegal, 3 mutan |

Setiap port diperiksa **sebelum dan sesudah** tepi naik. Tanpa pemeriksaan sebelum tepi, mutan write-through (M5) akan lolos.

## Garis waktu tabrakan x5

| Siklus | we | wdata | Baca sebelum tepi | Baca sesudah tepi |
|---|---|---|---|---|
| 0 | 1 | 11111111 | belum terdefinisi | 11111111 |
| 1 | 1 | 22222222 | 11111111 | 22222222 |
| 2 | 0 | 33333333 | 22222222 | 22222222 |

## Kontrak mini-project (Tabel 5.11)

| Syarat | Hasil |
|---|---|
| Inisialisasi register | x1=5, x2=3, x3=FFFFFFFF, x4=80000000, x10=20, x11=4 |
| ADD, SUB; AND, OR, XOR; SLL, SRL, SRA; SLT, SLTU | semua pasangan register awal, sesuai model ALU beku |
| x0 | nol sebagai rs1 maupun rs2 untuk sepuluh operasi, juga saat ditulis |
| Kode ALU ilegal | A sampai F: hasil 0, `illegal_o` 1 |
| Bukti mutasi | port 2 salah terlihat sebagai operand salah: rs1=x1, rs2=x2 memberi b=5, seharusnya 3 |
| Reproduksi di lingkungan lain | OPEN |

## Catatan akar masalah: x0 bisa ditulis

- **Tanda teramati:** pembacaan x0 bukan nol. Di RTL5-004 kegagalan pertama sudah muncul pada pembacaan x0 sebelum tulis pertama (`xxxxxxxx`).
- **Tanda yang diharapkan:** x0 selalu 0.
- **Pemicu:** membaca x0, atau menulis nilai bukan nol ke alamat 0 lalu membacanya.
- **Requirement yang dilanggar:** HDS-RF-003 dan HDS-RF-004.
- **Akar masalah:** x0 diperlakukan sebagai penyimpanan biasa.
- **Perbaikan:** tahan tulis ke alamat 0 dan paksa baca alamat 0 bernilai nol.
- **Regresi wajib:** terarah, acak, SVA, mutasi, dan integrasi ALU. Semuanya lulus pada RTL asli.

Menahan tulis saja tidak cukup, karena tanpa reset isi elemen 0 tidak pernah terdefinisi. Memaksa baca nol saja sudah benar secara fungsi; menahan tulis mencegah aktivitas yang tidak perlu.

## ISA5

- **001.** x5 dan x12: `00101`, `01100`; x0 dan x31: `00000`, `11111`.
- **002.** Sebagai sumber, x0 hanyalah operand nol, jadi ALU tidak butuh logika khusus. Sebagai tujuan, hasilnya dibuang menurut ISA; register file yang menjaminnya.
- **003.** x5=7, x12=11: ADD 12 (hex), SUB FFFFFFFC, SLT 1, SLL 3800.
- **004.** Yang dibutuhkan dari decoder: rs1, rs2, rd, dan niat operasi.

## Prediksi awal 5.1.2

Dua port baca (ALU butuh dua operand sekaligus), satu port tulis (paling banyak satu tujuan per instruksi), lima bit alamat (2^5 = 32), dan x0 selalu nol. Yang harus diuji: mengubah `raddr1_i` tidak boleh mengubah port 2. Desain dengan kedua port terikat ke satu alamat tetap lulus bila ujinya hanya memakai alamat yang sama.
