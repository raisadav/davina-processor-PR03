# Lembar prediksi Davina, Hari 1

WBS mewajibkan prediksi dan validasi yang independen dari AI. **Isi kolom prediksi sebelum membuka `JAWABAN.md` atau notebook**, lalu cek. Prediksi yang salah tidak perlu dihapus; tulis apa yang keliru.

Tanggal mulai: 30 Desember 2026

**Keterangan:** dijawab setelah hasil uji sudah ada dan setelah penjelasan konsep singkat dari AI, tanpa diberi jawabannya. Menurut Davina, lima jawaban pertama (Bab 0, dan Bab 1 selain soal enam field) dikerjakan sendiri (dikonfirmasi 30 Desember 2026). Soal enam field dan Bab 2 sampai 6: belum dikonfirmasi.

| Bab | Soal | Prediksi saya | Benar? | Catatan |
|---|---|---|---|---|
| 0 | AND diganti OR: kombinasi masukan pertama yang gagal? | 01, karena output AND = 0, sedangkan OR = 1 | ya | dijawab di chat, lihat keterangan |
| 1 | Pola 8 bit untuk -13, dan nilainya bila dibaca unsigned | 11110011; unsigned 243 | ya | dijawab di chat, lihat keterangan |
| 1 | Pada 4 bit: 15 + 1 dan 7 + 1, unsigned dan signed | 15 + 1 = 0000 dengan carry keluar: unsigned overflow, signed (-1 + 1) = 0. 7 + 1 = 1000: unsigned 8, signed -8 (overflow) | ya | dijawab di chat, lihat keterangan |
| 1 | Enam field dari `0x003100B3` | funct7 = 0000000, rs2 = 3, rs1 = 2, funct3 = 000, rd = 1, opcode = 0110011 | ya | dijawab dalam dua tahap |
| 1 | `1111 1111 1101` sebagai unsigned, signed, dan setelah sign-extend | unsigned 4093; signed -3; 32 bit: 11111111 11111111 11111111 11111101 | ya | dijawab di chat, lihat keterangan |
| 1 | Logika untuk 0,1 / 0,7 / 1,4 / 2,0 / 3,2 V (VIL 0,8, VIH 2,0) | 0,1 dan 0,7 V rendah (0); 1,4 V tidak terdefinisi; 2,0 dan 3,2 V tinggi (1) | ya | dijawab di chat, lihat keterangan |
| 2 | Mux: register = 0, immediate = 1. Keluaran untuk pilihan 0 dan 1? Bila kedua nilai sama? Bila pilihan berubah saat nilainya berbeda? | Pilihan 0: register; 1: immediate. Nilai sama: pilihan tidak berpengaruh. Nilai berbeda: keluaran berubah mengikuti masukan yang dipilih | ya |  |
| 2 | Keluaran priority encoder untuk `00000011` dan `00000000` | 00000011: index 1, valid 1. 00000000: tidak ada index yang aktif, valid 0 | ya | di RTL index menjadi 0 dan diabaikan karena valid 0 |
| 2 | Bentuk sederhana dari minterm 001, 011, 101, 111 | C, karena semua kondisi yang menghasilkan 1 memiliki C = 1 | ya |  |
| 2 | Delay AND empat masukan: rantai dan pohon | berantai 3 tg, pohon 2 tg | ya |  |
| 2 | a = 0, b = 80000000: kurang unsigned? kurang signed? | unsigned: a < b (0 < 2.147.483.648); signed: a > b (b = -2.147.483.648) | ya |  |
| 3 | Gambar 3.1 (hal. 86): tulis nilai d di tiap tepi naik, lalu q. Tutup dulu baris q di gambar; setelah menjawab, baca catatan 3.1.1 di CH03/JAWABAN.md | belum tahu | tidak dijawab | Dijelaskan AI: d = 1, 1, 0, 1 dan q = 1, 1, 0, 1; gambar q di buku keliru pada tepi 2 dan 3 |
| 3 | q bila (d, en) = (5,1) (9,0) (9,1) (2,0) | 5, 5 (ditahan), 9, 9 (ditahan) | ya | |
| 3 | Periode minimum untuk 120 ps, 1,8 ns, 90 ps, 150 ps | 120 + 1800 + 90 + 150 = 2160 ps = 2,16 ns | ya | |
| 3 | State setelah kode ilegal 5 dan satu tepi clock | IDLE (kode 0), karena kode 5 bukan state yang valid; rangkaian mulai lagi dari kondisi awal yang aman | ya | |
| 4 | (sum, carry) untuk 0+0, 0+1, 1+0, 1+1 satu bit | (0,0), (1,0), (1,0), (0,1) | ya | |
| 4 | Carry dan overflow: FFFFFFFF + 1; 7FFFFFFF + 1; 0 - 1 | FFFFFFFF + 1 = 00000000, carry 1, overflow 0. 7FFFFFFF + 1 = 80000000, carry 0, overflow 1. 0 - 1 = FFFFFFFF, carry 0, overflow 0 | ya | |
| 4 | SLT dan SLTU untuk FFFFFFFF dan 1 | SLT 1 (-1 < 1); SLTU 0 (4294967295 tidak lebih kecil dari 1) | ya | |
| 4 | 80000001 digeser oleh 0x12345621: SLL, SRL, SRA | geser 1 posisi (5 bit terbawah). SLL 00000002, SRL 40000000, SRA C0000000 | ya | |
| 4 | ADD 5+7, SUB 2, XOR FFFFFFFF, SLTU 10 (hex), berantai | 12, lalu 10, lalu FFFFFFF5, lalu SLTU = 0 | ya | |
| 5 | Berapa port baca, port tulis, dan bit alamat yang dibutuhkan? Apa aturan khususnya? | 2 port baca, 1 port tulis, 5 bit alamat; x0 selalu 0 dan tidak bisa diubah | ya |  |
| 5 | Baca x5 sebelum dan sesudah tepi saat x5 ditulis | sebelum 10, sesudah 25 (x5 berisi 10, ditulis 25) | ya |  |
| 5 | Tulis DEADBEEF ke x0, lalu baca x0 | 0, karena x0 selalu bernilai nol | ya |  |
| 6 | Apakah posisi rs1, rs2, dan rd berpindah saat format berubah? Mengapa itu penting? | Tetap sama pada format R, I, dan S; penting agar pembacaan register dan decoding konsisten | ya untuk posisi | alasannya belum tahu. Dijelaskan AI: register bisa mulai dibaca sebelum format dikenali, dan tidak perlu mux alamat |
| 6 | Instruksi `0x00C283B3`, dan `0x40C283B3` | add x7, x5, x12 dan sub x7, x5, x12 | ya |  |
| 6 | Kata mesin `addi x1, x2, -2048` | 0x80010093 | ya |  |
| 6 | `0x00012083`: valid? ilegal aritmetika? | opcode 0010011, valid 1, illegal 0 | tidak | opcode dan valid keliru, illegal benar. Dijelaskan AI: opcode 0000011 (load), valid 0, illegal 0 |

## Latihan demonstrasi, tanpa AI

Pembahasannya ada di [PEMBAHASAN_HARI1](final/PEMBAHASAN_HARI1.md), jadi lima kasus ini dipakai untuk latihan. Demonstrasi tanpa AI yang sebenarnya memakai kasus baru. Kerjakan dulu di kertas, lalu cek sendiri di terminal lab dengan perintah di bawah tabel.

| No | Kasus baru |
|---|---|
| 1 | Dekode `0x4062D1B3`: instruksi apa, register mana saja? |
| 2 | Tulis kata mesin untuk `xor x10, x11, x12` |
| 3 | 80000000 - 1: hasil, carry, overflow |
| 4 | Bila `we_i` putus (selalu 0), uji mana yang pertama gagal dan mengapa? |
| 5 | Gambar jalur satu kata mesin dari `instruction_i` sampai `result_o` |

```bash
cd CH06/model && python3 -c "from decode_model import *; w=0x4062D1B3; f=fields(w); print(f, decode_aritmetika(f['opcode'], f['funct3'], f['funct7'])[0]); print(hex(enc_r('XOR',10,11,12))); print(alu_model(0x80000000,1,1))"
```
