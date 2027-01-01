# Decision record, Hari 1

Status setiap keputusan: diusulkan dan dipakai di paket ini. Persetujuan Davina dan pembimbing: OPEN.

| ADR | Keputusan | Requirement | Alternatif | Bukti | Trade-off | Ditinjau ulang bila |
|---|---|---|---|---|---|---|
| ADR-CH01-001 | Bitfield Inspector menyimpan kata sebagai integer Python dan mengubahnya ke teks biner hanya untuk tampilan dan pemeriksaan | lebar tetap 32 bit, rekonstruksi persis | teks biner; daftar bit | 1000 kata acak terekonstruksi; MP01-BITFIELD | integer tidak menyimpan lebar, jadi setiap fungsi harus menerima `width` | lebar menjadi campuran, atau butuh nilai X/Z |
| ADR-CH02-001 | selector ilegal: keluaran nol dan `illegal_o` = 1 | perilaku pasti dan terlihat | nol saja; pilih sumber aman | MP02-ROUTER mutan M3 | satu sinyal tambahan yang harus dipakai pemakai blok | bab kontrol menetapkan jalur trap |
| ADR-CH03-001 | sequencer bergaya Moore; kode ilegal kembali ke IDLE | keluaran bebas glitch masukan; pulih sendiri | Mealy; berhenti dan memberi galat | MP03-SEQUENCER M2, M3, SVA | reaksi satu siklus lebih lambat; kejadian ilegal tidak dilaporkan | butuh latensi lebih rendah atau pencatatan galat |
| ADR-ALU-001 | satu penjumlah inferensi 33 bit dipakai ADD dan SUB | sepuluh operasi, carry, overflow | ripple manual; dua penjumlah | RTL4-005; RTL4-002 menunjukkan struktur ripple | struktur ditentukan alat sintesis | STA menunjukkan adder sebagai jalur kritis |
| ADR-ALU-002 | kode A..F memberi hasil nol dan `illegal_o` | kontrol rusak tidak boleh diam | jalankan ADD; keluaran X | mutan M8, invariant | logika default kecil | decoder menjamin kode sah dan area menjadi masalah |
| ADR-RF-001 | register file tanpa reset fungsional | ISA tidak menjanjikan nilai awal | reset semua ke nol | HDS-RF-010; uji memberi tanda "belum ditulis" | perangkat lunak wajib menulis dulu; simulasi 4-state diperlukan | target butuh isi awal pasti atau alasan keamanan |
| ADR-RF-002 | baca kombinasional; lama sebelum tepi, baru sesudahnya; tanpa bypass | HDS-RF-009 | write-through; baca sinkron | mutan M5 | jalur baca ke ALU panjang | pipeline Bab 13 ke atas, atau makro SRAM |
| ADR-DEC-001 | field diambil dengan irisan tetap | posisi field stabil RV32I | decode per format | RTL6-001 | rs2 dan rd keluar walau tidak bermakna | dukungan instruksi 16 bit |
| ADR-DEC-002 | pembangkit immediate terpisah, dipilih `imm_kind_i` | HDS-DEC-008..010 | digabung dalam decoder | RTL6-002, silang GNU | jenis harus dikirim kontrol | area atau timing menuntut penggabungan |
| ADR-DEC-003 | lingkup decode hanya OP dan OP-IMM; opcode lain tidak sah dan tidak ilegal | HDS-DEC-013, 014 | tandai semua opcode lain ilegal | RTL6-003 mutan M3 | legalitas menyeluruh belum ada | kontrol terpadu Bab 8 dan 9 |
| ADR-DEC-004 | `rd` hanya metadata, tanpa writeback; OP-IMM hanya niat | batas Bab 6 | langsung menulis balik | RTL6-005 mutan M3 | hasil OP-IMM belum bisa dipakai | Bab 8 (mux operand) dan Bab 9 (commit) |

## Baseline buku yang diikuti

Tabel keputusan di akhir tiap bab, dan cara paket ini memenuhinya. Tidak ada penyimpangan.

| Bab | Keputusan | Dipilih | Bukti di paket | Ditinjau ulang bila |
|---|---|---|---|---|
| 2 | kendali tidak didukung | keluaran aman dan tanda galat bila antarmuka punya tempat | mux_n, field_router | blok harus sekecil mungkin |
| 3 | kejadian state | tepi naik | mutan tepi turun gagal | IP atau target luar menuntut lain |
| 3 | penugasan | nonblocking untuk semua state | RTL3-006 M2 | tidak dilonggarkan |
| 3 | reset kontrol | sinkron aktif tinggi | RTL3-002 M2, M3 | arsitektur reset produk |
| 3 | reset datapath | hanya bila dituntut | regfile dan dff tanpa reset | nilai awal bisa lolos sebelum ditulis |
| 3 | encoding FSM | biner eksplisit | fsm3, ctrl_seq | timing, daya, atau keamanan menuntut lain |
| 3 | CDC level satu bit | dua tahap | RTL3-006 | pulsa, bus, reset, atau aliran data |
| 3 | menahan aktivitas | clock enable, bukan clock gating | reg_en, counter | sel gating khusus target dipakai |
| 3 | state FSM ilegal | pulih ke IDLE | RTL3-005 M2, MP03 M3 | kebijakan berhenti saat galat |
| 4 | lebar data | 32 bit | ALU | varian RV64 |
| 4 | penjumlah | inferensi 33 bit; ripple hanya model belajar | RTL4-005, RTL4-002 | bukti sintesis atau STA |
| 4 | penggeser | geser variabel, b[4:0] | M6 | bukti PPA atau varian ISA |
| 4 | perbandingan | SLT signed dan SLTU unsigned eksplisit | M4 | hanya dengan bukti ekuivalen |
| 4 | carry dan overflow | dua status terpisah | M3 | lewat ADR |
| 4 | state di ALU | tidak ada | Yosys tanpa latch | multi-siklus atau pipeline |
| 5 | jumlah, lebar, alamat | 32 register, 32 bit, 5 bit | HDS-RF-001, 002 | profil ISA lain |
| 5 | port | dua baca kombinasional, satu tulis tepi naik | RTL5-004 M2, M7; RTL5-001 M2 | mikroarsitektur atau makro |
| 5 | x0 | baca dipaksa nol dan tulis ditahan | RTL5-003, 004 M1 | tidak pernah untuk RV32I |
| 5 | parameterisasi | tetap untuk RV32I | antarmuka beku | kebutuhan pakai ulang nyata |
| 5 | ikatan teknologi | tidak ada | inspeksi | makro disetujui saat implementasi |
| 6 | lebar instruksi | 32 bit | ISA6-005 dengan rv32i | dukungan instruksi terkompresi |
| 6 | field dan immediate | irisan tetap; blok immediate terpisah | ADR-DEC-001, 002 | ISA atau datapath berubah |
| 6 | nomor kode ALU | peta beku Bab 4 | RTL6-003 M4 | ADR yang disetujui |
| 6 | opcode lain, OP-IMM, writeback | tidak ilegal; hanya niat; tidak ada | ADR-DEC-003, 004 | Bab 8 dan 9 |

## Hari 2 (Bab 7 sampai 10)

| ADR | Keputusan | Alasan | Alternatif | Bukti | Risiko | Ditinjau ulang bila |
|---|---|---|---|---|---|---|
| ADR-PC-001 | PC reset asinkron aktif rendah ke 0 | HDS-PC-002, 002A | reset sinkron; vektor lain | RTL7-001 M1, M4 | pelepasan reset belum dianalisis | peta memori SoC atau boot berubah |
| ADR-CF-001 | pembanding cabang terpisah dari ALU | ALU beku; target dan banding dibutuhkan bersamaan | memakai SUB di ALU | RTL7-002 | tambahan area | bukti PPA mendukung berbagi |
| ADR-CF-002 | calon misaligned atau ilegal tetap terlihat di `next_pc_o`, tetapi PC ditahan | bukti tetap bisa diamati tanpa merusak state | tetap melompat; memaksa PC+4 | RTL7-004 M3 | program berhenti di tempat | trap Bab 25 |
| ADR-DP-001 | selector atau operasi ilegal menahan tulis register | kontrol rusak tidak boleh mengubah state | menulis nol yang aman | RTL8-005 M7, M8 | legalitas ikut di jalur write enable | legalitas dan trap lengkap |
| ADR-CTL-001 | kontrol memakai decode Bab 6, bukan decoder kedua | satu sumber kebenaran untuk operasi ALU | satu decoder besar | RTL9-001 M9 | jalur decode bertingkat | hierarki terbukti menjadi masalah |
| ADR-CTL-002 | illegal, deferred, atau target misaligned: PC dan register tetap | HDS-CTL-017 | melewati instruksi | RTL9-004 M4, RTL9-005 M7, M8 | program berhenti di tempat | trap Bab 25 |
| ADR-MEM-001 | alamat efektif memakai ALU beku; lapis Bab 10 memaksa ALU-B = immediate | tidak ada penjumlah kedua; kontrol Bab 9 tidak diubah | penjumlah alamat sendiri | RTL10-005 M1 | jalur ALU ke memori panjang | multi-siklus atau pipeline |
| ADR-MEM-002 | akses misaligned: tanpa permintaan, tanpa commit | HDS-MEM-020, 021 | memecah menjadi dua akses | RTL10-004 M2, RTL10-005 M8 | program berhenti di tempat | trap Bab 25 atau dukungan misaligned |
| ADR-MEM-003 | data load masuk lewat mux kedua sesudah selector Bab 8 | HDS-MEM-025 | memakai kode 3 | RTL10-005 M10 | satu mux tambahan di jalur writeback | desain ulang writeback |

Keputusan lain mengikuti tabel buku (7.10, 8.13, 9.14, 10.14) tanpa penyimpangan: langkah PC+4, tanpa prediksi cabang, selector ilegal bernilai nol, dan memori tanpa wait state.

### Tinjauan Davina, 2026-12-31

Disalin dari tulisan tangan Davina, setelah membaca panduan belajar yang disusun dengan bantuan AI. Persetujuan pembimbing: OPEN. Sebelas ADR Hari 1 belum ditinjau.

| ADR | Pendapat | Alasan | Ruginya |
|---|---|---|---|
| ADR-PC-001 | setuju | PC harus langsung kembali ke 0 agar program dimulai dari alamat yang pasti | waktu pelepasan reset belum dianalisis |
| ADR-CF-001 | setuju | pembanding terpisah membuat ALU tetap bisa melakukan perhitungan lain | rangkaian menjadi lebih banyak |
| ADR-CF-002 | setuju | PC tidak boleh berpindah jika alamat tujuan salah | program berhenti di tempat |
| ADR-DP-001 | setuju | register tidak ditulis jika kode kendali salah agar data tidak berubah sembarangan | perlu pemeriksaan tambahan |
| ADR-CTL-001 | setuju | decoder lama digunakan agar arti operasi ALU tetap konsisten | sinyal harus melewati dua tingkat |
| ADR-CTL-002 | setuju | instruksi yang tidak bisa diproses sebaiknya tidak mengubah PC dan register | program berhenti sampai ada mekanisme trap |
| ADR-MEM-001 | setuju | ALU yang sudah ada digunakan untuk menghitung alamat agar tidak perlu penjumlah baru | jalur menuju memori menjadi lebih panjang |
| ADR-MEM-002 | setuju | alamat tidak rata ditolak agar akses memori lebih sederhana | program tidak bisa melanjutkan akses tersebut |
| ADR-MEM-003 | setuju | mux tambahan digunakan agar kode pemilih Bab 8 tidak perlu diubah | rangkaian menjadi lebih kompleks |

## Hari 3 (Bab 11 sampai 14)

| ADR | Keputusan | Alasan | Alternatif | Bukti | Risiko | Ditinjau ulang bila |
|---|---|---|---|---|---|---|
| ADR-CORE-001 | selama reset tidak ada instruksi yang diterima (`aktif = rst_ni`) | instruksi di alamat 0 sudah terbaca selama reset; tanpa ini ia menulis register atau memori terlalu dini. Menutup batasan yang dicatat di Bab 10 | memori diisi NOP oleh testbench | RTL11-005 M2, M3, M13 | `rst_ni` masuk ke jalur write enable | analisis pelepasan reset |
| ADR-CORE-002 | instruksi yang tidak tertangani membuat inti berhenti di tempat | HDS-CORE-021; melewatinya berarti program salah tanpa tanda | maju ke PC + 4 | RTL11-005 M10 | program tidak bisa lanjut | trap Bab 25 |
| ADR-MC-001 | semua efek arsitektur hanya di COMMIT | satu batas untuk dibandingkan dan diperiksa | store menulis di MEMORY | RTL13-005 M1, M2, M3, M9 | satu siklus lebih panjang untuk store | bukti kebutuhan kinerja |
| ADR-MC-002 | fase MEMORY ada, tetapi port memori tetap zero-wait | mengajarkan batas selesai memori tanpa mengubah antarmuka | menambah ready/valid | RTL13-001 M4 | penungguan panjang baru diuji di tingkat kontroler | memori nyata dipasang |
| ADR-MC-003 | kode state asing: semua enable mati, ke COMMIT **dengan tanda illegal** | HDS-MC-045 meminta dilaporkan; cabang default di Listing 13.3 buku tidak melaporkan | langsung ke COMMIT; kembali ke FETCH | RTL13-005 M12, M13 | satu bit state tambahan | sintesis mengubah encoding |
| ADR-PL-001 | setiap batas tahap memakai satu modul register dan satu struct | valid dan isi tidak bisa bergerak terpisah | register per field | RTL14-001 M1, M3; RTL14-005 M2, M9 | lebar register besar | optimasi area |
| ADR-PL-002 | store ditulis di WB; load dibaca di MEM; keduanya berbagi satu port, store didahulukan | HDS-PL-029; port Bab 10 tidak berubah | store di MEM; port kedua | RTL14-005 M12, SVA a_port_tunggal | load tepat sesudah store bentrok, jadi dikeluarkan dari profil | Bab 15 |
| ADR-PL-003 | sesudah ada instruksi ditolak, token muda kehilangan izin dan fetch berhenti | aturan berhenti Bab 11 harus tetap berlaku walau token muda sudah di dalam pipa | membiarkan token muda commit | RTL14-005 M11, SVA a_henti | satu bit keadaan tambahan | trap dan flush Bab 16, 25 |
| ADR-PL-004 | profil bebas hazard: sumber tidak ditulis tiga instruksi sebelumnya, tanpa load tepat sesudah store, lompatan diambil hanya di akhir | buku menunda hazard ke Bab 15 dan 16 | menambah stall sekarang | gate_hari3.py bagian C | pemakai bisa lupa batasnya | Bab 15 dan 16 selesai |

Pendapat Davina untuk sembilan ADR ini ada di bawah. Persetujuan pembimbing: OPEN.

### Tinjauan Davina, 2027-01-01

Dijawab lewat teks sesudah membaca penjelasan tiap keputusan yang disusun dengan bantuan AI, dan disalin apa adanya: 8 setuju, 1 ragu. Persetujuan pembimbing: OPEN.

| ADR | Pendapat | Alasan | Ruginya |
|---|---|---|---|
| ADR-CORE-001 | setuju | instruksi tidak akan dijalankan saat reset, jadi tidak ada data yang berubah sebelum prosesor siap | perlu rangkaian tambahan untuk mengatur izin tulis |
| ADR-CORE-002 | setuju | kalau instruksi yang tidak didukung dilewati, program bisa terus berjalan dengan hasil yang salah | prosesor berhenti dan instruksi setelahnya tidak dijalankan |
| ADR-MC-001 | setuju | perubahan hanya dilakukan saat COMMIT sehingga lebih mudah memastikan hasil instruksi benar | store membutuhkan 5 siklus, sedangkan jika selesai di MEMORY cukup 4 siklus |
| ADR-MC-002 | setuju | untuk rancangan sekarang, memori dibuat sederhana dan selesai dalam satu siklus | belum bisa menangani memori yang membutuhkan waktu lebih lama |
| ADR-MC-003 | setuju | kode state yang tidak dikenal harus diketahui sebagai kesalahan, bukan dibiarkan begitu saja | perlu tambahan rangkaian untuk mendeteksi kode ilegal dan mencatat status kesalahannya |
| ADR-PL-001 | setuju | data setiap instruksi lebih terjaga karena dibawa bersama dalam satu paket | ukuran register menjadi lebih besar karena semua informasi ikut disimpan |
| ADR-PL-002 | ragu | penulisan store di WB membuat perubahan memori lebih aman karena dilakukan saat commit | kalau load datang setelah store, keduanya bisa membutuhkan jalur memori yang sama sehingga perlu pengaturan tambahan agar tidak bertabrakan |
| ADR-PL-003 | setuju | instruksi setelah instruksi yang ditolak tidak boleh mengubah data karena bisa membuat hasil program salah | rangkaian perlu mengingat bahwa sudah ada instruksi yang ditolak dan menahan izin commit instruksi berikutnya |
| ADR-PL-004 | setuju | untuk tahap ini lebih baik membatasi program yang dijalankan agar hasilnya tidak salah karena masalah hazard | program yang memiliki ketergantungan antar-instruksi belum bisa dijalankan dengan benar |

Catatan pemeriksa (AI):

- ADR-MC-002: kontroler FSM sudah bisa menunggu di MEMORY dan itu sudah diuji sendiri (RTL13-001). Yang belum diuji adalah inti lengkap dengan memori lambat.
- ADR-PL-002: keraguannya tepat dan dibiarkan terbuka untuk pembimbing. Saat ini bentrokan dihindari dengan melarang load tepat sesudah store; keputusan ini ditinjau ulang di Bab 15.
