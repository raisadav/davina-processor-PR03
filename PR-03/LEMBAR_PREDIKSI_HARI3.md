# Lembar prediksi Davina, Hari 3

Status: terisi, belum diuji mentor. Disalin dari foto tulisan tangan yang diterima 2027-01-01: 9 benar, 4 benar sebagian, 3 keliru. Jawaban yang keliru tidak diubah. Kuncinya di [LEMBAR_PREDIKSI_HARI3_KUNCI](LEMBAR_PREDIKSI_HARI3_KUNCI.md).

Hasil uji RTL sudah ada lebih dulu, jadi lembar ini mengukur pemahaman, bukan prediksi sebelum simulasi. Tabel FSM dan ketentuan Bab 13 dan 14 diminta dari AI sebelum foto ini dikirim. Kolom **Koreksi Davina** disalin dari foto tulisan tangan kedua, 2027-01-01, ditulis sesudah pemeriksa (AI) menjelaskan kesalahannya dan memberi pertanyaan pemandu. Ketujuh koreksinya benar; kolom **Hasil** tetap memakai jawaban pertama.

| No | Bab | Soal | Jawaban Davina | Asal | Hasil | Koreksi pemeriksa (AI) | Koreksi Davina |
|---|---|---|---|---|---|---|---|
| 1 | 11 | `sw x6, 8(x5)` di PC 0x40, x5 = 0x100. Apa yang terjadi pada register, memori, dan PC? | register tidak berubah. Memori alamat 0x108 diisi byte dari x6 (store word). PC maju menjadi 0x44 | sendiri | benar | yang ditulis satu word, 4 byte: 0x108 sampai 0x10B |  |
| 2 | 11 | `fence` di PC 0x20. Apa statusnya? Berapa PC sesudah satu siklus? | `fence` berstatus deferred. PC maju menjadi 0x24 setelah satu siklus | sendiri | sebagian | statusnya benar; PC tetap 0x20 karena instruksinya ditolak | PC tetap, tidak berubah, karena instruksi ditolak dan tidak boleh melakukan COMMIT |
| 3 | 11 | `lw x0, 4(x5)`, x5 = 0x200. Apakah memori dibaca? Apakah x0 berubah? Apakah PC maju? | memori dibaca dari alamat 0x204. x0 tidak berubah karena selalu bernilai 0. PC maju menjadi PC + 4 | sendiri | benar |  |  |
| 4 | 11 | `jal x1, .+10` di PC 0x80. Apa statusnya? Apa yang terjadi pada x1 dan PC? | status legal. x1 diisi 0x84 (PC + 4), sedangkan PC menjadi 0x8A (0x80 + 10) | sendiri | keliru | hitungan 0x8A benar, tetapi bukan kelipatan 4. Target tidak rata: x1 tetap, PC tetap 0x80 | 0x8A bukan kelipatan 4. Akibatnya target JAL tidak valid. x1 tidak berubah dan PC tetap 0x80. Catatan: karena target 0x8A tidak sejajar 4 byte, instruksi JAL ditolak sesuai ketentuan alignment pada spesifikasi |
| 5 | 11 | Isi akhir semua register sama dengan model, tetapi baris ke-3 jejaknya berbeda. Apakah prosesornya benar? | prosesor belum tentu benar. Walaupun hasil akhir sama, jejak instruksi berbeda dari model sehingga perlu diperiksa | sendiri | sebagian | alasannya benar; kesimpulannya: tidak lulus, karena jejak ke-3 sudah menyimpang | tidak lulus. Satu baris jejak yang berbeda sudah menunjukkan ketidaksesuaian dengan model |
| 6 | 12 | HDS, RTL, dan uji berbeda pendapat. RTL dan uji sama-sama mengatakan A, HDS mengatakan B, dan ujinya lulus. Apa yang kamu periksa lebih dulu? | periksa RTL dan hasil uji terlebih dahulu, terutama apakah keduanya menggunakan spesifikasi yang sama. Setelah itu cocokkan dengan HDS | sendiri | keliru | urutannya terbalik: HDS dan aturan di atasnya dulu, baru RTL dan uji | HDS (Hardware Design Specification), karena menjadi acuan perilaku yang harus dipenuhi RTL dan pengujian |
| 7 | 12 | Sebuah log berbunyi "PASS: 500 pemeriksaan store". Tulis satu klaim yang didukungnya dan satu yang tidak. | didukung: 500 pemeriksaan store berhasil. Tidak didukung: seluruh kemungkinan instruksi store pasti benar | sendiri | benar |  |  |
| 8 | 12 | "Memori harus cepat." Ubah menjadi satu kewajiban yang bisa diuji. | waktu akses memori harus maksimal 10 ns untuk setiap pembacaan dalam kondisi pengujian yang ditentukan | sendiri | benar | lebih tegas bila titik awal dan akhir pengukurannya disebut |  |
| 9 | 13 | Di prosesor multi-cycle, berapa siklus untuk `lui`, `sh` yang rata, `ebreak`, dan `beq` yang diambil? | `lui` 4, `sh` 5, `ebreak` 3, `beq` diambil 4 siklus. `lui` instruksi biasa, `sh` store, `ebreak` deferred/illegal | sendiri | benar | `ebreak` deferred, bukan illegal |  |
| 10 | 13 | Program berisi 6 instruksi ALU, 3 load, dan 1 branch. Berapa siklus semuanya, dan berapa CPI-nya? | 42 siklus, CPI = 4,2. Uraian: (6 x 4) + (3 x 5) + (1 x 4) = 43 siklus | sendiri | sebagian | uraiannya benar; jawaban akhirnya seharusnya 43 dan CPI 4,3 | 24 + 15 + 4 = 43, kemudian 43 : 10 = 4,3 CPI |
| 11 | 13 | x7 = 6 dan instruksinya `add x7, x7, x7`. Berapa isi x7 selama EXECUTE, dan sesudah COMMIT? | saat EXECUTE, hasil sementara x7 = 12. Setelah commit, x7 = 12 | sendiri | sebagian | selama EXECUTE x7 masih 6; angka 12 baru ada di exec_q | di state COMMIT, karena register hanya boleh berubah pada state tersebut |
| 12 | 13 | Store dirusak sehingga menulis di MEMORY. Isi memori akhirnya tetap benar. Pemeriksaan apa yang menemukannya? | gunakan pemeriksaan waktu penulisan (write timing check) untuk memastikan memori hanya ditulis saat COMMIT | sendiri | benar |  |  |
| 13 | 14 | Delapan instruksi bebas hazard masuk pipeline tanpa jeda. Berapa siklus semuanya? Di siklus berapa instruksi ke-3 commit? | 12 siklus. Instruksi ke-3 commit pada siklus 7; instruksi ke-k selesai pada siklus k + 4 | sendiri | benar |  |  |
| 14 | 14 | Masih program nomor 13. Di siklus 4, instruksi ke-2 ada di tahap apa? | tahap MEM | sendiri | keliru | EX: IF di siklus 2, ID di 3, EX di 4. Yang di MEM adalah instruksi ke-1 | instruksi ke-2 masuk IF pada siklus 2. Urutannya IF (2), ID (3), EX (4), MEM (5), WB/COMMIT (6) |
| 15 | 14 | x5 = 100. Programnya `addi x5, x0, 3` lalu `addi x6, x5, 1`. Berapa x6 menurut ISA? Berapa x6 di pipeline Bab 14? | ISA: x6 = 4. Pipeline Bab 14: x6 = 101. Belum ada forwarding atau stall, sehingga instruksi kedua membaca nilai lama x5 = 100 | sendiri | benar |  |  |
| 16 | 14 | Di WB, valid = 0, tetapi kawat rd berisi 7 dan datanya 0x55. Apakah x7 ditulis? Mengapa? | tidak ditulis. valid = 0 membuat slot tidak boleh melakukan perubahan meskipun rd = 7 dan data = 0x55 | sendiri | benar |  |  |

Kolom **Asal** diisi menurut pernyataan Davina pada 2027-01-01: semua dikerjakan sendiri. Angka diperiksa dengan model Bab 11, 13, dan 14.

## Demonstrasi tanpa AI

Pilih satu dari tiap baris, lalu kerjakan di depan pembimbing.

| No | Yang dikerjakan | Tanda berhasil |
|---|---|---|
| 1 | gambar jalur satu load dari PC sampai register di prosesor single-cycle | setiap blok disebut tugasnya |
| 2 | gambar jalannya satu store di multi-cycle, tandai siklus menulisnya | tulis hanya di COMMIT |
| 3 | isi tabel tahap pipeline untuk lima instruksi | commit di siklus 5 sampai 9 |
| 4 | terima satu dokumen yang belum pernah dilihat, buat kartu dokumennya | pengamatan terpisah dari dugaan |
| 5 | jelaskan mengapa pipeline ini belum boleh menjalankan program buatan compiler | menyebut Bab 15 dan 16 |
