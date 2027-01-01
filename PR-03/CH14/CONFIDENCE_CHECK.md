# Confidence check Bab 14: pipeline lima tahap

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | membedakan latency, initiation interval, throughput, dan CPI | 5 siklus; 1 siklus; 1 per siklus saat penuh; (N + 4) / N. | [x] |
| 2 | menurunkan perlunya register pipa dari tumpang tindih | Masukan tiap tahap berganti setiap siklus, jadi hasilnya harus disimpan. | [x] |
| 3 | menyebut isi tiap batas dan alasannya | IF/ID: PC dan instruksi. ID/EX: operand dan kendali. EX/MEM: hasil dan niat. MEM/WB: data akhir, tujuan, status. | [ ] |
| 4 | membedakan state arsitektur, state pipa, dan catatan commit | register, memori, PC; isi empat batas; laporan per instruksi. | [x] |
| 5 | menjelaskan profil bebas hazard dan mengapa itu bukan pengecualian diam-diam | Ditulis, diperiksa program, dan pelanggarannya ditunjukkan gagal. | [x] |
| 6 | membandingkan jejak pipeline dengan model sekuensial yang sama | Nomor commit ke-i harus sama dengan langkah ke-i model Bab 11. | [x] |
| 7 | memakai model jadwal untuk mencari salah siklus | Pola valid per siklus; contoh M4: 00111 menjadi 00110. | [x] |
| 8 | menemukan divergensi pertama untuk mutan token, valid, atau commit | M9 rd 5 menjadi 9; M4 jadwal; M5 efek tanpa commit. | [x] |
| 9 | membedakan kebutuhan, arsitektur, HDS, blok, RTL, dan bukti | Mengapa dibuat; susunan besarnya; janji perilaku; bagian yang memikulnya; kodenya; catatan hasil uji. | [x] |
| 10 | menjelaskan HDS-PL sebagai bagian dari seluruh HDS | Spesifikasi produk dipecah menjadi keluarga HDS; HDS-PL salah satunya. | [x] |
| 11 | menjelaskan mengapa HDS bukan modul RTL | HDS adalah kewajiban; satu kewajiban bisa dipikul beberapa blok. | [x] |
| 12 | menyebut pemilik identitas, nilai, dan wewenang PL-026 | decode dan pipa; ALU atau MEM; gerbang commit. | [x] |
| 13 | menjelaskan pola satu-ke-banyak, banyak-ke-satu, dan lintas blok | PL-026 dipikul banyak blok; satu register pipa memikul banyak HDS; reset melewati semua blok. | [ ] |
| 14 | membangun ulang PL-026 dari sistem sampai bukti | Program → kebutuhan → arsitektur → HDS-PL-026 → blok → RTL → model dan testbench → mutan tertangkap → bukti: siklus 5, x5 = 17. | [x] |
| 15 | menjelaskan mengapa menutup PL-026 belum menutup IP | Masih ada HDS lain, antarmuka, timing, dan paket rilis. | [x] |
| 16 | menceritakan golden trace ADDI tanpa menyamakan model dengan RTL | Model menghitung 10 + 7 = 17 tanpa tahu ada pipa. | [x] |
| 17 | menyebut yang belum dibuktikan tentang kinerja | Periode clock, area, daya, hazard, dan pemilihan UtilityCore. | [x] |

Catatan 2027-01-01: Davina menjawab soal yang mencakup semua pernyataan ini lewat teks, sesudah diberi resume, dan menyatakan semuanya dikerjakan sendiri. Tanda `[x]` diberikan pemeriksa (AI) pada jawaban yang benar; belum diuji mentor. Jawabannya ada di [JAWABAN_CONFIDENCE_HARI3](../JAWABAN_CONFIDENCE_HARI3.md), disalin apa adanya. Belum dicentang karena jawabannya belum tepat: nomor 3, 13.
