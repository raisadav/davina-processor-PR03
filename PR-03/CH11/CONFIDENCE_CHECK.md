# Confidence check Bab 11: inti single-cycle lengkap

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menyebut arti "lengkap" di bab ini | Mengambil dan menjalankan program sendiri untuk 37 instruksi. Bukan RV32I lengkap. | [x] |
| 2 | menyebut 37 instruksi yang jalan dan tiga yang ditunda | 10 OP, 9 OP-IMM, LUI, AUIPC, JAL, JALR, 6 branch, 5 load, 3 store. Ditunda: FENCE, ECALL, EBREAK. | [x] |
| 3 | menjelaskan mengapa memori instruksi harus dialamati PC | Kalau testbench yang menyuapi instruksi, lompatan yang salah tidak akan terlihat. | [x] |
| 4 | menjelaskan aturan berhenti dan mengapa itu bukan trap | PC, register, dan memori ditahan, status ditampilkan. Tidak ada alamat atau sebab yang disimpan, dan tidak ada penangan. | [x] |
| 5 | menunjukkan LOAD/STORE memakai status deferred Bab 9 tanpa mengubah Bab 9 | status_compose: deferred dihapus bila kelasnya memori dan decode Bab 10 mendukungnya. | [x] |
| 6 | menunjukkan mengapa kode writeback 3 tetap cadangan | Data load masuk lewat mux kedua di commit_compose. | [x] |
| 7 | menurunkan writeback untuk ALU, JAL, LUI, dan LOAD | hasil ALU; PC + 4; immediate; data memori yang sudah diperluas. | [x] |
| 8 | menyebut semua keadaan yang menahan commit | deferred, illegal, akses tidak rata, target tidak rata, kendali internal salah, dan reset. | [x] |
| 9 | menjelaskan mengapa load ke x0 tetap mengakses memori | Akses bisa punya akibat sendiri; hanya hasilnya yang dibuang. | [ ] |
| 10 | membandingkan jejak acuan dan RTL di beda pertama | Cari baris dan field pertama yang berbeda, lalu telusuri ke hulu. | [x] |
| 11 | menyisipkan cacat, meramalkan tandanya, memperbaiki, dan menguji ulang | Contoh: PC selalu + 4, lalu program C baris 2 next_pc salah. | [x] |
| 12 | menjelaskan mengapa satu siklus tidak berarti clock pendek | Satu siklus harus cukup untuk fetch, decode, register, ALU, memori, dan tulis balik. | [x] |
| 13 | menyebut keputusan Bab 11 yang ditinjau ulang Bab 13 | Satu siklus per instruksi dan memori zero-wait. | [x] |
| 14 | menjelaskan mengapa EduRV-32 tetap berguna nanti | Jejaknya menjadi acuan perilaku untuk inti yang lebih rumit. | [x] |

Catatan 2027-01-01: Davina menjawab soal yang mencakup semua pernyataan ini lewat teks, sesudah diberi resume, dan menyatakan semuanya dikerjakan sendiri. Tanda `[x]` diberikan pemeriksa (AI) pada jawaban yang benar; belum diuji mentor. Jawabannya ada di [JAWABAN_CONFIDENCE_HARI3](../JAWABAN_CONFIDENCE_HARI3.md), disalin apa adanya. Belum dicentang karena jawabannya belum tepat: nomor 9.
