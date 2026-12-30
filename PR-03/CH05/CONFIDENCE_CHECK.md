# Confidence check Bab 05: register file

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa RV32I punya 32 register integer | Field register lima bit di instruksi; 32 nama terlihat oleh perangkat lunak. Ini ketetapan ISA. | [ ] |
| 2 | menurunkan lebar alamat register | log2(32) = 5 bit. | [ ] |
| 3 | memberi alasan dua port baca dan satu port tulis | Tipe R membaca dua sumber dan menghasilkan satu tujuan per instruksi pada baseline ini. | [ ] |
| 4 | menjelaskan mengapa x0 invariant arsitektural, bukan trik inisialisasi | x0 harus nol setelah upaya tulis apa pun, bukan hanya di awal. | [ ] |
| 5 | membedakan ketetapan ISA dari keputusan port, reset, dan tabrakan | ISA: 32 register, 32 bit, x0 nol. Proyek: jumlah port, tanpa reset, lama sebelum tepi dan baru sesudahnya. | [ ] |
| 6 | menyebutkan interface register file dari ingatan | clk_i, raddr1_i, raddr2_i, rdata1_o, rdata2_o, we_i, waddr_i, wdata_i. | [ ] |
| 7 | menjelaskan mengapa register bukan nol tidak di-reset | ISA tidak menjanjikan nilai awal, reset menambah biaya dan menghalangi pemetaan ke memori. Program wajib menulis dulu. | [ ] |
| 8 | memprediksi baca/tulis alamat sama sebelum dan sesudah tepi | Sebelum tepi nilai lama, sesudah tepi nilai baru. | [x] |
| 9 | menulis HDS Bab 5 dan menelusurkannya ke bukti | HDS-RF-001 sampai 012 di `requirements/`, dengan kolom bukti. | [ ] |
| 10 | membangun model register file Python yang independen | Menyimpan riwayat tulis dan mencari tulis terakhir, bukan larik 32 elemen. | [ ] |
| 11 | mengimplementasikan RTL register file yang bisa disintesis | edurv32_regfile.sv; Yosys menerimanya tanpa latch. | [ ] |
| 12 | menulis uji x0, WE, baca ganda, alamat sama, dan tabrakan | Semua ada di urutan terarah RTL5-004 dengan nama kelas di tiap baris. | [ ] |
| 13 | menjalankan scoreboard acak deterministik setelah inisialisasi | Semua register ditulis dulu, lalu 1000 siklus dengan seed 5504. | [ ] |
| 14 | menyatakan x0 dan kontrol dikenal sebagai assertion | a_x0_port1, a_x0_port2, a_kendali. | [ ] |
| 15 | memilih target cakupan tanpa menganggapnya bukti | 16 bin dan 32 indeks per port terisi. Cakupan menunjukkan apa yang dikunjungi, bukan kebenarannya. | [ ] |
| 16 | memasang dan mendeteksi defect x0, port, WE, indeks, tabrakan | M1 sampai M6, semuanya tertangkap. | [ ] |
| 17 | membuat bukti PASS-FAIL-PASS dan catatan akar masalah | RTL5-004.log dan catatan x0 di CH05/JAWABAN.md. | [ ] |
| 18 | mengintegrasikan register file ke ALU beku tanpa mengubah interface | RTL5-005 memakai berkas ALU yang sama; hash-nya tercatat. | [ ] |
| 19 | menjelaskan jalur kombinasional baru dari baca register ke ALU | Alamat, mux baca 32 ke 1, ALU, lalu hasil dalam satu siklus; ini jadi kandidat jalur kritis. | [ ] |
| 20 | mengemas blok sebagai perilaku, implementasi, bukti, dan keputusan | HDS, RTL, log dan manifest, ADR-RF-001 dan 002. | [ ] |
| 21 | meninjau RTL register file AI terhadap HDS | Cek x0 di kedua port, tidak ada reset, tidak ada bypass tersembunyi, X tidak disamarkan. | [ ] |
| 22 | menjelaskan batas bukti Bab 5 | Terbukti: fungsi dan semantik tepi di simulasi. Belum: STA, makro memori, tata letak, silikon. | [ ] |

Jumlah: 22 pernyataan. Status: OPEN sampai kolom Davina terisi.
