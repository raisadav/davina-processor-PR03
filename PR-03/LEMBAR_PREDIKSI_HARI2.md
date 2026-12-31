# Lembar prediksi Davina, Hari 2

WBS mewajibkan prediksi dan validasi yang independen dari AI. **Isi kolom prediksi sebelum membuka `JAWABAN.md` atau notebook**, lalu cek. Prediksi yang salah tidak perlu dihapus; tulis apa yang keliru.

Status: digantikan versi B. Prediksi mandiri dikerjakan pada soal baru di [LEMBAR_PREDIKSI_HARI2_B.md](LEMBAR_PREDIKSI_HARI2_B.md); lembar ini tetap kosong. Jawaban yang dibuat dengan bantuan AI dicatat terpisah di [LEMBAR_PREDIKSI_HARI2_KUNCI.md](LEMBAR_PREDIKSI_HARI2_KUNCI.md).

| Bab | Soal | Prediksi saya | Benar? | Catatan |
|---|---|---|---|---|
| 7 | PC = 0x200 menjalankan `add`. Berapa PC berikutnya, dan mengapa bukan PC + 1? | | | |
| 7 | `beq x5, x6, .-8` di PC 0x100, x5 = x6. Ke mana PC? Bila x5 berbeda dari x6? | | | |
| 7 | rs1 = FFFFFFFF, rs2 = 1. BLT diambil? BLTU diambil? | | | |
| 7 | `jal x1, .+32` di PC 0x200. Berapa target dan berapa isi x1? | | | |
| 7 | `jalr x1, 4(x5)` dengan x5 = 0x1001. Berapa targetnya? | | | |
| 8 | Untuk ADD, ADDI, AUIPC, LUI: apa isi ALU-A, ALU-B, dan apa yang ditulis ke rd? | | | |
| 8 | x5 = 7, x12 = 11. `add x5, x5, x12`: nilai x5 sebelum dan sesudah tepi clock? | | | |
| 8 | Selector writeback bernilai 3. Apa yang terjadi pada rd? | | | |
| 9 | `lw` di Bab 9: supported, deferred, atau illegal? Mengapa? | | | |
| 9 | BEQ punya bit [11:7] = 12. Apakah x12 ditulis? | | | |
| 9 | Mutan "BRANCH menulis rd" diuji dengan `beq x0, x0, .+8`. Apakah ketahuan? | | | |
| 10 | Word di 0x2000 = A1B2C3D4. Hasil LBU di 0x2000, 0x2001, 0x2002, 0x2003? | | | |
| 10 | Byte 0x80 dibaca LB dan LBU. Apa hasilnya? | | | |
| 10 | `sb x6, 1(x5)` dengan x6 = 11223344. Berapa wdata dan wstrb? | | | |
| 10 | `lw` pada alamat 0x2002. Apa yang dilakukan prosesor ini? | | | |
| 10 | `lw x0, 0(x5)`. Apakah memori tetap dibaca? | | | |

## Latihan demonstrasi, tanpa AI

Kerjakan dulu di kertas, lalu cek dengan perintah di bawah tabel.

| No | Kasus |
|---|---|
| 1 | Dekode `0xFE629CE3`: instruksi apa, dan ke mana bila PC = 0x40 dan cabang diambil? |
| 2 | Isi satu baris tabel kontrol untuk `auipc x3, 0x1` |
| 3 | x5 = 0x1003. `lh x6, 1(x5)`: alamat efektif, alamat port, offset, dan apakah ditolak? |
| 4 | Bila `wb_sel` tersangkut di 0, instruksi mana yang pertama salah pada program mini-project Bab 9? |
| 5 | Gambar jalur `lbu x7, 1(x5)` dari kata mesin sampai x7 |

```bash
python3 -c "import sys; sys.path[:0]=['CH04/model','CH05/model','CH06/model','CH07/model','CH09/model','CH10/model']; from memori_model import *; w=0xFE629CE3; print(fields(w), immediate(w,'B')); print(hex(alamat_efektif(0x1003,1)), rata(0x1004,2))"
```
