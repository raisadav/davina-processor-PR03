# Jawaban Bab 12: membaca dokumen teknik (PR-D3.12)

Bab ini tidak menambah hardware. Yang diuji: apakah kita tahu dokumen mana yang menentukan, mana yang hanya melaporkan, dan apa yang belum kita ketahui.

| Item | Status | Bukti |
|---|---|---|
| NB12-001 sampai 004 | DONE | [notebook](notebook/NB_CH12.ipynb), CSV di [evidence/chapter12](../evidence/chapter12/) |
| DOC12-001 sampai 005 | DONE | bagian di bawah |
| SYS12-001 | DONE | [SYS12-001.log](../evidence/chapter12/SYS12-001.log), [ramalan](../evidence/chapter12/SYS12-001_ramalan.csv), [teramati](../evidence/chapter12/SYS12-001_teramati.csv) |
| SYS12-002 Evidence Boundary **Challenge** | DONE | bagian di bawah |
| SYS12-003 | DONE | [SYS12-003.log](../evidence/chapter12/SYS12-003.log) |
| SYS12-004 | tertulis DONE, pembelaan lisan OPEN | [PEMBELAAN](PEMBELAAN.md) |
| SYS12-005 | DONE, tinjauan manusia OPEN | [DOKUMEN_ASING](DOKUMEN_ASING.md), [SYS12-005.log](../evidence/chapter12/SYS12-005.log) |
| Lab: Unknown Document Set, First Contradiction, Requirement to Waveform, Evidence Without Labels | DONE | bagian di bawah |
| Mini-project Processor Documentation Baseline | DONE | [BASELINE_DOKUMENTASI](BASELINE_DOKUMENTASI.md) |
| Confidence check | tidak ada di Bab 12 | gate bab di [READINESS_GATES](../final/READINESS_GATES.md) |

**Batas kejujuran.** Paket dokumennya disusun dari proyek sendiri, dan jawabannya ditulis dengan bantuan AI. Jadi lab ini memperlihatkan caranya, bukan membuktikan Davina sudah bisa. Pembuktiannya memakai paket baru dari pembimbing.

## Lima lapis

| Lapis | Pertanyaannya | Contoh di proyek ini |
|---|---|---|
| 1 normatif | aturan luar apa yang mengikat? | manual RISC-V |
| 2 proyek | apa yang diputuskan proyek? | HDS, ADR |
| 3 model acuan | perilaku apa yang harus muncul? | `arsitektur.py` |
| 4 implementasi | bagaimana dibuat? | RTL |
| 5 bukti | apa yang teramati? | log, gelombang, coverage |

Lapis bukan urutan pintar atau rumit. RTL bisa ribuan baris dan tetap salah terhadap satu kalimat HDS.

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB12-001 | penerimaan terkendali | inventaris dokumen | Python | `paket_masukan/`, 20 berkas | daftar, ukur, hash, tandai unknown | ID unik; tidak ada yang dianggap terbaru | document_inventory.csv, NB12-001_checksum.sha256 |
| NB12-002 | lima lapis | golongkan minimal 12 | Python | 20 berkas | baca ciri isi, beri alasan dan keyakinan | golongan menurut peran, bukan nama berkas | NB12-002_lapis.csv |
| NB12-003 | keterlacakan sebagai graf | satu fitur, kebutuhan sampai bukti | Python, Graphviz | HDS, RTL, uji | simpul dan sisi bertipe | satu jalur lengkap; celah terlihat | NB12-003_sisi.csv, [graf](diagram/keterlacakan.svg) |
| NB12-004 | konsistensi antardokumen | pencari kontradiksi | Python | HDS, RTL, buku, datasheet | ambil nilai, samakan bentuk, bandingkan | kedua sumber disebut; tidak ada pemenang otomatis | NB12-004_konflik.csv |
| DOC12-001 | mengenali dari isi | kartu dokumen | Markdown | D12 | amati, golongkan, catat ragu | pengamatan terpisah dari dugaan | bagian DOC12-001 |
| DOC12-002 | kebutuhan menjadi HDS | satu kalimat ambigu | Markdown | "reset harus aman" | turunkan kewajiban, catat asumsi | orang lain bisa meramal tanpa RTL | bagian DOC12-002 |
| DOC12-003 | kontrak antarmuka | port memori data | Markdown | HDS, RTL, uji, gelombang | beri sumber tiap sifat | tiap sifat punya asal | bagian DOC12-003 |
| DOC12-004 | kontradiksi pertama | K1 sampai K4 | Markdown | empat kutipan | bandingkan kewenangan | hanya dokumen yang keliru yang berubah | bagian DOC12-004 |
| DOC12-005 | perubahan terkendali | reset PC ke 0x1000 | Markdown, grep | dasar beku | telusuri dampak | tidak ada yang terlewat | bagian DOC12-005 |
| SYS12-001 | kalimat menjadi gelombang | HDS-PL-029 | Icarus | HDS saja, lalu RTL | bekukan ramalan, simulasikan | 7 siklus x 6 sinyal sama | SYS12-001.log |
| SYS12-002 | klaim sebatas bukti | enam artefak | Markdown | log, gelombang, laporan | satu klaim didukung, satu tidak | tidak ada klaim lewat batas | bagian SYS12-002 |
| SYS12-003 | bisa diulang | RTL11-004 | Icarus, Python | sumber dan perintah | folder kosong, bangun ulang | hash jejak sama | SYS12-003.log |
| SYS12-004 | satu cerita dari sepuluh dokumen | pembelaan | Markdown | sepuluh artefak | kebutuhan sampai bukti | tiap klaim punya sumber | PEMBELAAN.md |
| SYS12-005 | pindah ke bahan asing | makro SRAM IHP | Python, Icarus | 9 berkas asing | terima, golongkan, rencanakan | fakta, asumsi, usulan terpisah | DOKUMEN_ASING.md |

Perintah: `python3 CH12/model/dokumen.py paket` dan `python3 CH12/model/sys12.py`.

## Satu kalimat, tiga pertanyaan

| Kalimat sumber | Arsitektur | HDS | Verifikasi |
|---|---|---|---|
| waktu tanggap interrupt harus terbatas | di titik mana interrupt diterima, state apa yang disimpan? | kejadian apa yang memulai, urutan prioritasnya apa, instruksi mana yang selesai dulu? | jejak dan jumlah siklus apa yang membuktikannya? |
| reset harus aman | state mana yang harus dikenal sesudah reset? | sinkron atau asinkron, apa yang ditahan selama reset? | apakah ada commit selama reset? |
| instruksi asing tidak boleh merusak | siapa yang memegang izin akhir? | apa yang terjadi pada PC, register, memori? | kata acak apa yang dicoba, apa tandanya? |

Baris pertama belum bisa dikerjakan. Prosesor ini belum punya interrupt, jadi jawabannya ditunda sampai Bab 25, bukan dikarang.

## Lab: Unknown Document Set

Satu keraguan dan satu cara memeriksa untuk setiap berkas.

| ID | Jenis dan lapis | Asal (hulu) | Pemakai (hilir) | Tiga klaim terbatas | Yang meragukan | Tanda yang diharapkan | Cara memeriksa |
|---|---|---|---|---|---|---|---|
| D01 | rujukan ISA, 1 | RISC-V International | HDS, model | versi 20260120; memuat RV32I; memuat aturan x0 | isinya tidak ikut, hanya alamatnya | dokumen versi itu ada | buka dokumen aslinya |
| D02 | tabel HDS, 2 | ISA, ADR | model, RTL, uji | PC reset 0; yang ditolak menahan PC; load x0 membaca | revisinya tidak tertulis | setiap ID punya uji | [KETERLACAKAN](../requirements/KETERLACAKAN.md) |
| D03 | keputusan, 2 | HDS, temuan uji | RTL | selama reset tidak ada yang diterima; store di WB; profil bebas hazard | persetujuan pembimbing belum ada | RTL mengikuti keputusan | mutan yang disebut di kolom bukti |
| D04 | catatan batasan, 2 | Bab 10 | Bab 11 | memori zero-wait; reset belum menahan; belum ada bus | masih berlaku atau sudah ditutup? | Bab 11 menutup satu butir | ADR-CORE-001 |
| D05 | model Python, 3 | ISA, HDS | testbench | menghitung satu langkah; tidak tahu siklus; menahan saat ditolak | siapa memeriksa modelnya? | sama dengan Spike | ISA11_GNU_SPIKE |
| D06 | model jadwal, 3 | HDS-PL | testbench | satu tahap per siklus; slot kosong tidak commit; berhenti sesudah ditolak | tidak tahu nilai data | N + 4 siklus | NB14-001 |
| D07 | RTL, 4 | HDS-CORE-017 sampai 027 | inti Bab 11, 14 | satu status; memakai reset; sumber ilegal digabung | versi mana yang dipakai uji? | 112 kombinasi lulus | RTL11-001 |
| D08 | RTL, 4 | HDS-PL-025 | pipeline | satu titik izin; x0 ditahan; berhenti dihormati | tidak ada | 1536 kombinasi lulus | RTL14-004 |
| D09 | assertion, 5 | HDS-PL | regresi | slot kosong diam; satu pemakai port; berhenti | hanya berlaku pada stimulus yang dijalankan | PASS di Verilator | RTL14-005_sva |
| D10 | log uji, 5 | RTL, model | gate | bersih lulus; mutan gagal; ada perintahnya | terpotong di 40 baris | kode keluar 0 | jalankan perintahnya |
| D11 | coverage, 5 | uji acak | gate | 37 instruksi muncul; ada branch diambil dan tidak; ada yang ditolak | kombinasi berurutan tidak terhitung | tidak ada nol | bangkitkan ulang |
| D12 | jejak siklus, 5 | simulasi | HDS14-001 | 7 siklus; commit di 5, 6, 7; x5 = 0x11 | dari RTL versi mana? | pola 10000 sampai 00001 | DOC12-001 |
| D13 | statistik sintesis, 5 | RTL | tinjauan | ada flip-flop; sel generik; tidak ada latch | bukan luas chip | tanpa `$_DLATCH_` | jalankan Yosys |
| D14 | daftar uji, 5 | HDS-CTL | regresi | menyebut mutan; menyebut prediksi; menyebut perintah | prediksi ditulis kapan? | mutan gagal sesuai pola | log Bab 9 |
| D15 | banding GNU dan Spike, 5 | program, RTL | gate | kata mesin sama; jalannya sama; 13 program | hanya program yang dijalankan | semua baris PASS | `tools/isa_hari3.py` |
| D16 | catatan rapat, 2 | tidak diketahui | tidak boleh dipakai | pipeline lebih cepat; reset 0x1000 | penulis, tanggal, dasar | tidak ada | tanya penulisnya; klaim pertama tidak punya bukti timing |

**Dugaan yang direvisi.** D14 mula-mula terlihat seperti model acuan karena berupa kode Python. Isinya ternyata daftar uji dan mutan, jadi pindah ke lapis bukti. D15 semula dikira normatif karena menyebut Spike, padahal isinya hasil satu kali perbandingan.

## DOC12-001: kartu dokumen untuk D12

| Field | Isi |
|---|---|
| ID dan judul | D12, tanpa judul; tabel tujuh baris berkolom siklus, tahap, commit |
| Jenis dan lapis | jejak simulasi, lapis 5 bukti |
| Revisi, tanggal, status | tidak tertulis di berkas; SHA-256 dicatat di inventaris |
| Pemilik | tidak tertulis; dugaan: pelaksana uji Bab 14 |
| Cakupan | satu program tiga instruksi, tanpa slot kosong |
| Hulu | RTL pipeline, testbench, program `golden-addi` (dugaan, dari nama program di kolom pertama) |
| Hilir | penjelasan HDS14-001 dan laporan |
| Klaim kunci | commit di siklus 5, 6, 7; x5 menerima 0x11; tidak ada tulis memori |
| Hubungan verifikasi | dibandingkan dengan model arsitektur dan model jadwal |
| Kerahasiaan | tidak tertulis; berasal dari proyek belajar |
| Kesegaran | tidak diketahui dari berkasnya sendiri |
| Pertanyaan terbuka | RTL hash berapa? dijalankan dengan perintah apa? |

*Mengapa lapis bukti.* Berkas ini tidak memuat kata "harus" dan tidak memuat kode. Isinya angka menurut siklus, hasil sebuah kejadian yang sudah berlangsung. Kalau RTL berubah, angka di sini ikut berubah. Dokumen yang menentukan tidak bersifat begitu: RTL yang harus mengikutinya.

*Yang tidak bisa didukungnya.* Jejak ini tidak bisa membuktikan bahwa pipeline benar untuk program lain. Ia juga tidak bisa membuktikan bahwa nilainya benar, karena kolom harapannya tidak ada di sini. Yang bisa dikatakan hanya: pada satu kali jalan ini, inilah yang terjadi.

## DOC12-002: dari kalimat ambigu ke HDS

Kalimat sumber: **"Prosesor harus menangani reset dengan aman."**

Kata *aman* belum bisa diuji. Kebutuhannya: sesudah reset, prosesor mulai dari titik yang dikenal, dan selama reset tidak ada yang berubah diam-diam.

| ID usulan | Kewajiban | Alasan | Cara menguji |
|---|---|---|---|
| RST-1 | selama `rst_ni` = 0, PC harus 0x00000000 tanpa menunggu tepi clock | titik mulai dikenal | lepas clock, aktifkan reset, lihat PC |
| RST-2 | selama `rst_ni` = 0, tidak boleh ada tulis register atau memori | instruksi di alamat 0 sudah terbaca | instruksi tulis di alamat 0 |
| RST-3 | selama `rst_ni` = 0, tidak boleh ada tanda commit | jejak tidak boleh berisi kejadian palsu | pantau `commit_valid_o` |
| RST-4 | instruksi pertama yang commit sesudah reset harus yang di 0x00000000 | tidak ada yang terlewat | bandingkan commit ke-0 |
| RST-5 | isi register umum sesudah reset tidak dijamin, kecuali x0 = 0 | mengikuti ADR register file | program tidak boleh membaca register sebelum menulisnya |

Asumsi terbuka, sengaja tidak diisi:

- Hubungan pelepasan reset dengan tepi clock. Ini soal *recovery* dan *removal*, butuh data timing.
- Berapa lama reset minimal aktif.
- Apakah reset perangkat lain di chip dilepas bersamaan.

RST-1 sampai RST-4 sudah terpenuhi: HDS-CORE-003, ADR-CORE-001, dan uji RTL11-003 serta RTL11-005.

## DOC12-003: kontrak port memori data

| Sifat | Isi | Sumber |
|---|---|---|
| `mem_addr_o` | keluaran inti, 32 bit, dua bit bawah nol | HDS-MEM-007; `edurv32_mem_path.sv` |
| `mem_read_o` | 1 saat load rata diterima | HDS-MEM-020, 022; RTL |
| `mem_write_o` | 1 saat store rata diterima | HDS-MEM-020; HDS-CORE-023 |
| `mem_wdata_o`, `mem_wstrb_o` | data sudah digeser, satu strobe per byte | HDS-MEM-014 sampai 016 |
| `mem_rdata_i` | masukan inti, word utuh | HDS-MEM-024 |
| waktu baca | di siklus yang sama | HDS-MEM-029 |
| waktu tulis | di tepi naik clock | `edurv32_dmem_model.sv`; **tidak ada di HDS** |
| selama reset | baca dan tulis 0 | ADR-CORE-001 |
| alamat tidak rata | tidak ada permintaan | HDS-MEM-020 |
| pemilik byte terpilih | inti, bukan memori | HDS-MEM-008 |
| tanda siap dari memori | tidak ada | inspeksi port |
| alamat di luar memori | **tidak ditentukan** | tidak ditemukan di dokumen mana pun |
| baca dan tulis bersamaan | tidak terjadi, satu instruksi satu akses | HDS-CORE-030; di pipeline, ADR-PL-002 |

Temuan:

1. Waktu tulis hanya terlihat dari model memori testbench. Seharusnya ditulis di HDS.
2. Alamat di luar memori tidak punya aturan. Model testbench mengabaikannya, memori nyata mungkin tidak.
3. Waktu baca bertentangan dengan SRAM sungguhan (SYS12-005).

Usulan: revisi HDS-MEM dengan dua butir baru. Diajukan, belum diubah, karena HDS Bab 10 sudah beku dan perubahannya butuh persetujuan.

## DOC12-004: kontradiksi pertama dan siapa yang menentukan

Empat kutipan tentang satu perilaku: kapan store boleh menulis memori di pipeline.

| Urutan | Dokumen | Lapis, revisi | Pernyataan |
|---|---|---|---|
| K1 | arsitektur | 2, 1.0 | memori berubah ketika token mencapai WB |
| K2 | HDS | 2, 1.0 | store tidak boleh menulis sebelum batas commit; batasnya WB |
| K3 | RTL | 4 | izin tulis berasal dari valid MEM/WB |
| K4 | harapan uji | 5, 0.9 | tulis terlihat di siklus 4 |

1. **Pengamatan.** Token pertama ada di IF pada siklus 1, jadi MEM di siklus 4 dan WB di siklus 5. K1, K2, K3 mengatakan siklus 5. K4 mengatakan siklus 4. Pernyataan pertama yang bertentangan adalah angka siklus di K4.
2. **Kewenangan.** K2 menentukan. K4 hanya harapan uji, lapisnya lebih rendah, dan revisinya lebih lama.
3. **Perilaku yang terkena.** Kalau K4 diikuti, store menulis sebelum statusnya diputuskan. Store yang seharusnya dibatalkan akan telanjur masuk memori.
4. **Tanda yang diharapkan.** `mem_write` = 0 di siklus 4 dan 1 di siklus 5.
5. **Disposisi.** Hanya K4 yang diubah: siklus 4 menjadi 5, revisi naik ke 1.0. Arsitektur, HDS, dan RTL tetap.

Buktinya sudah ada. SYS12-001 menaruh SW sebagai token kedua dan tulisnya muncul di siklus 6, jadi token pertama di siklus 5. Mutan RTL14-005 M12 memperlihatkan akibat bila store dilepas di MEM.

Yang keliru dilakukan: langsung mengubah RTL supaya ujinya lulus.

## DOC12-005: usulan perubahan dan dampaknya

**CR-001.** Ubah PC reset dari 0x00000000 ke 0x00001000. Pengusul: catatan D16, tanpa nama dan tanggal. Alasan: supaya sama dengan contoh di buku.

| Kelompok | Yang terkena | Akibat |
|---|---|---|
| normatif | tidak ada | ISA menyerahkan alamat reset ke platform |
| requirement | HDS-PC-002, HDS-CORE-003, RST-1, RST-4 | revisi dan persetujuan ulang |
| keputusan | ADR-CORE-001, catatan DOC12-004 | ditulis ulang |
| model | `inti_model.py`, `memori_model.py`, `arsitektur.py`, `jadwal_pl.py` | PC awal |
| RTL | `CH07/rtl/edurv32_pc.sv` | satu baris, tetapi bloknya beku |
| RTL pemakai | inti Bab 7 sampai 14 | kode tetap, semua hash sumber berubah arti |
| uji | testbench Bab 7, 9, 10, 11, 13, 14 | isi memori instruksi harus pindah |
| assertion | `CH07/assertions/sva_pc.sv` a_reset | harapan nol menjadi salah |
| program | semua alamat absolut dan hasil AUIPC, JAL link | dihitung ulang |
| bukti | seluruh log, jejak, gelombang Hari 2 dan 3 | dibuat ulang |
| dokumen rilis | gate, laporan, hash | diterbitkan ulang |
| firmware | belum ada | tidak terkena |

Uji penerimaan bila disetujui: regresi penuh Bab 7 sampai 14, silang Spike, dan tinjauan peta memori.

**Rekomendasi: ditolak.** Manfaatnya hanya kosmetik, biayanya semua bukti dua hari. Kebutuhannya sudah dipenuhi dengan cara lain: testbench Bab 14 memasang PC awal 0x1000 untuk satu contoh tanpa menyentuh RTL. Keputusan akhir milik pembimbing.

Dampak dicari dengan `grep`, jadi bisa terlewat bila suatu alamat dihitung tidak langsung. Karena itu regresi penuh tetap disyaratkan.

## SYS12-001: dari kalimat ke gelombang

Sumber: HDS-PL-025, 028, dan 029. Ramalan ditulis lebih dulu, hash-nya dicatat, baru simulasi dijalankan.

Program: `addi x10, x1, 1`, lalu `sw x2, 4(x29)`, lalu `addi x11, x3, 1`.

| Siklus | Valid IF..WB | Commit | Tulis register | Tulis memori |
|---|---|---|---|---|
| 1 | 10000 | 0 | - | 0 |
| 2 | 11000 | 0 | - | 0 |
| 3 | 11100 | 0 | - | 0 |
| 4 | 01110 | 0 | - | 0 |
| 5 | 00111 | 1 | x10 = 0x102 | 0 |
| 6 | 00011 | 1 | tidak ada | **1** |
| 7 | 00001 | 1 | x11 = 0x304 | 0 |

Hasil: 7 siklus x 6 sinyal, tidak ada beda. Di siklus 6, store commit tanpa menulis register.

HDS tidak menyebut nomor siklus. Nomornya datang dari jadwal lima tahap. Kalau ramalannya meleset, yang diperiksa lebih dulu adalah ramalan dan HDS-nya, baru RTL.

*Batas:* ramalan dan RTL dibuat pihak yang sama. Ramalan milik Davina ada di lembar prediksi.

## SYS12-002 Evidence Boundary Challenge

Enam artefak diperiksa tanpa melihat nama berkasnya. Bagian ini juga menjawab lab *Evidence Without Labels*.

| Artefak | Cirinya | Klaim yang didukung | Klaim yang TIDAK didukung |
|---|---|---|---|
| log RTL14-005 | PASS, FAIL, perintah | semua program di berkas itu cocok dengan dua model, dan 12 cacat tertangkap | pipeline benar untuk semua program |
| coverage MP11-CORE | nama bin dan jumlah | ke-37 instruksi pernah dijalankan | semua kombinasi instruksi sudah diuji |
| gelombang SYS12-001 | sinyal menurut waktu | pada program ini, store menulis di siklus 6 | store selalu benar |
| statistik sintesis pipeline | jumlah sel generik | RTL bisa disintesis; 6.904 sel generik; tanpa latch | luas, daya, atau frekuensi chip |
| log GNU dan Spike | dua mesin, satu program | untuk 13 program, model acuan memberi hasil yang sama dengan Spike | RTL-nya langsung dibandingkan dengan Spike, atau lulus uji kepatuhan RISC-V |
| tabel NB13-003 | CPI dan periode asumsi | pada asumsi itu, urutannya bisa terbalik | multi-cycle lebih cepat daripada single-cycle |

Ada tiga kalimat yang selalu menuntut keterangan tambahan: "lebih cepat" (periode clock dan sudutnya), "lebih kecil" (pustaka sel), dan "sudah lengkap" (daftar profilnya).

## SYS12-003: catatan keterulangan

| Field | Isi |
|---|---|
| Yang diulang | RTL11-004, program A, B, C di inti single-cycle |
| Lingkungan | image `hpretl/iic-osic-tools`, Icarus 14.0 (devel), Python 3.12.3 |
| Sumber | 23 berkas, hash di log |
| Cara | folder sementara kosong; vektor dibuat ulang; compile ulang; jalankan |
| Perintah | tiga baris, tertulis di log |
| Seed | tidak ada, program terarah |
| Kriteria | jejak commit sama bit demi bit |
| Hasil | SHA-256 kedua jejak sama, `ce8151c2...` |
| Yang boleh berbeda | tanggal di log dan nama folder sementara |
| Yang belum diuji | komputer lain, orang lain, sistem operasi lain |
