# Confidence check Bab 04: unit aritmetika logika

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menurunkan persamaan half adder dan full adder | Half: s = a^b, c = ab. Full: s = a^b^c, cout = ab + ac + bc. | [ ] |
| 2 | menjelaskan perambatan carry pada penjumlah kata | Carry bit i menjadi masukan bit i+1, jadi jalur terpanjang dari bit 0 ke bit teratas. | [ ] |
| 3 | membuat pengurangan dengan satu penjumlah bersama | a - b = a + ~b + 1; XOR membalik b dan carry-in menjadi 1. | [ ] |
| 4 | menjelaskan arti carry akhir pada pengurangan | Carry 1 berarti tidak ada borrow, yaitu a >= b unsigned. | [ ] |
| 5 | membedakan carry unsigned dan overflow signed | Carry: keluar jangkauan unsigned. Overflow: keluar jangkauan signed. | [ ] |
| 6 | memprediksi wraparound lebar tetap | 0xFFFFFFFF + 1 = 0; 0x7FFFFFFF + 1 = 0x80000000. | [x] |
| 7 | menurunkan syarat overflow jumlah dan kurang | ADD: tanda operand sama, tanda hasil berbeda. SUB: tanda operand berbeda, tanda hasil berbeda dari a. | [ ] |
| 8 | membuat status zero dan negative dari hasil terpilih | zero = (hasil == 0), negative = hasil[31]; dihitung setelah pemilihan operasi. | [ ] |
| 9 | membuat pembandingan signed dan unsigned eksplisit | `$signed` di kedua operand untuk SLT; tanpa cast untuk SLTU. | [ ] |
| 10 | menjelaskan isian SLL, SRL, SRA | SLL isi nol di kanan. SRL isi nol di kiri. SRA mengulang bit tanda. | [ ] |
| 11 | memakai aturan lima bit rendah untuk geser RV32 | Hanya b[4:0]; geser 32 sama dengan geser 0. | [x] |
| 12 | menyebutkan peta sepuluh kode ALU | 0 ADD, 1 SUB, 2 AND, 3 OR, 4 XOR, 5 SLL, 6 SRL, 7 SRA, 8 SLT, 9 SLTU; A sampai F ilegal. | [ ] |
| 13 | menjelaskan mengapa kode tak didukung memberi hasil aman dan flag | Menjalankan ADD diam-diam menyembunyikan kesalahan kontrol. Hasil nol dengan flag membuatnya terlihat. | [ ] |
| 14 | mengimplementasikan interface edurv32_alu lengkap | a_i, b_i, operation_i masuk; result, zero, negative, carry, overflow, illegal keluar. | [ ] |
| 15 | membangun model acuan notebook yang independen | Overflow dari jangkauan matematis, borrow dari a >= b, geser dari pangkat dua. | [ ] |
| 16 | menulis testbench ALU yang mendiagnosis kegagalan pertama | Cetak op, a, b, semua keluaran, dan harapan, lalu berhenti. | [ ] |
| 17 | membuat vektor saat carry dan overflow berbeda | FFFFFFFF + 1: carry 1, overflow 0. 7FFFFFFF + 1: carry 0, overflow 1. | [ ] |
| 18 | memasang dan mendeteksi defect carry, overflow, signedness, geser, dan kontrol | Delapan mutan RTL4-005, semuanya tertangkap. | [ ] |
| 19 | memberi alasan memakai penjumlah hasil inferensi | Alat sintesis memilih struktur sesuai target. Ditinjau ulang bila timing menunjukkan adder jadi jalur kritis. | [ ] |
| 20 | memetakan niat RV32I ke ALU tanpa mengklaim decoder sudah ada | Tabel ISA4-001 hanya memetakan makna. Decode baru dibuat di Bab 6. | [ ] |
| 21 | menulis HDS ringkas untuk merilis ALU | `requirements/HDS.md`, bagian ALU. | [ ] |
| 22 | menjelaskan apa yang dibuktikan Bab 4 dan apa yang masih butuh sintesis dan STA | Terbukti: fungsi pada 5072 vektor dan invariant. Sintesis generik hanya memeriksa latch dan loop. Frekuensi, area, daya: belum ada. | [ ] |
| 23 | meninjau RTL ALU buatan AI dengan bukti aritmetika independen | Jalankan vektor model dan kampanye mutan yang sama; jangan menilai dari gaya kode. | [ ] |

Jumlah: 23 pernyataan. Status: OPEN sampai kolom Davina terisi.
