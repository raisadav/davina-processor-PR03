# Pendahuluan

## Tujuan

Hari 1 mencakup Bab 0 sampai 6 pada WBS *Processor Design*. Tujuannya membangun komponen dasar prosesor RISC-V dari spesifikasi, lalu membuktikan bahwa sebuah kata mesin 32 bit dapat memilih operasi ALU yang benar.

Hasil akhirnya adalah rangkaian yang menerima kata seperti `00C283B3`, mengenalinya sebagai `add x7, x5, x12`, membaca kedua register sumber, dan menghasilkan jumlahnya. Alurnya ada pada {{g:datapath}}.

{{GAMBAR datapath|Jalur data hasil Hari 1: dari kata mesin sampai hasil ALU|15.5}}

## Ringkasan hasil

{{TABEL Ringkasan hasil Hari 1}}
{{RINGKAS}}

## Cara verifikasi

Setiap blok melewati urutan yang sama:

1. Harapan ditulis lebih dulu, dari tabel kebenaran, aritmetika integer, atau model Python yang strukturnya berbeda dari RTL.
2. RTL diuji sampai PASS, lalu diperiksa lint (Verilator) dan disintesis generik (Yosys) untuk memastikan tidak ada latch atau loop kombinasional.
3. Satu kesalahan sengaja disisipkan pada salinan RTL. Testbench wajib FAIL. Langkah ini membuktikan bahwa ujinya memang bisa menemukan kesalahan.
4. RTL asli diuji ulang dan harus kembali PASS.

Kesalahan yang disisipkan disebut *mutan* di laporan ini. Daftar lengkapnya ada di Lampiran A.

## Alat

{{TABEL Alat yang dipakai}}

| Alat | Versi | Kegunaan |
|---|---|---|
| Icarus Verilog | 14.0 (devel) | simulasi dan uji mutan |
| Verilator | 5.054 | lint dan assertion temporal (SVA) sebagai simulator kedua |
| Yosys | 0.71 | sintesis generik, pemeriksaan latch dan loop |
| GTKWave | 4.0.0 (pre-alpha) | melihat gelombang |
| GNU RISC-V | GCC 16.1.0 | pemeriksa silang encoding instruksi |
| Python dan Jupyter | 3.12.3 dan 4.6.7 | model acuan dan notebook |

Semua alat berjalan di dalam container Docker. Gambar gelombang di laporan ini adalah tangkapan GTKWave dari simulasi RTL yang lulus. Testbench tidak menetapkan satuan waktu, sehingga label "sec" pada GTKWave berarti satuan waktu simulasi, bukan detik.

# Bab 0: Sebelum Membangun Prosesor

## Eksperimen pertama

Gerbang AND dipakai untuk mencoba seluruh alur kerja pada rangkaian terkecil.

{{TABEL Prediksi gerbang AND dan versi yang sengaja disalahkan menjadi OR}}

| a | b | y (AND) | y (mutan OR) | Terlihat beda |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | tidak |
| 0 | 1 | 0 | 1 | ya, kegagalan pertama |
| 1 | 0 | 0 | 1 | ya |
| 1 | 1 | 1 | 1 | tidak |

{{GAMBAR 00_and|GTKWave: y bernilai 1 hanya ketika a dan b keduanya 1|15.5}}

Prediksinya, uji yang hanya memakai masukan 00 dan 11 akan meloloskan gerbang yang salah. Hasil simulasi mutan sesuai prediksi: `FAIL t=2 a=0 b=1 y=1 expected=0`. Kesimpulannya, uji yang lulus belum berarti apa-apa sebelum terbukti bisa gagal.

## Lingkungan kerja

Lingkungan sudah diperiksa, README berisi cara menjalankan semua uji, dan seluruh regresi lulus saat diulang dari salinan folder yang bersih. Pengulangan itu masih di komputer yang sama; reproduksi oleh rekan belum dilakukan.

# Bab 1: Bit Menjadi Perangkat Keras

## Hasil uji

{{HASIL 1}}

## Unit logika

{{TABEL Tabel kebenaran unit logika (RTL01-001)}}

| a | b | AND | OR | XOR | NOT a | NAND | NOR | XNOR |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |

{{GAMBAR 01_logic|GTKWave: tujuh fungsi logika untuk keempat kombinasi masukan|15.5}}

Unit mask 32 bit (RTL01-002) menerapkan operasi yang sama pada setiap bit. Pada {{g:01_mask}}, `op_i` berjalan 00, 01, 10, 11 dan `result_o` selalu sama dengan `harap`.

{{GAMBAR 01_mask|GTKWave: unit mask 32 bit untuk a = AAAAAAAA dan b = 55555555|15.5}}

## Lebar bit dan tanda bilangan

Soal RTL01-003 memberi lima potongan kode yang tampak benar tetapi salah.

{{TABEL Lima kesalahan lebar dan tanda (RTL01-003)}}

| Kode salah | Yang sebenarnya terjadi | Perbaikan | Nilai yang membongkar |
|---|---|---|---|
| `{1'b0, a_i + b_i}` | penjumlahan tetap 8 bit, carry hilang | `{1'b0,a_i} + {1'b0,b_i}` | 1 + 255 harus 256 |
| `{24'b0, a_i}` | selalu diisi nol | `{{24{a_i[7]}}, a_i}` | pola 80 harus -128 |
| `$signed(a_i) < b_i` | keduanya dianggap unsigned | `$signed` di kedua sisi | 0 < -128 harus salah |
| `(count_i + 1) == 0` | konstanta 32 bit, 15 + 1 = 16 | `(count_i + 4'd1) == 4'd0` | count = 15 |
| `logic [7:0] antara` | hasil kali terpotong 8 bit | `logic [15:0] antara` | 2 x 128 harus 256 |

Lint hanya memperingatkan kesalahan kelima. Empat lainnya lolos tanpa peringatan dan baru terlihat lewat uji nilai batas. Jadi, lint yang bersih bukan bukti bahwa lebar dan tanda sudah benar.

## Instruksi sebagai pola bit

{{TABEL Field dari beberapa kata mesin (ISA01-002)}}
{{CSV chapter01/ISA01-002_fields.csv 6}}

Nilai 12 bit `1111 1111 1101` berarti 4093 bila unsigned dan -3 bila signed. Perluasan tandanya `FFFFFFFD`, dengan nilai yang tetap -3.

## Mini-project: Bitfield Inspector

Modul `edurv32_bitmask` memisahkan bit tertentu dari sebuah kata dan memberi tahu apakah hasilnya nol. Hasil RTL sama dengan notebook pada 240 pasangan kata dan mask. Mutan yang hanya memproses 16 bit gagal pertama kali pada mask `00010000`, tepat satu bit di atas batas yang hilang.

# Bab 2: Logika Kombinasional

## Hasil uji

{{HASIL 2}}

## Mux, decoder, dan comparator

{{GAMBAR 02_lib|GTKWave: pustaka LIB02, decoder 2 ke 4, mux, dan comparator|15.5}}

Pada {{g:02_lib}}, `hot` hanya aktif saat `en` = 1, `y` mengikuti `d0` atau `d1` sesuai `sel`, dan hanya satu dari `eq`, `lt`, `gt` yang bernilai 1.

{{GAMBAR 02_decoder|GTKWave: decoder 5 ke 32 pada index 27 sampai 31|15.5}}

{{GAMBAR 02_priority|GTKWave: priority encoder memilih bit terbesar; valid_o = 0 saat tidak ada permintaan|15.5}}

{{TABEL Kontrak blok Bab 2 dan tanda kegagalannya}}

| Latihan | Kontrak | Tanda kegagalan mutan |
|---|---|---|
| RTL02-001 mux 2 sampai 16 sumber | kode tak terpakai memberi 0 dan tanda galat | 3 sumber, sel = 3: mutan memberi sumber 0 tanpa galat |
| RTL02-002 decoder 5 ke 32 | tepat satu bit aktif bila enable | index 31 muncul di bit 30 |
| RTL02-003 priority encoder | bit terbesar menang | permintaan 00000011: mutan memberi 0, seharusnya 1 |
| RTL02-004 comparator | sama, kurang unsigned, kurang signed | a = 0, b = 80000000: hasil signed dan unsigned harus berbeda |

Pustaka LIB02 juga diuji dengan dua kesalahan struktur, yaitu `default` yang dihapus (menimbulkan latch) dan umpan balik kombinasional. Keduanya gagal di simulasi dan ditolak Yosys.

## Delay jalur

{{TABEL Jalur terlambat dari model delay notebook (NB02-003)}}
{{CSV chapter02/NB02-003_jalur.csv 3}}

Rangkaian pohon lebih cepat daripada rangkaian seri untuk fungsi yang sama. Angka delay ini contoh perhitungan, bukan data teknologi.

## Mini-project: Instruction Field Router

Router mengambil `rs1`, `rs2`, atau `rd` dari kata instruksi lalu mengubahnya menjadi penunjuk register 32 bit.

{{GAMBAR 02_router|GTKWave: router untuk kata 003100B3 (rs1 = 2, rs2 = 3, rd = 1)|15.5}}

Pilihan `sel_i` = 3 tidak sah. Keluaran dipaksa nol dan `illegal_o` menjadi 1, sehingga kesalahan kendali terlihat dan tidak diam-diam memilih register.

# Bab 3: Logika Sekuensial

## Hasil uji

{{HASIL 3}}

Semua blok pada tabel ini, kecuali NP3-GAMBAR31, juga diperiksa dengan assertion temporal di Verilator.

## Register dan pencacah

{{GAMBAR 03_reg|GTKWave: register 32 bit dengan enable dan reset sinkron|15.5}}

Nilai `12345678` bertahan walaupun `d` berubah, karena `enable_i` = 0. Pada {{g:03_reg}}, mulai t = 70 reset dan enable aktif bersamaan, lalu register menjadi nol pada tepi naik berikutnya: reset lebih diutamakan.

{{GAMBAR 03_counter|GTKWave: pencacah 4 bit kembali dari 15 ke 0|15.5}}

{{GAMBAR 03_updown|GTKWave: pencacah naik-turun, wrap di kedua arah dan saat arah berganti|15.5}}

{{GAMBAR 03_sync|GTKWave: sinkronisator dua flip-flop|15.5}}

`async_i` berubah pada t = 22 dan baru terlihat di `sync_o` pada tepi naik kedua (t = 35). Pulsa ini membuktikan latensinya saja. Metastabilitas tidak bisa dibuktikan dengan simulasi RTL.

## Waktu

{{TABEL Anggaran periode clock contoh (NB3-005)}}
{{CSV chapter03/NB3-005_waktu.csv 5}}

Periode minimum 2160 ps setara dengan sekitar 463 MHz. Ini latihan aritmetika, bukan kemampuan silikon.

## Mini-project: Verified Control Sequencer

{{GAMBAR fsm|Diagram state sequencer|14}}

{{GAMBAR 03_seq|GTKWave: satu putaran IDLE, LOAD, EXECUTE, DONE, lalu reset di tengah LOAD|15.5}}

{{TABEL Keluaran tiap state}}

| State | load_enable_o | execute_enable_o | done_o |
|---|---|---|---|
| IDLE (0) | 0 | 0 | 0 |
| LOAD (1) | 1 | 0 | 0 |
| EXECUTE (2) | 0 | 1 | 0 |
| DONE (3) | 0 | 0 | 1 |
| 4 sampai 7 (ilegal) | 0 | 0 | 0 |

Sequencer memakai gaya Moore: keluaran hanya bergantung pada state, jadi masukan yang berubah di tengah siklus tidak menimbulkan glitch. Biayanya, reaksi terlambat satu siklus. Kode 4 sampai 7 dipaksa masuk saat uji dan semuanya kembali ke IDLE.

## Temuan: Gambar 3.1 di buku

{{GAMBAR 03_gambar31|GTKWave: gelombang clk dan d dari Gambar 3.1 dijalankan pada RTL|15.5}}

{{TABEL Nilai q menurut aturan, RTL, dan gambar buku}}

| Tepi naik ke- | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| d saat tepi | 1 | 1 | 0 | 1 |
| q menurut aturan dan RTL | 1 | 1 | 0 | 1 |
| q yang digambar di buku (hal. 86) | 1 | 0 | 1 | 1 |

Buku menyatakan q hanya mengambil d pada tepi naik. Dengan aturan itu, gambar di buku tidak sesuai pada tepi ke-2 dan ke-3. Hasil RTL mengikuti aturannya. Temuan ini perlu dikonfirmasi oleh pembimbing.

## Temuan: reset yang hilang bisa tersembunyi

Tanpa reset, state di simulasi berawal dari X lalu cabang `default` membuatnya tampak pulih sendiri ke IDLE. Di perangkat keras, state awalnya bisa apa saja. Karena itu reset diuji dari setiap state aktif, dan mutan yang mengabaikan reset memang tertangkap di sana.

# Bab 4: Aritmetika dan ALU

## Hasil uji

{{HASIL 4}}

## Penjumlah

Full adder diuji pada 8 kombinasi, dan ripple adder diuji habis untuk lebar 2, 4, dan 8 bit. ADD dan SUB memakai satu penjumlah: untuk SUB, operand B dibalik lalu ditambah 1.

{{TABEL Carry, borrow, dan overflow pada 4 bit (NB4-001)}}
{{CSV chapter04/NB4-001_batas4.csv 7}}

Carry berarti hasil unsigned melewati lebar, sedangkan overflow berarti hasil signed keluar dari jangkauan. Keempat gabungan keduanya muncul dalam uji, jadi salah satunya tidak bisa menggantikan yang lain. Pada SUB, carry = 1 berarti tidak ada borrow.

## Spesifikasi ALU

{{TABEL Sepuluh operasi ALU dan contoh hasilnya}}
{{ALUOPS}}

Kode A sampai F tidak sah: hasil dipaksa nol dan `illegal_o` = 1.

{{KODE CH04/rtl/edurv32_alu.sv|always_comb begin|endcase|Inti ALU: satu penjumlah untuk ADD dan SUB, dengan nilai awal aman}}

{{GAMBAR 04_status|GTKWave: 7FFFFFFF + 1 memunculkan overflow tanpa carry|15.5}}

Pada t = 56, hasil `7FFFFFFF + 1` menjadi `80000000`. Dua bilangan positif menghasilkan nilai negatif, sehingga `overflow_o` = 1, sedangkan `carry_o` tetap 0.

{{GAMBAR 04_ilegal|GTKWave: kode operasi A menghasilkan nol dan illegal_o = 1|15.5}}

## Kesalahan yang tertangkap

{{TABEL Delapan mutan ALU dan kegagalan pertamanya}}
{{MUTAN 4 RTL4-005}}

Pada kolom terakhir, `zncvi` adalah urutan flag zero, negative, carry, overflow, dan illegal.

## Coverage

{{TABEL Coverage vektor ALU (5072 vektor)}}
{{COVERAGE 4}}

## Mini-project: rilis ALU

ALU ini berstatus *release candidate*: spesifikasi, model, uji terarah, uji acak, kode ilegal, invariant, mutan, dan sintesis generik sudah ada. Statusnya belum rilis karena reproduksi oleh rekan belum dilakukan. Interface dan kode operasinya dibekukan untuk bab berikutnya.

# Bab 5: Register File

## Hasil uji

{{HASIL 5}}

## Spesifikasi

Register file berisi 32 register 32 bit, dengan dua port baca kombinasional dan satu port tulis pada tepi naik. x0 selalu nol. Isi register lain sebelum pertama kali ditulis tidak dijamin, karena desain ini sengaja tanpa reset.

{{KODE CH05/rtl/edurv32_regfile.sv|logic [31:0] regs_q|rdata1_o = regs_q[raddr1_i];|Register file: tulis ditahan untuk x0, baca x0 dipaksa nol}}

## Baca dan tulis pada alamat yang sama

{{GAMBAR 05_tabrakan|GTKWave: x5 dibaca dan ditulis pada siklus yang sama|15.5}}

Pada garis penanda (t = 710), x5 masih bernilai lama, `A0A00505`. Nilai `11111111` baru terlihat setelah tepi naik t = 715. Setiap port diperiksa sebelum dan sesudah tepi; tanpa pemeriksaan sebelum tepi, kesalahan write-through akan lolos.

## Register x0

{{GAMBAR 05_x0|GTKWave: DEADBEEF ditulis ke x0, tetapi x0 tetap terbaca nol|15.5}}

## Kesalahan yang tertangkap

{{TABEL Mutan register file dan kegagalan pertamanya}}
{{MUTAN 5 RTL5-004}}

## Coverage

{{TABEL Coverage register file (1074 siklus) dan gabungannya dengan ALU}}
{{COVERAGE 5}}

## Mini-project: register file dan ALU

{{GAMBAR 05_slice|GTKWave: operand dari register file langsung masuk ke ALU (operasi ADD)|15.5}}

{{TABEL Contoh jejak operasi (ISA5-003)}}
{{CSV chapter05/ISA5-003_jejak.csv 4}}

Semua pasangan register awal diuji untuk sepuluh operasi dan hasilnya sama dengan model ALU Bab 4. Perilaku ALU tidak berubah setelah digabungkan.

# Bab 6: Encoding dan Decode Instruksi

## Hasil uji

{{HASIL 6}}

## Mengambil field

{{TABEL Dekode kata 00C283B3 secara manual}}

| Field | Bit | Nilai biner | Arti |
|---|---|---|---|
| funct7 | [31:25] | 0000000 | bentuk dasar (ADD) |
| rs2 | [24:20] | 01100 | x12 |
| rs1 | [19:15] | 00101 | x5 |
| funct3 | [14:12] | 000 | ADD atau SUB |
| rd | [11:7] | 00111 | x7 |
| opcode | [6:0] | 0110011 | OP (tipe R) |

Jadi kata ini adalah `add x7, x5, x12`. Mengubah bit 30 saja menghasilkan `40C283B3`, yaitu `sub x7, x5, x12`.

{{GAMBAR 06_field|GTKWave: field dari sembilan kata mesin; kata 1 dan 2 hanya berbeda pada funct7|15.5}}

Posisi rd, rs1, dan rs2 sama di setiap format yang memilikinya. Pada format lain, bit yang sama bisa berarti immediate, misalnya nilai 4 pada kolom rd untuk kata store `00112223`.

## Immediate

{{TABEL Nilai batas immediate (NB6-002)}}
{{IMM}}

{{GAMBAR 06_imm|GTKWave: immediate format B dari -4096 sampai 4092; imm_o sama dengan harapan h|15.5}}

## Memilih operasi ALU

{{TABEL Peta decode; angka dalam kurung adalah kode ALU}}

| funct3 | OP, funct7 = 0000000 | OP, funct7 = 0100000 | OP-IMM |
|---|---|---|---|
| 000 | ADD (0) | SUB (1) | ADDI (0) |
| 001 | SLL (5) | ilegal | SLLI (5) bila funct7 = 0000000 |
| 010 | SLT (8) | ilegal | SLTI (8) |
| 011 | SLTU (9) | ilegal | SLTIU (9) |
| 100 | XOR (4) | ilegal | XORI (4) |
| 101 | SRL (6) | SRA (7) | SRLI (6) atau SRAI (7) |
| 110 | OR (3) | ilegal | ORI (3) |
| 111 | AND (2) | ilegal | ANDI (2) |

Bentuk funct7 lainnya pada OP selalu ilegal. Seluruh 1024 kombinasi funct3 dan funct7 diuji untuk masing-masing opcode, tanpa satu pun perbedaan.

## Mini-project: dari kata mesin ke hasil ALU

{{TABEL Jejak eksekusi kata mesin (RTL6-005); data dan hasil dalam heksadesimal}}
{{JEJAK}}

{{GAMBAR 06_slice|GTKWave: kata mesin memilih operasi ALU|15.5}}

`rd` hanya informasi. Belum ada yang ditulis kembali ke register di bab ini; register diisi oleh testbench.

## Pemeriksaan silang dengan GNU

Sebanyak 914 instruksi dikodekan oleh model Python, lalu dibandingkan dengan GNU assembler. Tidak ada perbedaan. Opsi target berpengaruh: `mul` ditolak pada `rv32i`, dan pada `rv32ic` instruksi `addi x1, x1, 1` berubah menjadi bentuk 16 bit.

## Kesalahan yang tertangkap

{{TABEL Mutan decoder dan integrasi beserta kegagalan pertamanya}}
{{MUTAN 6 RTL6-003 RTL6-005}}

## Coverage

{{TABEL Coverage encoding dan decode}}
{{COVERAGE 6}}

# Penutup

## Kesimpulan

- Komponen dasar dari gerbang logika sampai decoder selesai dibangun dari spesifikasi dan lulus semua uji fungsional.
- Kata mesin tipe R memilih operasi ALU yang benar untuk kesepuluh operasi.
- Semua kesalahan yang sengaja disisipkan tertangkap, jadi uji yang lulus memang bermakna.
- Tidak ada *challenge* pada Bab 0 sampai 6. Satu-satunya ada di Bab 12 dan termasuk Hari 3.

## Batas klaim

Yang terbukti hanya perilaku fungsional pada vektor yang tercatat dan sintesis generik tanpa latch atau loop. Laporan ini tidak mengklaim prosesor lengkap, penulisan balik ke register, PC, memori, RV32IMAC, FPGA, timing, ASIC, atau GDSII.

## Penggunaan AI

RTL, testbench, model, notebook, dan naskah laporan ini dibuat dengan bantuan AI (Claude) berdasarkan WBS dan buku. Karena model dan RTL berasal dari pihak yang sama, risikonya dikurangi dengan mutan, simulator kedua, dan pemeriksaan silang GNU. Keputusan desain masih perlu ditinjau dan disetujui.

## Yang belum selesai

{{TABEL Pekerjaan yang masih terbuka}}

| Pekerjaan | Yang dibutuhkan |
|---|---|
| Lembar prediksi dan 146 pernyataan confidence check | diisi sendiri |
| Demonstrasi tanpa AI | latihan dan demonstrasi langsung |
| Persetujuan keputusan desain (ADR) | tinjauan sendiri dan pembimbing |
| Commit baseline di git | dilakukan dengan identitas sendiri |
| Reproduksi oleh rekan | orang dan komputer lain |
| Colab, repositori, RTL baseline resmi, dan board FPGA | jawaban pembimbing |

# Lampiran A: Daftar Kesalahan yang Disisipkan {.lampiran}

Setiap baris adalah satu mutan. Semuanya tertangkap: testbench memberi FAIL pada versi yang salah dan PASS pada RTL asli.

{{TABEL Seluruh mutan Hari 1}}
{{SEMUAMUTAN}}

# Lampiran B: Letak Bukti {.lampiran}

{{TABEL Berkas bukti di folder PR-03}}

| Isi | Lokasi |
|---|---|
| Status setiap tugas asli di buku | `final/MATRIKS_TUGAS.md` |
| Readiness gate tiap bab | `final/READINESS_GATES.md` |
| Spesifikasi blok dan requirement | `requirements/HDS.md` |
| Keputusan desain | `requirements/DECISION_RECORD.md` |
| Log, vektor, dan gelombang tiap latihan | `evidence/chapter00` sampai `chapter06` |
| RTL, testbench, dan notebook | `CH00` sampai `CH06` |
| Cara menjalankan ulang semua uji | `README.md` |
