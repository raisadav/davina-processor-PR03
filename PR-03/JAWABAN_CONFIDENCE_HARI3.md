# Jawaban confidence check Davina, Hari 3

Ke-25 soal ini mencakup 45 pernyataan confidence check Bab 11, 13, dan 14. Bab 12 tidak punya confidence check.

Davina menjawab lewat teks pada 1 Januari 2027, sesudah diberi resume tiap bab, dan menyatakan semuanya dikerjakan sendiri. Jawaban disalin apa adanya; yang belum tepat tidak diperbaiki.

Soal, resume, dan pemeriksaannya dibuat dengan bantuan AI. Hasilnya belum diuji mentor.

| Bab | Soal benar | Benar sebagian | Pernyataan yang dicentang |
|---|---|---|---|
| 11 | 7 dari 8 | 1 | 13 dari 14 |
| 13 | 6 dari 9 | 3 | 10 dari 14 |
| 14 | 6 dari 8 | 2 | 15 dari 17 |
| Jumlah | 19 dari 25 | 6 | 38 dari 45 |

## Bab 11: single-cycle

**1. Temanmu berkata, "Prosesor ini lengkap, jadi semua RV32I jalan." Apa yang keliru? Sebutkan kelompok instruksi yang jalan dan tiga yang belum.**

Menurut saya, yang keliru adalah menganggap semua instruksi RV32I sudah bisa dijalankan hanya karena prosesornya disebut lengkap. Prosesor ini baru mendukung 37 instruksi, yaitu OP, OP-IMM, LUI, AUIPC, JAL, JALR, branch, load, dan store. Sedangkan FENCE, ECALL, dan EBREAK masih ditunda.

*Hasil: benar.*

**2. Sebuah uji menyuapi instruksi berurutan tanpa melihat PC. Apakah lompatan yang salah akan ketahuan? Mengapa?**

Tidak ketahuan, karena pengujian hanya memasukkan instruksi secara berurutan tanpa memperhatikan PC. Padahal PC digunakan untuk menentukan instruksi berikutnya. Jadi, kalau terjadi kesalahan lompatan, pengujian tersebut bisa saja tidak menyadarinya.

*Hasil: benar.*

**3. `lw x6, 2(x5)` dengan x5 = 0x300. Apa yang terjadi pada x6, memori, dan PC? Mengapa ini bukan trap? Sebutkan keadaan lain yang menahan commit.**

x6 tidak berubah, memori juga tidak berubah, dan PC tetap pada alamat instruksi saat ini. Hal ini karena alamat 0x302 tidak rata untuk pembacaan word. Ini bukan trap karena prosesor hanya menahan commit dan tidak menjalankan penanganan kesalahan. Keadaan lain yang menahan commit adalah instruksi illegal, deferred, target tidak rata, kesalahan kendali internal, dan reset.

*Hasil: benar.*

**4. Decoder Bab 9 menyebut `lw` deferred. Mengapa di Bab 11 bisa jalan? Lewat mana datanya masuk ke rd?**

Karena di Bab 11 ada blok `status_compose` yang menggabungkan hasil dari beberapa decoder. Jadi, walaupun decoder Bab 9 menyebut `lw` deferred, decoder memori Bab 10 mengenalinya sehingga instruksi tersebut bisa dijalankan. Data hasil pembacaan memori masuk ke rd melalui mux kedua.

*Hasil: benar.*

**5. Apa isi rd untuk `sub`, `jal` di PC 0x140, `lui x7, 0x12345`, dan `lb` yang membaca byte 0x90?**

* `sub`: rd berisi hasil pengurangan rs1 dengan rs2.
* `jal` di PC 0x140: rd berisi 0x144 karena berasal dari PC + 4.
* `lui x7, 0x12345`: rd berisi 0x12345000.
* `lb` membaca byte 0x90: rd berisi 0xFFFFFF90 karena bit tandanya diperluas.

*Hasil: benar.*

**6. `lbu x0, 0(x5)`: hasilnya dibuang. Mengapa memori tetap dibaca?**

Walaupun tujuan hasilnya adalah x0, memori tetap dibaca karena instruksi `lbu` memang melakukan pembacaan data. Hasilnya saja yang tidak disimpan karena register x0 selalu bernilai nol.

*Hasil: sebagian.* *Alasannya belum disebut: pembacaan memori bisa punya akibat sendiri, jadi tidak boleh dilewati.*

**7. PC dirusak sehingga selalu + 4. Programnya `addi x5, x0, 1` di PC 0, lalu `jal x1, .+12` di PC 4. Baris dan kolom jejak mana yang pertama salah? Apa langkahmu sesudah itu?**

Kesalahan pertama ada pada baris kedua, yaitu instruksi `jal x1, .+12`, di bagian PC berikutnya. Seharusnya PC berubah menjadi 0x10, tetapi karena selalu bertambah 4, PC menjadi 0x08. Setelah menemukan kesalahan, saya akan memeriksa bagian RTL yang mengatur pemilihan PC, memperbaikinya, lalu melakukan pengujian ulang.

*Hasil: benar.*

**8. Mengapa satu siklus per instruksi belum tentu cepat? Apa yang diubah Bab 13, dan mengapa prosesor Bab 11 tetap berguna?**

Satu siklus per instruksi belum tentu cepat karena semua proses harus selesai dalam satu siklus clock. Bab 13 mengubahnya menjadi multi-cycle, yaitu satu instruksi dikerjakan dalam beberapa siklus. Prosesor Bab 11 tetap berguna sebagai pembanding untuk melihat apakah hasil prosesor Bab 13 sudah benar.

*Hasil: benar.*

## Bab 13: multi-cycle

**9. `add` butuh 1 siklus di Bab 11 dan 4 siklus di Bab 13. Apakah artinya berubah? Bagaimana mencocokkan jejaknya?**

Artinya tidak berubah, hanya waktu pengerjaannya yang berbeda. Di Bab 11 instruksi `add` selesai dalam satu siklus, sedangkan di Bab 13 membutuhkan empat siklus. Untuk membandingkannya, jejak kedua prosesor dilihat berdasarkan urutan commit, bukan nomor siklus.

*Hasil: benar.*

**10. Untuk `sw x6, 4(x5)`, nilai apa saja yang disimpan, dan sampai state mana? Mengapa tempat simpannya bukan register arsitektur?**

Pada instruksi `sw x6, 4(x5)`, nilai yang perlu disimpan adalah instruksi, PC, operand, alamat hasil perhitungan, dan data yang akan disimpan ke memori. Nilai-nilai tersebut harus tetap tersedia sampai dibutuhkan di COMMIT. Register sementara digunakan karena data tersebut hanya diperlukan selama proses instruksi dan bukan bagian dari register yang bisa digunakan langsung oleh program.

*Hasil: sebagian.* *Daftar nilainya benar, tetapi tidak semuanya disimpan sampai COMMIT. x5 cukup sampai EXECUTE; data store (x6) sampai COMMIT.*

**11. Gambar kelima state beserta panah dan syaratnya.**

Urutan state pada multi-cycle adalah FETCH, DECODE, EXECUTE, MEMORY, dan COMMIT. Dari FETCH lanjut ke DECODE. Dari DECODE lanjut ke EXECUTE jika instruksi didukung, tetapi langsung ke COMMIT jika ditolak. Dari EXECUTE lanjut ke MEMORY jika instruksinya load atau store, sedangkan instruksi lain langsung ke COMMIT. Dari MEMORY lanjut ke COMMIT jika memori sudah selesai. Setelah COMMIT, proses kembali ke FETCH.

*Hasil: benar.*

**12. `jal x1, .+6` di PC 0x100. Di EXECUTE targetnya sudah dihitung. Mengapa PC belum boleh pindah? Apa yang terjadi di COMMIT?**

PC belum boleh berubah saat EXECUTE karena target lompatan masih berupa hasil perhitungan sementara. PC baru diperbarui saat COMMIT jika instruksi diterima. Pada contoh ini targetnya adalah 0x106, tetapi alamat tersebut tidak rata untuk instruksi 32-bit. Jadi instruksi ditolak, x1 tidak berubah, dan PC tetap 0x100.

*Hasil: benar.*

**13. Berapa nilai `mem_complete` di inti ini? Kalau nilainya 0, FSM ada di state mana?**

Nilai `mem_complete` adalah 1 karena pada prosesor ini memori selalu selesai dalam satu siklus. Jika nilainya 0, FSM akan tetap berada di state MEMORY sampai proses memori selesai.

*Hasil: benar.*

**14. Register dirusak sehingga ditulis di EXECUTE, tetapi nilainya benar. Model mana yang menemukannya, dan bagaimana memperbaikinya?**

Kesalahan tersebut bisa ditemukan menggunakan model siklus karena model dapat memeriksa kapan register seharusnya ditulis. Walaupun nilainya benar, penulisan di EXECUTE tetap salah karena seharusnya dilakukan di COMMIT. Perbaikannya adalah memindahkan proses penulisan register ke state COMMIT.

*Hasil: benar.*

**15. `b_q` dirusak menjadi 0. Untuk `add x7, x5, x6` dengan x5 = 20 dan x6 = 9, berapa x7 akhirnya? Di state mana kesalahannya pertama terlihat?**

x7 akhirnya berisi 0 karena nilai `b_q` rusak menjadi 0. Padahal seharusnya x7 berisi 29 dari hasil 20 + 9. Kesalahan pertama terlihat saat EXECUTE karena nilai operand yang masuk ke ALU sudah salah.

*Hasil: sebagian.* *Letak kesalahannya benar (EXECUTE). Nilai x7 seharusnya 20, karena 20 + 0 = 20.*

**16. Program berisi 60% ALU dan 40% load/store. Berapa CPI-nya? Apakah itu cukup untuk menyebutnya lebih lambat dari Bab 11?**

CPI = (60% × 4) + (40% × 5) = 2,4 + 2 = 4,4. Menurut saya, angka ini belum cukup untuk menyatakan prosesor lebih lambat dari Bab 11 karena periode clock kedua prosesor belum diketahui.

*Hasil: benar.*

**17. Mengapa ini belum pipeline? Sebutkan satu sumbangannya dan dua hal yang belum terbukti.**

Prosesor ini belum termasuk pipeline karena hanya menjalankan satu instruksi sampai selesai sebelum menjalankan instruksi berikutnya. Salah satu manfaatnya adalah proses pengerjaan instruksi menjadi lebih teratur karena dibagi menjadi beberapa tahap. Hal yang belum terbukti adalah kemampuan menangani hazard serta kinerja dari sisi kecepatan clock, luas area, dan konsumsi daya.

*Hasil: sebagian.* *Alasan belum pipeline benar. Hazard bukan masalah di multi-cycle, karena instruksinya tidak tumpang tindih. Sumbangannya adalah cara menjaga arti tetap sama saat waktunya berubah.*

## Bab 14: pipeline

**18. Program berisi 20 instruksi tanpa jeda. Berapa siklus totalnya, CPI-nya, latency satu instruksi, jarak masuknya, dan throughput saat penuh?**

Total siklusnya adalah 20 + 4 = 24 siklus. CPI = 24 dibagi 20 = 1,2. Latency satu instruksi adalah 5 siklus, jarak masuk antar instruksi 1 siklus, dan throughput saat penuh adalah 1 instruksi per siklus.

*Hasil: benar.*

**19. Mengapa perlu register di antara tahap? Sebutkan isi keempat batas. Lalu golongkan: x5, EX/MEM, dan laporan commit.**

Register di antara tahap diperlukan supaya data dari setiap instruksi tidak tertukar saat berpindah ke tahap berikutnya. Isi keempat batas adalah:

* IF/ID menyimpan PC dan instruksi.
* ID/EX menyimpan operand dan sinyal kendali.
* EX/MEM menyimpan hasil perhitungan dan data yang diperlukan.
* MEM/WB menyimpan data akhir, tujuan register, dan status.

x5 termasuk state arsitektur, EX/MEM termasuk state pipeline, sedangkan laporan commit termasuk catatan commit.

*Hasil: sebagian.* *Tiga batas benar. Isi EX/MEM terlalu umum; seharusnya hasil atau alamat, data store, rd, dan niat tulis.*

**20. `lw x7, 0(x5)` lalu `add x8, x7, x7`. Bolehkah program ini dijalankan di Bab 14? Mengapa batas ini bukan pengecualian diam-diam?**

Program tersebut belum boleh dijalankan di Bab 14 karena instruksi `add` membutuhkan hasil dari instruksi `lw` sebelumnya. Bab 14 belum memiliki penanganan hazard atau forwarding. Batas ini sudah ditentukan dalam spesifikasi, jadi program yang melanggar batas tersebut harus dinyatakan gagal, bukan dianggap sebagai pengecualian.

*Hasil: benar.*

**21. Instruksi pertama adalah `addi x9, x8, 7` dengan x8 = 30. Apa kata model, dan di siklus berapa RTL commit? Mengapa hasil model saja belum membuktikan RTL benar?**

Menurut model, hasilnya adalah x9 = 37 karena x8 bernilai 30 dan ditambah 7. RTL melakukan commit pada siklus ke-5 karena instruksi pertama melewati lima tahap pipeline. Hasil model saja belum membuktikan RTL benar karena tetap harus dilakukan pengujian untuk memastikan hasil RTL sesuai dengan model.

*Hasil: benar.*

**22. (a) Di siklus 3, IF, ID, dan EX seharusnya berisi, tetapi IF ternyata kosong. Model mana yang menemukannya? (b) rd berubah dari 5 menjadi 9, tetapi datanya benar. Apa yang salah: identitas, nilai, atau wewenang?**

(a) Kesalahan tersebut ditemukan oleh model jadwal karena pada siklus 3 seharusnya tahap IF, ID, dan EX sudah berisi instruksi. Namun, ternyata tahap IF kosong.
(b) Yang salah adalah identitas register tujuan. Seharusnya rd menunjuk x5, tetapi berubah menjadi x9. Walaupun datanya benar, hasilnya tetap masuk ke register yang salah.

*Hasil: benar.*

**23. Jelaskan kebutuhan, arsitektur, HDS, blok, RTL, dan bukti, masing-masing satu kalimat. Mengapa HDS bukan modul RTL, dan apa posisi HDS-PL?**

* Kebutuhan adalah alasan mengapa suatu fitur atau sistem perlu dibuat.
* Arsitektur adalah gambaran susunan dan cara kerja bagian-bagian prosesor.
* HDS adalah dokumen yang menjelaskan aturan atau perilaku yang harus dipenuhi perangkat keras.
* Blok adalah bagian yang menjalankan fungsi tertentu dalam prosesor.
* RTL adalah kode yang digunakan untuk menggambarkan cara kerja perangkat keras.
* Bukti adalah hasil pengujian untuk memastikan desain sudah sesuai dengan spesifikasi.

HDS bukan modul RTL karena HDS hanya menjelaskan aturan yang harus dipenuhi, sedangkan RTL berisi rancangan cara kerjanya. HDS-PL merupakan salah satu kelompok dokumen HDS yang membahas aturan pada pipeline.

*Hasil: benar.*

**24. Untuk HDS-PL-026, siapa pemilik identitas, nilai, dan wewenang? Beri satu contoh untuk tiap pola hubungan.**

Pada HDS-PL-026, identitas dipegang oleh bagian decode dan register pipeline karena harus memastikan rd dan data berasal dari instruksi yang sama. Nilai dihasilkan oleh ALU atau MEM, sedangkan wewenang untuk menulis dipegang oleh bagian commit.
Contohnya, satu HDS bisa dipenuhi oleh beberapa blok, satu blok bisa menjalankan beberapa HDS, dan ada aturan seperti reset yang berlaku untuk banyak blok sekaligus.

*Hasil: sebagian.* *Ketiga pemiliknya benar. Contoh pola hubungannya baru satu yang konkret, yaitu reset.*

**25. Ceritakan HDS-PL-026 dari kebutuhan sampai bukti. Mengapa lulusnya belum berarti prosesor siap dirilis? Sebutkan dua hal tentang kinerja yang belum terbukti.**

HDS-PL-026 dimulai dari kebutuhan agar data yang ditulis ke register tidak tertukar dengan instruksi lain. Kemudian kebutuhan tersebut dibuat dalam rancangan arsitektur pipeline dan dijelaskan dalam HDS sebagai aturan bahwa rd dan datanya harus berasal dari instruksi yang sama. Aturan tersebut dijalankan oleh beberapa blok, seperti decode, register pipeline, ALU atau MEM, dan commit. Setelah itu, rancangan dibuat dalam RTL dan diuji untuk melihat apakah hasilnya sudah sesuai dengan HDS.
Walaupun pengujian berhasil, bukan berarti prosesor sudah siap dirilis karena masih ada beberapa hal yang belum dibuktikan. Contohnya adalah kecepatan clock maksimum yang bisa dicapai, luas area perangkat keras, dan konsumsi daya. Selain itu, kemampuan menangani hazard juga masih perlu dikembangkan.

*Hasil: benar.*
