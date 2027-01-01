# Pendahuluan

## Tujuan

Di akhir Hari 2, rangkaian kita sudah bisa berhitung, bercabang, serta membaca dan menulis memori. Yang belum ada adalah satu prosesor utuh: instruksi masih disuapkan oleh pengujinya.

Hari 3 menyelesaikan bagian itu, lalu mengajukan pertanyaan berikutnya: kalau hasilnya sudah benar, bolehkah cara mengerjakannya diubah? Jawabannya dicari dengan membuat prosesor yang sama dalam tiga bentuk.

- Bab 11: satu instruksi selesai dalam satu siklus.
- Bab 12: berhenti sebentar untuk belajar membaca dokumen teknik.
- Bab 13: satu instruksi dipecah menjadi beberapa langkah.
- Bab 14: beberapa instruksi dikerjakan bersamaan, seperti ban berjalan.

## Ringkasan hasil

{{TABEL Ringkasan hasil Hari 3}}
{{RINGKAS}}

Hasil terpenting hari ini: 326 program yang sama dijalankan di ketiga prosesor, dan catatan hasilnya sama untuk seluruh 6.103 instruksi. Yang berbeda hanya waktunya.

Seluruh uji Hari 1 sampai 3 juga diulang dari salinan bersih, di container baru tanpa jaringan, dan semuanya lulus.

## Cara verifikasi

Kebiasaannya masih sama. Harapan ditulis lebih dulu, rangkaian diuji sampai lulus, satu kesalahan sengaja disisipkan dan harus ketahuan, lalu rangkaian asli diuji lagi. Kesalahan yang disisipkan itu disebut *mutan*.

Hari ini ada tiga hal baru:

- Pembandingnya dua. Yang pertama bertanya "apakah hasilnya benar?". Yang kedua bertanya "apakah waktunya benar?".
- Pemeriksaan berhenti pada perbedaan pertama. Kesalahan pertama menunjuk ke sumbernya, sedangkan kesalahan sesudahnya sering hanya akibat.
- Nilai hasil dibandingkan instruksi demi instruksi, bukan hanya isi register di akhir program.

## Alat

{{TABEL Alat yang dipakai}}

| Alat | Versi | Kegunaan |
|---|---|---|
| Icarus Verilog | 14.0 (devel) | simulasi dan uji mutan |
| Verilator | 5.054 | lint dan assertion (SVA) sebagai simulator kedua |
| Yosys | 0.71 | sintesis generik, pemeriksaan latch dan loop |
| GTKWave | 4.0.0 (pre-alpha) | melihat gelombang |
| GNU RISC-V | GCC 16.1.0 | pembanding kata mesin |
| Spike | 1.1.1-dev | pembanding jalannya program |
| Python dan Jupyter | 3.12.3 dan 4.6.7 | model acuan dan notebook |

Label "sec" pada GTKWave berarti satuan waktu simulasi, bukan detik. Angka di gelombang ditulis dalam heksadesimal.

# Bab 11: Prosesor Single-Cycle Lengkap

## Hasil uji

{{HASIL 11}}

## Menyambung yang sudah ada

Bab ini hampir tidak menambah kemampuan baru. ALU, register, decoder, PC, dan jalur memori diambil apa adanya dari bab sebelumnya. Yang ditambahkan hanya dua blok kecil di ujungnya.

{{GAMBAR bab11|Prosesor single-cycle; dua kotak oranye adalah bagian baru Bab 11|13}}

Blok pertama menyimpulkan status instruksi: boleh, ditunda, tidak sah, atau alamatnya tidak rata. Blok kedua memegang satu izin. Tanpa izin itu, register, memori, dan PC tidak berubah sama sekali.

{{KODE CH11/rtl/edurv32_commit_compose.sv|assign accept_o|assign rf_we_o|Satu keputusan yang menentukan semua perubahan}}

"Lengkap" di sini berarti prosesor mengambil dan menjalankan programnya sendiri. Dari 40 instruksi dasar RV32I, 37 dijalankan. Tiga sisanya (FENCE, ECALL, dan EBREAK) dikenali, tetapi ditunda.

## Tiga program percobaan

{{TABEL Program A, B, dan C}}

| Program | Yang dicoba | Hasil |
|---|---|---|
| A | lima instruksi hitung yang saling bergantung | 5, 7, 12, 7, lalu 0 |
| B | simpan 11223344 ke memori, baca lagi per byte, per dua byte, dan utuh | 44, 11, 1122, lalu 11223344 |
| C | menghitung mundur dari 3, lalu melompat | loop berjalan tiga kali; satu instruksi memang dilewati |

{{GAMBAR 11_program|GTKWave: program A, satu instruksi selesai di setiap siklus|15.5}}

Program A menyimpan jebakan kecil. Hasil terakhirnya nol, padahal register yang belum pernah ditulis juga bisa bernilai nol. Kalau yang dilihat hanya isi akhir, prosesor yang tidak melakukan apa-apa pun tampak benar. Karena itu setiap langkahnya ikut diperiksa.

## Ketika instruksi tidak bisa dijalankan

Prosesor ini memilih berhenti di tempat. PC tidak maju, register dan memori tidak berubah, dan statusnya ditampilkan.

{{GAMBAR 11_berhenti|GTKWave: EBREAK di alamat 14 ditandai ditunda dan PC tetap di sana|15.5}}

Ini belum bisa disebut *trap*. Trap mencatat alamat dan penyebabnya, lalu pindah ke program penangan. Di sini tidak ada yang dicatat dan tidak ada yang melanjutkan. Trap baru dibahas di Bab 25.

## Masalah lama yang ditutup

Laporan Hari 2 mencatat satu batasan: selama reset, instruksi di alamat 0 belum ditahan. Di Bab 11 akibatnya terlihat jelas. Tanpa penahan, x1 sudah berubah menjadi 5 ketika reset masih aktif. Sekarang izin ikut melihat reset, sehingga tidak ada yang berubah sebelum waktunya.

## Kesalahan yang tertangkap

{{TABEL Mutan prosesor single-cycle dan tanda pertamanya (RTL11-005)}}
{{MUTAN3 11 RTL11-005}}

Mutan M7 mengulang pelajaran dari Bab 9. Store tidak punya register tujuan, tetapi posisi bitnya tetap berisi angka. Bila angkanya kebetulan nol, kesalahannya tidak kelihatan. Program uji perlu memakai angka selain nol.

## Coverage

{{TABEL Coverage regresi rilis Bab 11, 9.298 instruksi}}
{{COV3 11 MP11-CORE}}

Kolom *paling sedikit* adalah jumlah kemunculan untuk keadaan yang paling jarang. Tidak ada yang nol.

# Bab 12: Membaca Dokumen Teknik

Bab ini tidak menambah rangkaian. Yang dilatih adalah hal yang sering terlewat: dari sekian banyak dokumen, mana yang menentukan dan mana yang hanya melaporkan?

## Lima lapis dokumen

{{TABEL Peran setiap dokumen}}

| Lapis | Yang dijawab | Contoh di proyek ini |
|---|---|---|
| Aturan luar | Apa yang wajib diikuti? | manual RISC-V |
| Keputusan proyek | Apa yang kita putuskan? | spesifikasi HDS dan catatan keputusan |
| Model acuan | Hasil apa yang seharusnya muncul? | model Python |
| Implementasi | Bagaimana dibuat? | RTL |
| Bukti | Apa yang benar-benar terjadi? | log, gelombang, coverage |

Dua puluh berkas dikumpulkan dan digolongkan dari isinya, bukan dari namanya. Enam belas di antaranya ternyata tidak menyebut revisi. Berkas seperti itu tidak boleh dianggap yang terbaru; statusnya ditulis "tidak diketahui".

## Ketika dua dokumen berbeda pendapat

Latihannya memakai empat kutipan tentang satu hal: kapan store pertama boleh menulis memori di pipeline. Tiga menunjuk ke tahap WB, yaitu siklus 5. Satu, harapan ujinya, menulis siklus 4.

Godaannya adalah mengubah RTL supaya ujinya lulus. Yang benar, dilihat dulu siapa yang berwenang. Dalam kasus ini yang keliru adalah harapan ujinya, jadi hanya dokumen itu yang diperbaiki.

Ada juga pertentangan yang tidak ada hubungannya dengan salah tulis. Datasheet SRAM dari IHP mengatakan data keluar sesudah tepi clock. Prosesor kita menganggap data datang di siklus yang sama. Keduanya benar menurut anggapannya sendiri, tetapi tidak bisa langsung disambungkan. Lebih baik diketahui sekarang daripada nanti.

## Dari kalimat menjadi gelombang

Satu kalimat spesifikasi berbunyi: store tidak boleh menulis sebelum batas commit. Dari kalimat itu, tujuh siklus diramalkan lebih dulu dan ramalannya dikunci. Baru sesudah itu simulasi dijalankan.

{{GAMBAR 14_store|GTKWave: store baru menulis di siklus 6, tepat saat ia commit|15.5}}

Dari 7 siklus dan 6 sinyal, tidak ada satu pun yang meleset.

## Challenge: sejauh mana bukti boleh bicara

Inilah satu-satunya *challenge* di Bab 0 sampai 18. Setiap bukti diberi satu klaim yang didukungnya dan satu yang tidak.

{{TABEL Evidence Boundary Challenge (SYS12-002)}}

| Bukti | Boleh dikatakan | Tidak boleh dikatakan |
|---|---|---|
| Log uji pipeline | program di log itu cocok dengan dua model | pipeline benar untuk semua program |
| Coverage Bab 11 | ke-37 instruksi pernah dijalankan | semua kombinasinya sudah diuji |
| Gelombang store | di program ini store menulis di siklus 6 | store selalu benar |
| Statistik sintesis | RTL bisa disintesis, tanpa latch | luas, daya, atau kecepatan chip |
| Perbandingan dengan Spike | model acuan cocok dengan Spike pada program itu | lulus uji kepatuhan RISC-V |
| Tabel CPI | dengan angka asumsi, urutannya bisa terbalik | multi-cycle lebih cepat |

## Mencari jalan dari kebutuhan sampai bukti

Satu perilaku ditelusuri dari ujung ke ujung: instruksi yang ditolak tidak boleh meninggalkan jejak. Dari kebutuhan, jalannya lewat keputusan proyek, spesifikasi, model, RTL, sampai log uji.

Ada tiga tempat jalannya putus, dan itu sengaja ditampilkan: keputusan rilis belum diambil pembimbing, trap belum dibuat, dan bukti fisik belum ada.

# Bab 13: Prosesor Multi-Cycle

## Hasil uji

{{HASIL 13}}

## Dipecah menjadi beberapa langkah

Di Bab 11, semua pekerjaan dijejalkan ke dalam satu siklus. Siklus itu harus cukup panjang untuk instruksi yang paling lama. Bab 13 membaginya menjadi langkah-langkah yang lebih pendek.

{{GAMBAR bab13|Urutan langkah; semua perubahan hanya terjadi di COMMIT|14}}

{{TABEL Jumlah siklus setiap jenis instruksi}}

| Jenis | Langkah | Siklus |
|---|---|---|
| Hitungan, branch, jump | FETCH, DECODE, EXECUTE, COMMIT | 4 |
| Load dan store | ditambah MEMORY | 5 |
| Yang sudah pasti ditolak | FETCH, DECODE, COMMIT | 3 |

Karena langkahnya terpisah, hasil setengah jadi harus disimpan dulu. Untuk itu ada beberapa register sementara. Isinya seperti catatan di kertas buram: dipakai selama bekerja, tetapi tidak pernah menjadi hasil resmi.

{{GAMBAR bab13b|Register sementara di antara langkah|16}}

{{GAMBAR 13_fase|GTKWave: dua ADDI; register baru ditulis ketika langkahnya COMMIT|15.5}}

## Menunggu sampai yakin

Alamat store sudah diketahui di langkah MEMORY. Jadi, mengapa tidak langsung ditulis? Karena di sana belum pasti apakah instruksinya diterima. Semua perubahan ditahan sampai COMMIT, tempat statusnya sudah final.

{{GAMBAR 13_store|GTKWave: alamat 40 sudah siap di MEMORY, tetapi penulisan menunggu COMMIT|15.5}}

Mutan M3 menulis lebih awal, di MEMORY. Isi memori akhirnya tetap benar, sehingga pemeriksaan hasil saja tidak akan menemukannya. Yang menangkapnya adalah pemeriksa waktu. Di sinilah pembanding kedua terasa gunanya.

## Menghitung siklus

CPI adalah jumlah siklus rata-rata per instruksi. Contohnya, bila 30% instruksi adalah load atau store dan tidak ada yang ditolak:

0,7 x 4 + 0,3 x 5 = 4,3 siklus per instruksi.

Pada regresi rilis, 9.298 instruksi memakan 38.357 siklus, jadi CPI-nya 4,13. Nilainya lebih kecil dari contoh di atas karena campuran instruksinya berbeda. Jadwal setiap instruksi cocok dengan model.

Apakah ini berarti multi-cycle empat kali lebih lambat? Belum tentu. Siklusnya lebih banyak, tetapi masing-masing bisa lebih pendek. Panjang siklus belum pernah diukur di proyek ini, jadi pertanyaan itu dibiarkan terbuka.

## Ketika contoh di buku tidak sejalan dengan aturannya

Contoh kode di buku membiarkan langkah yang tidak dikenal langsung menuju COMMIT. Spesifikasinya meminta kejadian seperti itu dilaporkan. Keduanya dicoba. Versi contoh ternyata commit tanpa peringatan, jadi yang dipakai adalah aturan spesifikasinya.

## Kesalahan yang tertangkap

{{TABEL Mutan prosesor multi-cycle dan tanda pertamanya (RTL13-005)}}
{{MUTAN3 13 RTL13-005}}

Ada satu ramalan yang meleset. Mutan M2 diperkirakan ketahuan pada instruksi pertama, ternyata baru pada instruksi kedua. Pada instruksi pertama, yang ditulis terlalu dini adalah nol, ke register yang memang masih nol. Kesalahannya sudah terjadi, hanya belum terlihat.

## Coverage

{{TABEL Coverage langkah multi-cycle, 9.298 instruksi}}
{{COV3 13 RTL13-RILIS}}

# Bab 14: Pipeline Lima Tahap

## Hasil uji

{{HASIL 14}}

## Seperti ban berjalan

Multi-cycle punya kelemahan yang mudah dilihat: saat satu instruksi dihitung, bagian lain menganggur. Pipeline memakai bagian yang menganggur itu untuk instruksi berikutnya.

{{GAMBAR bab14|Lima tahap dengan register pipa di antaranya|16}}

Setiap instruksi tetap butuh lima siklus. Yang berubah adalah jaraknya. Begitu pipa penuh, satu instruksi selesai di setiap siklus. Untuk N instruksi dibutuhkan N + 4 siklus.

{{TABEL Siklus menurut jumlah instruksi (NB14-001)}}
{{CSV chapter14/NB14-001_ruang_waktu.csv 4}}

## Hasil dan alamat pulangnya

Nomor register tujuan sudah diketahui di tahap kedua. Hasilnya baru ada sesudah tahap ketiga, dan baru ditulis di tahap kelima. Selama menunggu, tahap-tahap depan sudah mengerjakan instruksi lain.

Jadi nomor tujuan harus ikut berjalan bersama hasilnya, seperti label pada paket. Kalau labelnya tertukar, isi paketnya benar, tetapi sampainya ke rumah yang salah.

Buku memakai hal ini sebagai contoh utama (HDS-PL-026). Instruksinya `addi x5, x2, 7` dengan x2 = 10. Hasilnya harus 17 dan harus masuk ke x5.

{{TABEL Perjalanan tiga instruksi, diambil dari RTL (HDS14-001)}}
{{PIPA chapter14/HDS14-001_pipa.csv}}

{{GAMBAR 14_golden|GTKWave: di siklus kelima, 11 heksadesimal (17) masuk ke x5|15.5}}

Lalu labelnya sengaja ditukar. Nilai 17 tetap benar, tetapi tujuannya berubah menjadi x12. ALU tidak salah sama sekali. Kalau yang diperiksa hanya hasil hitungan, kesalahan ini akan lolos.

Saat mencobanya, ada satu ketidakcocokan kecil di buku. Buku menyebut nomor yang salah diambil dari tahap EX, tetapi angka yang dipakainya milik tahap ID. Keduanya diuji: yang satu memberi x9, yang lain x12. Kesimpulan buku tetap berlaku.

## Slot kosong harus diam

Di awal dan akhir program ada tahap yang belum atau sudah tidak berisi. Kawatnya tetap membawa angka, tetapi angka itu tidak berarti apa-apa. Setiap tahap punya satu bit *valid* yang menandainya.

{{KODE CH14/rtl/edurv32_pl_commit_gate.sv|assign retire_o|assign mem_we_o|Gerbang commit: tanpa valid dan status yang baik, tidak ada yang berubah}}

## Yang belum bisa dilakukan

Pipeline ini hanya benar untuk program yang instruksinya tidak saling menunggu. Batas itu tidak disembunyikan; programnya dijalankan dan kegagalannya diperlihatkan.

{{TABEL Program yang sengaja melanggar batas (ISA14-004, ISA14-005); awalan 0x berarti heksadesimal}}

| Yang terjadi | Seharusnya | Hasil pipeline | Diselesaikan di |
|---|---|---|---|
| hasil dipakai oleh 1 sampai 3 instruksi sesudahnya | 18 | 2000, karena memakai nilai lama | Bab 15 |
| hasil dipakai oleh instruksi keempat sesudahnya | 18 | 18, aman | tidak perlu |
| load, lalu hasilnya langsung dipakai | 0x80FF8002 | 0x00000606 | Bab 15 |
| store, lalu load tepat sesudahnya | 0x101 | 0, karena berebut jalur memori | Bab 15 |
| branch diambil | lanjut di alamat 0x10 | instruksi di alamat 0x4 ikut selesai | Bab 16 |

Sebelum simulasi, sebuah pemeriksa menolak program seperti ini dan menyebut bab mana yang akan menanganinya. Menyelipkan instruksi kosong supaya lulus memang mudah, tetapi hanya akan menutupi masalahnya.

## Kesalahan yang tertangkap

{{TABEL Mutan pipeline dan tanda pertamanya (RTL14-005)}}
{{MUTAN3 14 RTL14-005}}

## Coverage

{{TABEL Coverage pipeline, 6.552 instruksi dalam 9.928 siklus}}
{{COV3 14 RTL14-RILIS}}

Reset mendadak juga dicoba ketika pipa berisi satu sampai lima instruksi. Semuanya langsung dibatalkan.

# Tiga Prosesor, Satu Hasil

Gate Hari 3 meminta satu hal: bedakan ketiganya dengan membandingkan akibat yang sama. Perbandingannya paling mudah dilihat dengan tiga instruksi hitung.

{{GAMBAR tiga_inti|Tiga instruksi yang sama; oranye adalah saat hasilnya menjadi resmi|15.5}}

Gambar itu menghitung siklus, bukan waktu. Lebar satu kotak tidak berarti sama panjang untuk ketiganya.

{{TABEL 5.175 instruksi yang sama di tiga prosesor}}

| | Single-cycle | Multi-cycle | Pipeline |
|---|---|---|---|
| Jumlah siklus | 5.175 | 22.231 | 6.151 |
| Siklus per instruksi | 1,00 | 4,30 | 1,19 |
| Instruksi yang dikerjakan bersamaan | 1 | 1 | sampai 5 |
| Kapan hasilnya resmi | akhir siklus itu | langkah COMMIT | tahap WB |
| Yang harus dijaga | satu izin | nilai sementara | pasangan nilai dan pemiliknya |
| Batasnya | siklus harus sangat panjang | siklusnya banyak | belum menangani ketergantungan |

Register, memori, PC, dan statusnya sama di ketiganya, instruksi demi instruksi. Pembandingnya juga diuji: dua nilai sengaja dirusak, dan yang dilaporkan tepat yang pertama.

Pipeline tidak mencapai 1,00 karena setiap program membayar empat siklus untuk mengosongkan pipa. Programnya pendek, sehingga biaya itu terasa.

# Penutup

## Kesimpulan

- Prosesor sekarang utuh. Ia mengambil, menjalankan, dan menolak instruksi tanpa dibantu pengujinya.
- Cara mengerjakan boleh berubah, asalkan hasil resminya tetap sama. Hal itu ditunjukkan dengan program yang sama di tiga prosesor.
- Hasil yang benar belum tentu datang pada waktu yang benar. Beberapa kesalahan hanya terlihat oleh pemeriksa waktu.
- Di pipeline, menjaga pemilik sebuah nilai sama pentingnya dengan menghitung nilainya.
- Membaca dokumen juga pekerjaan teknik. Dua ketidakcocokan di buku, dan satu antara datasheet SRAM dan prosesor kita, ditemukan hanya dengan membandingkan sumber.

## Batas klaim

Yang terbukti adalah perilaku fungsional pada program yang tercatat, model acuan yang cocok dengan GNU dan Spike pada 26 program, dan sintesis generik tanpa latch atau loop.

Yang tidak diklaim: RV32I lengkap, RV32IMAC, trap, pipeline yang menangani hazard, bus, FPGA, kecepatan, daya, luas, ASIC, atau GDSII. Memori masih dianggap menjawab di siklus yang sama.

## Penggunaan AI

RTL, testbench, model, notebook, jawaban latihan, dan naskah laporan ini dibuat dengan bantuan AI (Claude) berdasarkan WBS dan buku. Model dan RTL berasal dari pihak yang sama, jadi keduanya bisa saja salah dengan cara yang sama. Risiko itu dikurangi dengan mutan, simulator kedua, GNU, dan Spike, tetapi tidak hilang.

Hasil uji di laporan ini menunjukkan kelengkapan pekerjaan, bukan ukuran penguasaan materi. Lembar prediksi, confidence check, dan demonstrasi tanpa AI untuk Hari 3 dikerjakan terpisah dan belum diisi saat laporan ini dibuat.

# Lampiran A: Daftar Kesalahan yang Disisipkan {.lampiran}

Setiap baris adalah satu mutan. Semuanya ketahuan: versi yang salah gagal, lalu versi asli lulus lagi.

{{TABEL Seluruh mutan Hari 3}}
{{SEMUAMUTAN}}

# Lampiran B: Letak Bukti {.lampiran}

{{TABEL Berkas bukti di folder PR-03}}

| Isi | Lokasi |
|---|---|
| Status setiap tugas asli di buku | `final/MATRIKS_TUGAS.md` |
| Gate Hari 3 dan readiness gate tiap bab | `final/GATE_HARI3.md`, `final/READINESS_GATES.md` |
| Jawaban lengkap tiap bab | `CH11` sampai `CH14`, berkas `JAWABAN.md` |
| Pembelaan, dokumen asing, dan dasar dokumentasi Bab 12 | `CH12` |
| Spesifikasi blok dan keputusan desain | `requirements/HDS.md`, `requirements/DECISION_RECORD.md` |
| Perbandingan tiga prosesor | `evidence/hari3` |
| Log, vektor, dan gelombang tiap latihan | `evidence/chapter11` sampai `chapter14` |
| Uji ulang dari salinan bersih | `evidence/REPRODUKSI_HARI3.log` |
| Cara menjalankan ulang semua uji | `README.md` |
