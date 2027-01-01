# Confidence check Bab 13: prosesor multi-cycle

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa arti ISA dan waktu adalah dua lapis berbeda | ISA menyebut hasil, bukan jumlah siklus. ADD sama di 1 dan 4 siklus. | [x] |
| 2 | menebak nilai yang harus bertahan antarfase | instruksi dan PC-nya sampai COMMIT; operand sampai EXECUTE, rs2 store sampai COMMIT; hasil dan data load sampai COMMIT. | [ ] |
| 3 | menjelaskan mengapa register sementara bukan register arsitektur | Program tidak bisa membacanya, dan isinya boleh berbeda di desain lain. | [x] |
| 4 | menggambar transisi dari HDS | F ke D; D ke X atau C; X ke M atau C; M ke C; C ke F. | [x] |
| 5 | menjelaskan mengapa semua efek ada di COMMIT | Status akhir baru pasti di sana, dan hanya ada satu titik untuk diperiksa. | [ ] |
| 6 | menunjukkan mengapa target yang benar di EXECUTE belum menjadi belokan | Masih calon; bisa ditolak karena tidak rata. | [x] |
| 7 | menjelaskan bagaimana memori zero-wait dipertahankan | Port tidak berubah; `mem_complete` selalu 1 di inti. | [x] |
| 8 | membandingkan model arsitektur dan model siklus | Yang satu menjawab apa, yang lain kapan. | [x] |
| 9 | menyejajarkan jejak dengan nomor commit | Jumlah siklus berbeda per instruksi, nomor commit tidak. | [x] |
| 10 | menemukan divergensi sebelum gejala akhirnya | Contoh M5: b_q = 0 di EXECUTE, sebelum register salah. | [ ] |
| 11 | menemukan dan memperbaiki efek dini atau nilai basi | M2 register dini, M3 store dini, M8 MDR tertimpa. | [x] |
| 12 | menghitung CPI dan batas artinya | 0,7 x 4 + 0,3 x 5 = 4,3. Tanpa periode clock, tidak berkata apa-apa tentang kecepatan. | [x] |
| 13 | menyebut sumbangan dan yang belum terbukti untuk UtilityCore | Cara menjaga arti saat waktu berubah. Belum: bus, trap, PPA, timing. | [ ] |
| 14 | menjelaskan mengapa ini belum pipeline | Hanya satu instruksi yang aktif. | [x] |

Catatan 2027-01-01: Davina menjawab soal yang mencakup semua pernyataan ini lewat teks, sesudah diberi resume, dan menyatakan semuanya dikerjakan sendiri. Tanda `[x]` diberikan pemeriksa (AI) pada jawaban yang benar; belum diuji mentor. Jawabannya ada di [JAWABAN_CONFIDENCE_HARI3](../JAWABAN_CONFIDENCE_HARI3.md), disalin apa adanya. Belum dicentang karena jawabannya belum tepat: nomor 2, 5, 10, 13.
