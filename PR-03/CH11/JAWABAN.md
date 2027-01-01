# Jawaban Bab 11: inti single-cycle lengkap (PR-D3.11)

| Item | Status | Bukti |
|---|---|---|
| NB11-001 sampai 004 | DONE | [notebook](notebook/NB_CH11.ipynb), CSV di [evidence/chapter11](../evidence/chapter11/) |
| RTL11-001 sampai 005 | DONE | log per ID di [evidence/chapter11](../evidence/chapter11/) |
| ISA11-001 sampai 005 | DONE | [ISA11_GNU_SPIKE.log](../evidence/chapter11/ISA11_GNU_SPIKE.log), notebook |
| Mini-project Whole-Core Evidence Package | DONE, 11 isi paket | [MP11-CORE.log](../evidence/chapter11/MP11-CORE.log), [isi paket](../evidence/chapter11/MP11_isi_paket.csv) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Arti "lengkap" di bab ini

Lengkap berarti prosesor mengambil instruksinya sendiri dari memori, memutuskan sendiri jalurnya, lalu mengubah register, memori, dan PC tanpa bantuan testbench. Ini **bukan** RV32I lengkap: 37 instruksi dijalankan, sedangkan FENCE, ECALL, dan EBREAK dikenali tetapi ditunda.

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB11-001 | satu instruksi, satu perubahan state | tabel langkah state | Python | satu wakil tiap kelas dan status | hitung tangan, jalankan model | tepat satu status; yang ditolak tanpa efek | NB11-001_state_step.csv |
| NB11-002 | berhenti di beda pertama | pembanding jejak | Python | jejak benar, jejak rusak satu baris | bandingkan, perbaiki | siklus, PC, field, harapan, kenyataan | NB11-002_pembanding.csv |
| NB11-003 | program sebagai riwayat | jalankan program A, B, C | Python | kata mesin A, B, C | prediksi, jalankan | sama dengan hitungan tangan | NB11-003_program.csv |
| NB11-004 | acak tetapi bisa diulang | pembangkit program | Python | lima seed, 10 sampai 50 instruksi | batasi alamat dan target | seed sama, program sama, jejak berhingga | NB11-004_manifest.csv |
| RTL11-001 | satu status akhir | penyusun status | Icarus, Verilator, Yosys | 112 kombinasi sah | bandingkan habis | lima status saling meniadakan | RTL11-001.log |
| RTL11-002 | satu izin untuk semua efek | penyusun commit | Icarus, Verilator, Yosys | kombinasi sumber dan status | bandingkan | tanpa izin, tanpa tulis | RTL11-002_tabel.csv |
| RTL11-003 | menyambung blok beku | inti lengkap | Icarus, Verilator, Yosys | program A | compile, smoke, cek hash | PC mulai 0, hash blok lama tetap | RTL11-003_smoke.csv |
| RTL11-004 | program sebagai uji | testbench mandiri | Icarus, Verilator | program A, B, C | bandingkan per baris | semua baris sama | RTL11-004_dut.csv |
| RTL11-005 | kepekaan uji | kampanye mutan | Icarus, Verilator, SVA | 13 mutan | satu per satu, lalu repair | setiap mutan gagal di tempat yang diprediksi | RTL11-005.log |
| ISA11-001 | ketergantungan register | program A | GNU, Spike | A | susun, bandingkan | x1 sampai x5 = 5, 7, 12, 7, 0 | ISA11_GNU_SPIKE.csv |
| ISA11-002 | pulang-pergi memori | program B | GNU, Spike | B, alamat 0x40 | peta byte, bandingkan | byte 44 33 22 11 | ISA11_GNU_SPIKE.csv |
| ISA11-003 | riwayat PC | program C | GNU, Spike | C | tulis daftar PC | dua kali belok, x5 = 0x10, x7 = 7 | ISA11_GNU_SPIKE.csv |
| ISA11-004 | sah tetapi belum didukung | FENCE, ECALL, kata cacat | Python, RTL | satu per satu | amati tiga siklus | deferred dan illegal berbeda, PC diam | ISA11-004_005_berhenti.csv |
| ISA11-005 | sah, tetapi alamatnya ditolak | `lw` dan `jal` tidak rata | Python, RTL | `lw x10, 2(x7)`, `jal x1, .+6` | buktikan encoding sah | access dan target misaligned terpisah | ISA11-004_005_berhenti.csv |

Perintah: `python3 tools/regresi.py --id <ID>` dan `python3 tools/isa_hari3.py`.

## Hitungan tangan

**Program A.** x1 = 5, x2 = 7, x3 = 5 + 7 = 12, x4 = 12 - 5 = 7, x5 = 7 xor 7 = 0. Nilai x5 = 0 mudah menipu, karena register yang belum pernah ditulis juga bisa bernilai nol. Karena itu yang dibandingkan jejak tiap baris, bukan isi akhir register.

**Program B.** `lui x2, 0x11223` memberi 11223000. Ditambah 0x344 menjadi 11223344. `sw x2, 0(x1)` menyimpannya di 0x40.

| Alamat | 0x40 | 0x41 | 0x42 | 0x43 |
|---|---|---|---|---|
| Byte | 44 | 33 | 22 | 11 |

`lb` di 0x40 memberi 00000044 (bit tertinggi 44 adalah 0). `lbu` di 0x43 memberi 11. `lh` di 0x42 memberi 1122. `lw` memberi 11223344 lagi. `lw x0` tetap membaca memori, hasilnya dibuang.

**Program C.** Daftar PC: 0, 4, 8, 4, 8, 4, 8, C, 14. Loop berjalan tiga kali, jadi `bne` berbelok dua kali dan lewat sekali. `jal` di 0xC menyimpan 0x10 ke x5 lalu melompat ke 0x14. Instruksi di 0x10 (`addi x6, x0, 99`) tidak pernah dijalankan.

## Kapan sebuah instruksi boleh mengubah sesuatu

| Keadaan | Register | Memori | PC |
|---|---|---|---|
| diterima | menurut kelasnya | hanya store | calon berikutnya dari Bab 7 |
| deferred atau illegal | ditahan | ditahan | ditahan |
| alamat data tidak rata | ditahan | ditahan, tidak membaca juga | ditahan |
| target lompatan tidak rata | ditahan | tidak dipakai | ditahan |
| selama reset | ditahan | ditahan | 0 |

Berhenti di tempat **bukan** trap. Trap menyimpan alamat dan sebabnya, lalu pindah ke program penangan. Di sini tidak ada yang disimpan dan tidak ada yang melanjutkan. Trap ada di Bab 25.

## Mini-project: sebelas isi paket

| No | Isi yang diminta | Letak |
|---|---|---|
| 1 | manifest sumber beku Bab 4 sampai 10 | [RINGKASAN](../evidence/RINGKASAN.md), SHA-256 per berkas |
| 2 | pandangan arsitektur dan HDS-CORE-001 sampai 040 | [DIAGRAM](DIAGRAM.md), [HDS](../requirements/HDS.md) |
| 3 | model langkah independen | `model/arsitektur.py` |
| 4 | RTL top-level dan model memori | `rtl/edurv32_singlecycle_core.sv`, `tb/edurv32_imem_model.sv`, `tb/edurv32_dmem_model.sv` |
| 5 | minimal tiga program terarah | A, B, C, ditambah program batas dan program berhenti |
| 6 | jejak acuan dan jejak RTL | NB11-003_program.csv, RTL11-004_dut.csv |
| 7 | ringkasan assertion dan coverage | RTL11-005_sva.log, MP11-CORE_coverage.csv |
| 8 | minimal delapan cacat terdeteksi | 13 di RTL11-005 |
| 9 | diagnosis divergensi pertama | RTL11-005.log |
| 10 | regresi bersih terakhir dan hash | MP11-CORE.log, RINGKASAN |
| 11 | pernyataan batas | [GATE_HARI3](../final/GATE_HARI3.md) |

Regresi rilis menjalankan 9.298 instruksi dan membandingkan semuanya. Semua 37 instruksi muncul, dan tidak ada bin coverage wajib yang kosong.

## Keputusan yang berlaku sementara (Tabel 11.16)

| Keputusan | Sekarang | Ditinjau lagi di |
|---|---|---|
| waktu | satu instruksi per siklus yang panjang | Bab 13 |
| memori | menjawab di siklus yang sama | Bab 13 dan 23 |
| instruksi yang tidak tertangani | berhenti di tempat | Bab 25 |
| profil | 37 instruksi | saat FENCE dan SYSTEM dikerjakan |
| writeback | kode 3 cadangan, load lewat mux kedua | perubahan terkendali |
| port jejak | keluaran untuk verifikasi | arsitektur debug |
| blok Bab 4 sampai 10 | beku | ADR dan regresi penuh |

## Salah paham yang diluruskan (Tabel 11.17)

| Kalimat yang keliru | Mengapa keliru |
|---|---|
| semua blok lulus, jadi intinya pasti benar | mutan M4 dan M5 hanya merusak sambungan; blok di kedua sisinya tetap benar |
| lengkap berarti semua RV32I | 37 dari 40 |
| cukup melihat nilai akhir | program A berakhir dengan x5 = 0, sama dengan register kosong |
| load butuh kode writeback 3 | tidak, mux kedua sudah cukup (M4) |
| instruksi deferred lewati saja | program berjalan salah tanpa tanda (M10) |
| target tidak rata berarti instruksi illegal | encoding-nya sah, alamatnya yang ditolak (M8) |
| satu program demo membuktikan prosesor | tidak menyentuh kasus batas |
| satu siklus berarti cepat | satu siklusnya sepanjang jalur terpanjang |

## Catatan akar masalah: instruksi di alamat 0 selama reset

- **Tanda:** x1 berubah dari 0 menjadi 5 ketika reset masih aktif (RTL11-005 M2).
- **Yang tetap benar:** PC tetap 0, decode benar, hasil ALU benar.
- **Divergensi pertama:** siklus reset, sebelum ada satu pun commit yang sah.
- **Akar masalah:** memori sudah menampilkan instruksi di alamat 0, dan izin tulis tidak melihat reset.
- **Requirement yang dilanggar:** HDS-CORE-019 dan 022.
- **Perbaikan:** status *supported* ikut melihat reset (ADR-CORE-001). Ini menutup batasan yang dicatat di Bab 10.
- **Regresi:** RTL11-001 M5, RTL11-003 M2, RTL11-005 M2, M3, M13; RTL asli lulus lagi.

## Batasan

- Memori menjawab di siklus yang sama. SRAM nyata tidak begitu; lihat SYS12-005.
- Belum ada FENCE, ECALL, EBREAK, CSR, trap, dan bus.
- Belum ada STA, jadi panjang satu siklus belum diketahui.
