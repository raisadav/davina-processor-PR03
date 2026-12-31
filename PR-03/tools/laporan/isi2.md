# Pendahuluan

## Tujuan

Hari 2 mencakup Bab 7 sampai 10 pada WBS *Processor Design*. Hari 1 berhenti pada satu kata mesin yang memilih operasi ALU. Hari 2 menyambungnya menjadi rangkaian yang menjalankan program kecil: memilih instruksi berikutnya, menulis hasil ke register, serta membaca dan menulis memori.

Setiap bab menambah satu kemampuan:

- Bab 7: menentukan alamat instruksi berikutnya.
- Bab 8: menyediakan semua jalur data.
- Bab 9: membuat instruksi memilih jalurnya sendiri.
- Bab 10: menambahkan load dan store.

## Ringkasan hasil

{{TABEL Ringkasan hasil Hari 2}}
{{RINGKAS}}

Empat program juga dijalankan di Spike, simulator acuan RISC-V. Sebanyak 98 instruksi dibandingkan (PC, kata mesin, register tujuan, nilai, dan alamat memori) tanpa perbedaan. Seluruh uji Hari 1 dan Hari 2 juga diulang dari salinan bersih di container baru tanpa jaringan, dan semuanya lulus.

## Cara verifikasi

Urutannya sama dengan Hari 1: harapan ditulis dulu, RTL diuji sampai PASS, satu kesalahan disisipkan dan wajib FAIL, lalu RTL asli diuji ulang. Kesalahan yang disisipkan disebut *mutan*. Untuk Hari 2 ada dua tambahan:

- Uji terintegrasi membandingkan seluruh register, PC, dan memori sesudah setiap instruksi, bukan hanya keluaran blok.
- Kata mesin dibandingkan dengan GNU assembler, dan jalannya program dibandingkan dengan Spike.

## Alat

{{TABEL Alat yang dipakai}}

| Alat | Versi | Kegunaan |
|---|---|---|
| Icarus Verilog | 14.0 (devel) | simulasi dan uji mutan |
| Verilator | 5.054 | lint dan assertion temporal (SVA) sebagai simulator kedua |
| Yosys | 0.71 | sintesis generik, pemeriksaan latch dan loop |
| GTKWave | 4.0.0 (pre-alpha) | melihat gelombang |
| GNU RISC-V | GCC 16.1.0 | pemeriksa silang encoding instruksi |
| Spike | 1.1.1-dev | pemeriksa silang jalannya program |
| Python dan Jupyter | 3.12.3 dan 4.6.7 | model acuan dan notebook |

Label "sec" pada GTKWave berarti satuan waktu simulasi, bukan detik.

# Bab 7: Program Counter dan Alur Kontrol

## Hasil uji

{{HASIL 7}}

## Memilih PC berikutnya

PC (*program counter*) menyimpan alamat instruksi yang sedang dijalankan. Bila tidak ada lompatan, nilai berikutnya PC + 4 karena satu instruksi panjangnya 4 byte.

{{GAMBAR bab7|Tiga calon PC berikutnya dan pembanding cabang|15}}

{{TABEL Aturan PC berikutnya}}

| Kelas | PC berikutnya | Link |
|---|---|---|
| instruksi biasa | PC + 4 | tidak dipakai |
| branch, relasi benar | PC + immediate B | tidak dipakai |
| branch, relasi salah | PC + 4 | tidak dipakai |
| JAL | PC + immediate J | PC + 4 |
| JALR | rs1 + immediate I, bit 0 dinolkan | PC + 4 |

{{KODE CH07/rtl/edurv32_control_flow.sv|assign pc_berurutan|assign target_misaligned_o|Inti alur kontrol: calon alamat, legalitas, dan pilihan akhir}}

{{GAMBAR 07_reset|GTKWave: reset asinkron membuat PC 0 tanpa menunggu tepi clock|15.5}}

{{GAMBAR 07_pc|GTKWave: PC maju 4, lalu BEQ melompat dari 0C ke 1C dan BNE kembali dari 24 ke 20|15.5}}

## Cabang signed dan unsigned

Pola FFFFFFFF berarti -1 bila signed dan 4.294.967.295 bila unsigned. Karena itu `blt` (signed) dan `bltu` (unsigned) bisa memberi keputusan berlawanan. Pada 25 pasangan nilai batas, keduanya berbeda tepat pada 12 pasangan yang bit tertingginya berbeda.

## Hitungan yang dicek dengan Spike

{{TABEL Latihan ISA Bab 7}}

| Latihan | Instruksi | Hitungan | Hasil Spike |
|---|---|---|---|
| ISA7-001 | `bne x5, x0, .-8` di 80000010 | 80000010 - 8 = 80000008 | sama, dua kali mundur lalu lanjut |
| ISA7-002 | `blt` dan `bltu` untuk FFFFFFFF dan 1 | -1 < 1 benar; 4.294.967.295 < 1 salah | diambil; tidak diambil |
| ISA7-003 | `jal x1, .+12` di 8000002C | target 80000038, link 80000030 | sama |
| ISA7-004 | `jalr x1, 0(x13)`, alamat ganjil | bit 0 dinolkan | sama |
| ISA7-005 | `jal x1, .+6` di 80000050 | target 80000056, tidak kelipatan 4 | Spike masuk trap |

Pada ISA7-005 kedua mesin memang berbeda. Spike punya mekanisme trap. Rangkaian Bab 7 hanya melaporkan `target_misaligned_o` dan menahan PC. Trap baru dibahas di Bab 25.

## Kesalahan yang tertangkap

{{TABEL Mutan alur kontrol dan kegagalan pertamanya (RTL7-003)}}
{{MUTAN 7 RTL7-003}}

# Bab 8: Datapath Satu Siklus

## Hasil uji

{{HASIL 8}}

## Tiga pilihan jalur

ALU dan register file dari Hari 1 dipakai tanpa perubahan. Yang ditambahkan hanya tiga mux dengan selectornya.

{{GAMBAR bab8|Datapath satu siklus; angka pada masukan mux adalah kode selector|15.5}}

{{TABEL Rute setiap kelas instruksi}}

| Kelas | ALU-A | ALU-B | Yang ditulis ke rd |
|---|---|---|---|
| OP, misalnya `add` | rs1 | rs2 | hasil ALU |
| OP-IMM, misalnya `addi` | rs1 | immediate | hasil ALU |
| AUIPC | PC | immediate | hasil ALU |
| LUI | tidak dipakai | tidak dipakai | immediate |
| JAL dan JALR | tidak dipakai | tidak dipakai | PC + 4 |

Selector yang tidak dikenal menghasilkan nilai nol dan tanda ilegal, dan register tidak ditulis. Nilai nol yang tampak wajar tidak boleh masuk diam-diam ke register.

{{GAMBAR 08_datapath|GTKWave: enam rute berturut-turut; operand, hasil ALU, dan writeback mengikuti selector|15.5}}

## Register sumber sekaligus tujuan

{{TABEL Instruksi add dengan x5 = 7 dan x12 = 11 (NB8-003)}}
{{CSV chapter08/NB8-003_alias.csv 4}}

Operand selalu nilai lama. Nilai baru baru muncul sesudah tepi naik clock. Penulisan ke x0 dan penulisan dengan selector ilegal tidak mengubah apa pun.

## Anggaran waktu

Latihan NB8-004 memakai enam angka delay contoh. Dengan angka itu, rute OP dan OP-IMM paling panjang, yaitu 3,0 ns, dan ALU paling berpengaruh. Angka tersebut hipotetis dan bukan hasil STA.

## Kesalahan yang tertangkap

{{TABEL Mutan datapath dan kegagalan pertamanya (RTL8-005)}}
{{MUTAN 8 RTL8-005}}

## Coverage

{{TABEL Coverage rute pada aliran acak RTL8-005}}
{{COV2 8}}

Kolom *paling sedikit* adalah jumlah kemunculan bin yang paling jarang. Tidak ada bin yang kosong.

# Bab 9: Unit Kontrol dan Eksekusi RV32I

## Hasil uji

{{HASIL 9}}

## Instruksi memilih jalurnya sendiri

Di Bab 8 selector diberikan oleh testbench. Di Bab 9 unit kontrol menghasilkannya dari opcode, funct3, dan hasil decode Bab 6.

{{GAMBAR bab9|Unit kontrol menggerakkan blok yang sudah ada; garis putus-putus adalah kendali|16}}

{{TABEL Kata kontrol per kelas (NB9-001)}}
{{CSV chapter09/nb9_001_control_table.csv 13}}

{{KODE CH09/rtl/edurv32_control_unit.sv|OPC_LUI: begin|default: illegal_o|Bagian unit kontrol: satu cabang untuk setiap kelas}}

## Supported, deferred, dan illegal

{{GAMBAR bab9s|Penentuan status sebuah instruksi|13}}

Setiap kata mesin mendapat tepat satu status. LOAD di Bab 9 berstatus *deferred*: sah menurut ISA, tetapi jalurnya belum ada. Instruksi deferred dan illegal sama-sama tidak mengubah register dan PC. Sifat ini diperiksa untuk seluruh kombinasi masukan unit kontrol.

{{GAMBAR 09_deferred|GTKWave: instruksi LOAD di 64 ditandai deferred dan tidak commit|15.5}}

## Mini-project: program digerakkan instruksi

Program dari buku ditambah loop, perbandingan signed dan unsigned, panggilan fungsi dan kembalinya, lalu satu LOAD sebagai penutup.

{{TABEL Jejak program Bab 9 dari RTL (MP09-PROGRAM)}}
{{JPROG 9}}

{{GAMBAR 09_program|GTKWave: branch tidak menulis register; JAL menulis link|15.5}}

Loop menjumlahkan 3 + 2 + 1 sehingga x10 = 6. Tiga puluh instruksi pertama sama dengan Spike. Yang ke-31 adalah LOAD, dan program berhenti di sana karena jalur memorinya baru ada di Bab 10.

## Kesalahan yang tertangkap

{{TABEL Mutan unit kontrol dan kegagalan pertamanya (RTL9-005)}}
{{MUTAN 9 RTL9-005}}

Mutan M5 memberi pelajaran penting. Branch tidak punya rd, tetapi bit [11:7] tetap berisi potongan immediate. Bila bit itu kebetulan nol, kesalahannya tidak terlihat karena x0 tidak bisa ditulis. Uji harus memakai branch dengan bit [11:7] bukan nol.

# Bab 10: Load, Store, dan Antarmuka Memori

## Hasil uji

{{HASIL 10}}

## Dari alamat sampai register

{{GAMBAR bab10|Jalur load dan store|15.5}}

1. ALU menghitung alamat efektif, yaitu rs1 ditambah immediate bertanda.
2. Alamat diperiksa: halfword harus genap, word harus kelipatan 4.
3. Alamat dikirim ke memori dengan dua bit bawah nol. Kedua bit itu dipakai untuk memilih byte.
4. Load mengambil byte yang dipilih, lalu memperluasnya menjadi 32 bit. Store menggeser data ke jalurnya dan menyalakan strobe.

{{GAMBAR bab10b|Peta byte little-endian dan strobe store|12.5}}

{{TABEL Hasil load dan store pada setiap offset (NB10-003)}}
{{CSV chapter10/NB10-003_jalur.csv 24}}

{{KODE CH10/rtl/edurv32_load_unit.sv|assign geser|endcase|Unit load: geser sesuai offset, lalu salin tanda atau isi nol}}

## Load ke x0 dan akses yang ditolak

`lw x0, 0(x5)` tetap membaca memori karena akses itu sendiri bisa punya akibat, misalnya pada register perangkat. Hanya hasilnya yang dibuang.

Akses dengan alamat yang tidak rata ditolak: tidak ada permintaan memori, tidak ada penulisan register, dan PC tetap. ISA membolehkan prosesor mendukung atau menolak akses seperti ini. Menolak adalah keputusan proyek.

{{GAMBAR 10_misaligned|GTKWave: lw pada alamat 2002 ditolak tanpa permintaan baca|15.5}}

## Mini-project: program load dan store

{{TABEL Jejak program Bab 10 dari RTL (MP10-PROGRAM)}}
{{JPROG 10}}

{{GAMBAR 10_program|GTKWave: SB, LBU, LB, SH, dan LHU; garis merah adalah register yang belum pernah ditulis dan tidak dipakai|15.5}}

Program mengambil byte D4, C3, B2, dan A1, menjumlahkannya menjadi 2EA, menyimpan hasilnya, lalu membacanya kembali. Instruksi terakhir sengaja memakai alamat yang tidak rata, sehingga program berhenti di sana.

## Kesalahan yang tertangkap

{{TABEL Sebelas mutan wajib jalur memori (RTL10-005)}}
{{MUTAN 10 RTL10-005}}

## Coverage

{{TABEL Coverage aliran acak RTL10-005}}
{{COV2 10}}

Vektor RTL10-005 memuat semua 37 instruksi dasar yang didukung sampai Bab 10. FENCE, ECALL, dan EBREAK masih deferred.

# Penutup

## Kesimpulan

- Rangkaian sekarang menjalankan program kecil: berhitung, bercabang, memanggil fungsi, serta membaca dan menulis memori.
- Blok Hari 1 dipakai tanpa perubahan. Setiap bab hanya menambah kemampuan baru.
- Instruksi di luar dukungan tidak pernah mengubah register, PC, atau memori.
- Semua kesalahan yang disisipkan tertangkap, termasuk semua mutan wajib di buku.
- Tidak ada *challenge* pada Bab 7 sampai 10. Satu-satunya ada di Bab 12 dan termasuk Hari 3.

## Batas klaim

Yang terbukti hanya perilaku fungsional pada vektor yang tercatat, kesamaan dengan Spike pada empat program, dan sintesis generik tanpa latch atau loop. Laporan ini tidak mengklaim inti lengkap, RV32I lengkap, RV32IMAC, trap, bus, FPGA, timing, ASIC, atau GDSII.

Batasan yang diketahui: memori menjawab di siklus yang sama, dan selama reset instruksi di PC 0 belum ditahan dari menulis memori. Keduanya dibahas pada bab berikutnya.

## Penggunaan AI

RTL, testbench, model, notebook, dan naskah laporan ini dibuat dengan bantuan AI (Claude) berdasarkan WBS dan buku. Karena model dan RTL berasal dari pihak yang sama, risikonya dikurangi dengan mutan, simulator kedua, serta pemeriksaan silang GNU dan Spike. Sembilan keputusan desain Hari 2 sudah ditinjau.

# Lampiran A: Daftar Kesalahan yang Disisipkan {.lampiran}

Setiap baris adalah satu mutan. Semuanya tertangkap: testbench memberi FAIL pada versi yang salah dan PASS pada RTL asli.

{{TABEL Seluruh mutan Hari 2}}
{{SEMUAMUTAN}}

# Lampiran B: Letak Bukti {.lampiran}

{{TABEL Berkas bukti di folder PR-03}}

| Isi | Lokasi |
|---|---|
| Status setiap tugas asli di buku | `final/MATRIKS_TUGAS.md` |
| Gate Hari 2 dan readiness gate tiap bab | `final/GATE_HARI2.md`, `final/READINESS_GATES.md` |
| Spesifikasi blok dan requirement | `requirements/HDS.md` |
| Keputusan desain | `requirements/DECISION_RECORD.md` |
| Log, vektor, dan gelombang tiap latihan | `evidence/chapter07` sampai `chapter10` |
| RTL, testbench, dan notebook | `CH07` sampai `CH10` |
| Cara menjalankan ulang semua uji | `README.md` |
