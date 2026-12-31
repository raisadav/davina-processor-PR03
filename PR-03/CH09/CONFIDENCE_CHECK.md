# Confidence check Bab 09: unit kontrol dan eksekusi RV32I

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | membedakan opcode, kode ALU, dan kode selector | Opcode: field ISA 7 bit. Kode ALU: peta proyek Bab 4. Selector: peta proyek Bab 8. | [x] |
| 2 | menjelaskan beda legalitas ISA dan dukungan implementasi | LOAD sah menurut ISA, tetapi belum bisa dijalankan di Bab 9. | [x] |
| 3 | menggolongkan instruksi: supported, deferred, illegal | 7 kelas supported, 4 kelas deferred, sisanya illegal. Tepat satu status. | [x] |
| 4 | menurunkan rute tujuh kelas | Lihat tabel kontrol di JAWABAN.md, lalu coba tulis ulang tanpa melihat. | [ ] |
| 5 | menjelaskan mengapa LOAD/STORE deferred, bukan illegal | Pengkodeannya benar. Menyebutnya ilegal akan menyalahkan program yang sah. | [x] |
| 6 | menjaga peta kode ALU Bab 4 | Kode diteruskan dari decode Bab 6, tidak dinomori ulang; mutan M9 membuktikan ujinya peka. | [ ] |
| 7 | menjaga peta jenis immediate Bab 6 | I 0, S 1, B 2, U 3, J 4. | [x] |
| 8 | menjaga kode selector Bab 8 | Diperiksa langsung di tb_control_unit. | [ ] |
| 9 | menjelaskan rf_we sebagai keputusan commit | Bit [11:7] selalu berisi sesuatu. Pada BRANCH bit itu immediate, jadi izin tulis harus dari kelas. | [x] |
| 10 | menurunkan oracle kontrol terpisah dari RTL | Oracle berupa tabel per kelas; RTL berupa case. Keduanya dibandingkan habis. | [ ] |
| 11 | membuat logika kontrol yang pasti | Semua keluaran diberi nilai bawaan aman; tidak ada latch. | [ ] |
| 12 | menggabungkan legalitas dari beberapa blok | illegal = decode aritmetika, funct3 JALR/branch, selector, ALU, alur. | [ ] |
| 13 | memeriksa kata kontrol dan perubahan state | RTL9-001 untuk kata kontrol; RTL9-005 untuk register dan PC. | [ ] |
| 14 | menguji OP, JALR, dan BRANCH yang cacat | funct7 salah, JALR funct3 bukan 0, BRANCH funct3 010/011. | [ ] |
| 15 | memasang dan mendeteksi defect kontrol | Sembilan mutan Tabel 9.10, semuanya gagal di RTL9-005. | [ ] |
| 16 | menjelaskan tambahan waktu akibat decode kontrol | Selector baru sah setelah decode selesai, jadi jalurnya bertambah di depan mux. | [ ] |
| 17 | meninjau kontrol buatan AI terhadap fakta proyek | Tolak satu modul CPU raksasa; bandingkan field demi field dengan tabel. | [ ] |
| 18 | menyatakan apa yang dibuktikan Bab 9 dan yang tidak | Eksekusi non-memori terbukti di simulasi. Bukan RV32I lengkap, bukan trap, bukan timing. | [ ] |

Catatan 2026-12-31: tanda `[x]` adalah pernyataan diri Davina, belum diuji mentor. Dinyatakan masih ragu: nomor 4, 6. Nomor lain belum dinilai.
