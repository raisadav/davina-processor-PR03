# Confidence check Bab 02: logika kombinasional

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa keluaran kombinasional hanya bergantung pada masukan sekarang | Tidak ada elemen penyimpan. Masukan yang sama selalu memberi keluaran yang sama setelah stabil. | [ ] |
| 2 | menurunkan persamaan mux dua masukan | y = (NOT s AND a) OR (s AND b). | [ ] |
| 3 | menetapkan kebijakan untuk kode selector tak terpakai | Tulis di HDS dan uji. Di sini keluaran dipaksa nol dan tanda galat aktif (ADR-CH02-001). | [ ] |
| 4 | merancang dan memverifikasi decoder one-hot ber-enable | Keluaran 2^index bila enable, nol bila tidak; semua index diuji untuk kedua nilai enable. | [ ] |
| 5 | membedakan decoder dan demultiplexer | Decoder mengubah kode menjadi one-hot. Demultiplexer meneruskan data ke salah satu tujuan; decoder dengan enable sebagai data berperilaku sama. | [ ] |
| 6 | membedakan encoder dan priority encoder | Encoder biasa mengandaikan satu masukan aktif. Priority encoder tetap pasti saat beberapa aktif. | [x] |
| 7 | menyatakan dan menguji urutan prioritas | Bit terbesar menang, `valid=0` bila kosong; 256 pola diuji habis di RTL02-003. | [ ] |
| 8 | mengimplementasikan pembandingan signed dan unsigned dengan sengaja | Operand signed di-cast eksplisit di kedua sisi. 0xFFFFFFFF < 1 benar untuk signed, salah untuk unsigned. | [ ] |
| 9 | menurunkan ekspresi Boolean dari tabel kebenaran | Jumlahkan minterm bernilai 1, lalu sederhanakan. | [ ] |
| 10 | menyederhanakan ekspresi dan membuktikan setara | Enumerasi semua masukan. 001, 011, 101, 111 menjadi C, tanpa contoh penyangkal. | [ ] |
| 11 | memilih antara assign, ekspresi kondisional, dan always_comb | assign untuk satu ekspresi, `?:` untuk pilihan dua arah, always_comb untuk case atau beberapa keluaran. | [ ] |
| 12 | mengenali penugasan tidak lengkap yang menyiratkan penyimpan | Ada jalur tanpa nilai, misalnya `if` tanpa `else`. Yosys menolak mutan latch di LIB02. | [ ] |
| 13 | mengenali siklus kombinasional pada graf dependensi | Telusuri tepi sampai kembali ke simpul awal. Penaksir NB02-003 dan Yosys menolaknya. | [ ] |
| 14 | menjelaskan mengapa logika setara bisa berbeda kedalaman dan timing | AND empat masukan seri 3 tingkat, pohon 2 tingkat; fungsinya sama. | [x] |
| 15 | menjelaskan kapan glitch kombinasional penting | Bila keluaran dipakai sebagai clock, reset asinkron, atau masuk domain lain. Di jalur sinkron cukup stabil sebelum setup. | [ ] |
| 16 | menulis uji habis untuk decoder atau priority encoder kecil | Loop semua masukan, harapan dari definisi, bukan dari salinan RTL. | [ ] |
| 17 | menyatakan invariant one-hot, prioritas, dan comparator | Tepat satu bit; tidak ada bit lebih tinggi yang aktif; tepat satu dari kurang, sama, lebih. | [ ] |
| 18 | menunjukkan PASS-FAIL-PASS untuk satu defect Bab 2 | Contoh: prioritas terbalik, gagal pertama di request=00000011. | [ ] |
| 19 | memeriksa silang RTL dengan model yang strukturnya berbeda | Model memakai daftar, teks biner, dan pangkat dua; RTL memakai case dan geser. | [ ] |
| 20 | menjelaskan perutean field RISC-V tanpa mengeksekusi instruksi | Router hanya memilih lima bit. Arti instruksi belum dinilai. | [ ] |
| 21 | menyebutkan isi HDS ringkas blok kombinasional | Tujuan, batas, fungsi, perilaku ilegal, asumsi timing, keamanan, kewajiban uji, batasan, dan definisi selesai. | [ ] |
| 22 | menilai review AI terhadap kontrak eksplisit | Tiap saran diuji pada tabel kontrak. Penulisan ulang yang mengubah kebijakan kode ilegal ditolak. | [ ] |

Jumlah: 22 pernyataan. Status: OPEN sampai kolom Davina terisi.
