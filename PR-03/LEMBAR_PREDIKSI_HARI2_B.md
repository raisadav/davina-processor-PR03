# Lembar prediksi Davina, Hari 2, versi B

Status: terisi, belum diuji mentor. Ditulis tangan oleh Davina pada 2026-12-31 dan disalin ke sini. Dikerjakan setelah latihan dan setelah hasil uji RTL ada, jadi ini ukuran pemahaman, bukan prediksi sebelum simulasi.

**Asal jawaban, menurut pernyataan Davina:** nomor 3, 6, 12, dan 13 dibantu AI. Dua belas nomor lain dikerjakan sendiri: 8 benar, 3 benar sebagian, 1 keliru. Jawaban yang keliru tidak diubah. Empat nomor yang dibantu AI diganti dengan soal baru di bagian bawah; keempatnya dinyatakan dikerjakan sendiri dan benar.

| No | Soal | Jawaban Davina | Asal | Hasil | Koreksi pemeriksa (AI) |
|---|---|---|---|---|---|
| 1 | PC = 0x3FC menjalankan `sub`. Berapa PC berikutnya? | 0x400, karena `sub` tidak melompat, jadi PC + 4 | sendiri | benar |  |
| 2 | `bne x5, x6, .-20` di PC 0x200. Ke mana PC bila x5 sama dengan x6? Bila berbeda? | x5 = x6: 0x204. Berbeda: 0x1EC (0x200 - 20) | sendiri | benar |  |
| 3 | rs1 = 80000000, rs2 = 00000001. Apakah `bge` melompat? Apakah `bgeu` melompat? | `bge` tidak melompat karena -2147483648 lebih kecil dari 1. `bgeu` melompat karena 0x80000000 lebih besar secara unsigned | dibantu AI | benar |  |
| 4 | `jal x1, .-40` di PC 0x300. Berapa target, dan berapa isi x1? | target 0x2D8 (0x300 - 40), x1 = 0x304 | sendiri | benar | digit D dibaca dari tulisan tangan |
| 5 | `jalr x1, -3(x5)` di PC 0x500, x5 = 0x1008. Berapa target, dan berapa isi x1? | 0x1008 - 3 = 0x1005, bit 0 dihapus: 0x1004. x1 = 0x504 | sendiri | benar |  |
| 6 | Untuk `sub`, `andi`, dan `auipc`: apa masukan A, masukan B, dan apa yang ditulis ke rd? | `sub`: rs1, rs2, hasil pengurangan. `andi`: rs1, immediate, hasil AND. `auipc`: PC, immediate, PC + immediate yang digeser 12 bit | dibantu AI | benar |  |
| 7 | x8 = 20. Berapa x8 sebelum dan sesudah tepi clock pada `add x8, x8, x8`? | sebelum 20, sesudah 40 | sendiri | benar |  |
| 8 | Kode pemilih masukan A berisi kode yang tidak dikenal. Apa yang terjadi pada rd? | masukan ALU tidak valid dan hasil rd tidak dapat dipastikan | sendiri | keliru | rd tidak ditulis (ADR-DP-001) |
| 9 | Apa status `sra`, `lbu`, dan `fence`? Mana yang membuat PC tetap? | `sra` S, `lbu` D, `fence` I. `lbu` membuat PC tetap | sendiri | sebagian | `fence` deferred, bukan illegal; PC juga tetap |
| 10 | Sebuah `bge` punya angka 20 di posisi bit rd. Apakah x20 ditulis? | tidak, karena `bge` tidak menulis rd | sendiri | benar |  |
| 11 | Kontrol sengaja dirusak sehingga branch ikut menulis rd. Ujinya memakai branch dengan angka 0 di posisi bit rd. Apakah kerusakannya ketahuan dari isi register? | tidak ketahuan, karena angka 0 menunjuk x0 yang tidak dapat berubah | sendiri | benar |  |
| 12 | Word di 0x3000 = 0F1E2D3C. Berapa hasil `lbu` di 0x3000, 0x3001, 0x3002, dan 0x3003? | 3C, 2D, 1E, 0F (little-endian) | dibantu AI | benar |  |
| 13 | Halfword 9001 dibaca dengan `lh` dan `lhu`. Apa hasilnya? | `lh` FFFF9001 (sign extension), `lhu` 00009001 (zero extension) | dibantu AI | benar |  |
| 14 | `sh x6, 2(x5)`, x5 = 0x2000, x6 = AABBCCDD. Byte apa yang ditulis, dan ke alamat mana saja? | DD ke 0x2002, CC ke 0x2003 | sendiri | benar |  |
| 15 | `sh` ke alamat 0x2003. Apa yang terjadi pada memori dan PC? | alamat tidak rata; memori tidak berubah; PC masuk ke penanganan exception | sendiri | sebagian | PC tetap; belum ada trap (ADR-MEM-002) |
| 16 | `lw x0, 2(x5)`, x5 = 0x2000. Apakah memori dibaca? Bagaimana PC-nya? | memori tidak dibaca karena 0x2002 tidak rata; PC masuk ke penanganan exception | sendiri | sebagian | PC tetap; belum ada trap (ADR-MEM-002) |

Angka diperiksa dengan model Bab 6 sampai 10; nomor 8 sampai 11, 15, dan 16 dicocokkan dengan RTL dan HDS.

## Soal pengganti untuk nomor yang dibantu AI

| No | Soal | Jawaban Davina | Asal | Hasil |
|---|---|---|---|---|
| 3b | rs1 = FFFFFFFE, rs2 = 00000002. Apakah `blt` melompat? Apakah `bltu` melompat? | `blt` melompat karena FFFFFFFE dianggap -2, lebih kecil dari 2. `bltu` tidak melompat karena dianggap angka unsigned yang lebih besar dari 2 | sendiri | benar |
| 6b | Untuk `xor`, `ori`, dan `lui`: apa masukan A, masukan B, dan apa yang ditulis ke rd? | `xor`: rs1, rs2, hasil XOR. `ori`: rs1, immediate, hasil OR. `lui`: A dan B tidak dipakai, rd = immediate 20 bit digeser kiri 12 bit | sendiri | benar |
| 12b | Word di 0x2000 = 99887766. Berapa hasil `lbu` di 0x2001 dan 0x2003? | 0x2001: 00000077. 0x2003: 00000099 (little-endian, zero extension) | sendiri | benar |
| 13b | Byte A0 dibaca dengan `lb` dan `lbu`. Apa hasilnya? | `lb` FFFFFFA0 karena bit tertinggi 1; `lbu` 000000A0 | sendiri | benar |
