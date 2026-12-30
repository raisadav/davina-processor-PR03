# Confidence check Bab 03: logika sekuensial

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa prosesor butuh state yang bertahan | Hasil instruksi dipakai instruksi berikutnya. Tanpa state, PC dan register hilang tiap kali masukan berubah. | [ ] |
| 2 | memprediksi keluaran flip-flop dari gelombang data dan clock | Ambil nilai d tepat sebelum tiap tepi naik; di antara tepi q tetap. | [ ] |
| 3 | membedakan latch dan flip-flop | Latch transparan selama enable tinggi. Flip-flop mengambil nilai hanya di tepi. Mutan M1 RTL3-001 menunjukkan bedanya. | [ ] |
| 4 | menjelaskan mengapa nonblocking cocok untuk state ber-clock | Semua sisi kanan dibaca dulu, lalu semua register diperbarui bersama, seperti flip-flop nyata. | [ ] |
| 5 | membuat register berparameter dengan enable | Reset dulu, lalu `else if (enable)`, selain itu tahan. RTL3-002. | [ ] |
| 6 | memberi alasan apakah suatu state butuh reset | Kontrol wajib berawal pasti. Data boleh tanpa reset bila ada jaminan ditulis sebelum dibaca. | [ ] |
| 7 | membedakan reset sinkron dan asinkron dengan pelepasan sinkron | Sinkron: hanya berlaku di tepi. Asinkron: langsung aktif, tetapi pelepasannya disinkronkan agar semua flip-flop keluar bersama. | [ ] |
| 8 | membuat dan menguji wraparound pencacah | Satu periode penuh, maksimum ke nol, tahan di kedua sisi batas, untuk lebar 2 sampai 8. | [ ] |
| 9 | menggambar FSM dan menulis next-state yang lengkap | Setiap state punya tujuan untuk setiap masukan, ditambah default ke state aman. | [ ] |
| 10 | membedakan keluaran Moore dan Mealy | Moore bergantung pada state saja. Mealy juga pada masukan, jadi lebih cepat satu siklus tetapi membuat jalur masukan ke keluaran. | [ ] |
| 11 | menjelaskan setup, hold, clock-to-Q, skew, uncertainty | Setup: stabil sebelum tepi. Hold: stabil sesudahnya. Clock-to-Q: tunda keluaran. Skew: beda waktu tiba clock. Uncertainty: cadangan jitter dan ketidakpastian. | [ ] |
| 12 | mengenali risiko setup di jalur panjang dan hold di jalur pendek | Setup gagal bila terlalu lambat dan bisa ditolong periode lebih panjang. Hold gagal bila terlalu cepat dan tidak bisa. | [ ] |
| 13 | menjelaskan metastabilitas tanpa mengklaim simulasi RTL menirunya | Flip-flop bisa lama tak menentu bila data berubah di jendela setup/hold. RTL hanya mengenal nilai digital dan tunda nol. | [ ] |
| 14 | memilih pola CDC awal dari kontrak sinyal | Level satu bit: dua flip-flop. Pulsa: toggle atau handshake. Data banyak bit: handshake atau FIFO asinkron. | [ ] |
| 15 | menjelaskan bahaya menyinkronkan bus berubah per bit | Tiap bit bisa tiba di siklus berbeda, jadi muncul gabungan yang tidak pernah dikirim. | [ ] |
| 16 | menyebutkan mengapa pelepasan reset menimbulkan masalah RDC | Bagian yang keluar reset lebih dulu bisa memakai data dari bagian yang masih reset, atau melanggar recovery/removal. | [ ] |
| 17 | menulis assertion temporal reset, tangkap, dan tahan | `reset \|=> q==0`, `en \|=> q==$past(d)`, `!en \|=> $stable(q)`. Ada di ch03_sva.sv. | [ ] |
| 18 | memasang dan mendeteksi defect sekuensial | Tepi turun, enable hilang, reset kalah oleh enable: semuanya tertangkap. | [ ] |
| 19 | menelusuri PC dan register konseptual antar siklus | 0, 4, 8, lalu 0x20 saat branch. Lihat ISA3-001 dan ISA3-002. | [ ] |
| 20 | membangun dan menguji sequencer IDLE-LOAD-EXECUTE-DONE | MP03-SEQUENCER: 428 pemeriksaan, lima mutan tertangkap, SVA lulus. | [ ] |
| 21 | menulis isi HDS minimum blok berstate | Inventaris state, kejadian pembaruan, reset, next-state, pemulihan, timing, CDC/RDC, kewajiban uji, definisi selesai. | [ ] |
| 22 | meninjau RTL sekuensial AI terhadap timing dan state | Periksa tepi, prioritas reset, nonblocking, state ilegal, lalu jalankan mutan. | [ ] |
| 23 | menyatakan apa yang dijamin sinkronisator dua flip-flop dan apa yang tidak | Mengurangi peluang metastabilitas menyebar. Tidak menjamin nol, tidak menjaga bus, dan tidak menjamin pulsa pendek tertangkap. | [ ] |
| 24 | membedakan aritmetika timing belajar dari sign-off STA | 2160 ps hanya penjumlahan. STA memakai pustaka, parasitik, semua corner, dan semua jalur. | [ ] |

Jumlah: 24 pernyataan. Status: OPEN sampai kolom Davina terisi.
