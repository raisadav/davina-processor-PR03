# Jawaban Bab 13: prosesor multi-cycle (PR-D3.13)

| Item | Status | Bukti |
|---|---|---|
| NB13-001 sampai 004 | DONE | [notebook](notebook/NB_CH13.ipynb), CSV di [evidence/chapter13](../evidence/chapter13/) |
| RTL13-001 sampai 005 | DONE | log per ID di [evidence/chapter13](../evidence/chapter13/) |
| ISA13-001 sampai 005 | DONE | [ISA13_GNU_SPIKE.log](../evidence/chapter13/ISA13_GNU_SPIKE.log), [fase](../evidence/chapter13/ISA13_fase.csv) |
| Functional Evidence Package, regresi rilis | DONE, 11 isi | [RTL13-RILIS.log](../evidence/chapter13/RTL13-RILIS.log) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Yang berubah dan yang tidak

Arti instruksi tidak berubah. Yang berubah hanya kapan pekerjaannya dilakukan. `add x10, x5, x6` memberi hasil yang sama di Bab 11 dan di sini, tetapi di sini butuh empat siklus.

| Fase | Pekerjaan | Yang ditangkap |
|---|---|---|
| FETCH | ambil instruksi | instr_q, instr_pc_q |
| DECODE | baca register, bentuk immediate | a_q, b_q, imm_q |
| EXECUTE | ALU, syarat cabang, calon PC | exec_q, cond_q, next_pc_q |
| MEMORY | hanya load dan store | mdr_q (load) |
| COMMIT | satu-satunya tempat register, memori, dan PC berubah | tidak ada |

| Kelas | Jalan | Siklus |
|---|---|---|
| ALU, LUI, AUIPC, branch, JAL, JALR | F D X C | 4 |
| load, store | F D X M C | 5 |
| ditolak di DECODE | F D C | 3 |

Load atau store dengan alamat tidak rata tetap 5 siklus, karena alamatnya baru diketahui sesudah EXECUTE. Target lompatan yang tidak rata tetap 4 siklus.

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB13-001 | umur sebuah nilai | penjelajah fase | Python | ADD, LOAD, STORE, BRANCH, JAL | tandai tangkap dan pakai | setiap nilai punya penyimpan | NB13-001_umur_nilai.csv |
| NB13-002 | setara di batas commit | pembanding dua organisasi | Python | jejak RTL dan model | sejajarkan nomor commit | semua sama; kasus rusak ketahuan | NB13-002_setara.csv |
| NB13-003 | CPI bukan kecepatan | penjelajah CPI | Python | porsi memori, periode asumsi | sapu | urutan bisa terbalik | NB13-003_cpi.csv |
| NB13-004 | prediksi divergensi | 13 mutan | Python | log RTL13-005 | bandingkan prediksi | semua bisa dijelaskan | NB13-004_mutasi.csv |
| RTL13-001 | kendali berurutan | kontroler fase | Icarus, Verilator, Yosys | semua transisi, semua kode state | habis | F D X (M) C | RTL13-001.log |
| RTL13-002 | menahan instruksi dan operand | register FETCH dan DECODE | Icarus, Verilator, Yosys | 1500 siklus acak | bandingkan | hanya berubah di fasenya | RTL13-002.log |
| RTL13-003 | menahan hasil | register EXECUTE dan MEMORY | Icarus, Verilator, Yosys | 1500 siklus acak | bandingkan | bertahan sampai COMMIT | RTL13-003.log |
| RTL13-004 | satu pintu efek | gerbang commit | Icarus, Verilator, Yosys | 16 kombinasi | habis | tidak ada efek sebelum COMMIT | RTL13-004.log |
| RTL13-005 | integrasi waktu | inti multi-cycle | Icarus, Verilator, SVA | program A, B, C, batas, acak | dua pembanding | arti sama, fase sesuai | RTL13-005.log |
| ISA13-001 | arti tetap, waktu beda | satu ADD | GNU, Spike, RTL | `add x3, x1, x2` | dua jejak | 1 siklus dan 4 siklus, hasil sama | ISA13_fase.csv |
| ISA13-002 | data load sebelum commit | LB, LBU, LH, LHU, LW | GNU, Spike, RTL | word memori | jejak fase | data ditangkap di MEMORY | ISA13_fase.csv |
| ISA13-003 | store di COMMIT | store | GNU, Spike, RTL | store sah dan tidak rata | jejak, mutan store dini | tulis hanya di COMMIT | ISA13_fase.csv, RTL13-005 M3 |
| ISA13-004 | calon target bukan PC | branch | GNU, Spike, RTL | diambil, tidak, tidak rata | jejak PC | PC berubah hanya di COMMIT | ISA13_fase.csv |
| ISA13-005 | menolak juga perilaku | deferred dan illegal | Python, RTL | satu masing-masing | jejak | 3 siklus, tanpa efek | ISA13_fase.csv |

## Hitungan CPI

Contoh buku: 70% instruksi biasa, 30% load dan store. CPI = 0,7 x 4 + 0,3 x 5 = 2,8 + 1,5 = **4,3**.

Regresi rilis: 858 instruksi x 3 siklus + 6.417 x 4 + 2.023 x 5 = 2.574 + 25.668 + 10.115 = **38.357 siklus** untuk 9.298 instruksi, CPI **4,13**. RTL mengukur angka yang sama.

CPI lebih besar tidak otomatis berarti lebih lambat. Waktu = jumlah instruksi x CPI x periode clock, dan periode clock belum pernah diukur di paket ini. Jadi tidak ada klaim siapa yang lebih cepat.

## Dua pembanding

| Pembanding | Pertanyaannya | Yang tidak ia ketahui |
|---|---|---|
| model arsitektur Bab 11 | apakah hasilnya benar? | berapa siklus |
| model jadwal | apakah fasenya benar? | arti instruksi |

Mutan M3 menunjukkan gunanya. Store yang menulis di MEMORY memberi isi memori akhir yang **benar**, hanya terlalu cepat satu siklus. Model arsitektur tidak bisa melihatnya; pemeriksa waktu bisa.

## Kontrak di buku yang saling berbeda

Listing 13.3 di buku mengirim kode state yang tidak dikenal langsung ke COMMIT. HDS-MC-045 meminta kejadian itu dilaporkan. Kalau listing diikuti apa adanya, prosesor akan commit tanpa memberi tahu ada yang salah (RTL13-005 M13). Proyek mengikuti HDS: semua enable dimatikan, lalu COMMIT dengan tanda illegal (ADR-MC-003).

## Functional Evidence Package

| No | Isi | Letak |
|---|---|---|
| 1 | arsitektur dan HDS | [HDS](../requirements/HDS.md), HDS-MC |
| 2 | model arsitektur | `CH11/model/arsitektur.py` |
| 3 | model jadwal | `model/jadwal_mc.py` |
| 4 | RTL kontroler dan register sementara | `rtl/` |
| 5 | log terarah dan acak | RTL13-005.log, RTL13-RILIS.log |
| 6 | assertion | RTL13-005_sva.log |
| 7 | coverage state dan transisi | RTL13-RILIS_coverage.csv |
| 8 | PASS, FAIL, PASS | 29 mutan |
| 9 | divergensi pertama dan akar masalah | log, catatan di bawah |
| 10 | versi alat, perintah, seed | kepala setiap log |
| 11 | batas dan keputusan yang ditunda | bagian Batasan |

## Salah paham yang diluruskan (Tabel 13.18)

| Kalimat yang keliru | Yang benar |
|---|---|
| multi-cycle mengubah ISA | artinya tetap, jadwalnya berubah |
| siklus lebih banyak berarti lebih lambat | butuh periode clock |
| nilai akhir benar berarti waktunya benar | M3 membantahnya |
| nama state membuktikan arsitektur | state ada karena ada nilai yang harus disimpan |
| semua register sementara harus di-reset | yang perlu hanya kendali; isi yang belum sah tidak dipakai |
| ada MEMORY berarti ada handshake bus | port tetap milik Bab 10 |
| model acuan harus mengikuti FSM | tidak, supaya tidak ikut salah |
| store boleh menulis begitu datanya siap | status akhirnya belum diketahui |

## Catatan akar masalah: x2 menerima 5, bukan 7

- **Tanda:** `addi x2, x0, 7` membuat x2 = 5 sesudah EXECUTE (RTL13-005 M2).
- **Yang tetap benar:** ALU menghitung 7.
- **Divergensi pertama:** baris 1, sesudah EXECUTE. Baris 0 tidak memperlihatkannya, karena yang tertulis nol ke register yang memang nol.
- **Akar masalah:** register ditulis di EXECUTE, ketika `exec_q` masih berisi hasil instruksi sebelumnya.
- **Requirement yang dilanggar:** HDS-MC-021.
- **Perbaikan:** tulis register hanya saat COMMIT.
- **Regresi:** RTL13-004 dan RTL13-005; RTL asli lulus lagi.

## Batasan

- Satu instruksi saja yang aktif. Ini belum pipeline.
- Memori masih menjawab seketika. Penungguan hanya diuji pada kontroler (RTL13-001 M4).
- Belum ada trap, interrupt, bus, FPGA, dan timing.
