# Confidence check Bab 08: datapath satu siklus

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | membedakan datapath dan kontrol | Datapath: jalur yang dilewati data. Kontrol: yang memilih jalurnya. | [x] |
| 2 | menjelaskan arti satu siklus | Satu instruksi menyelesaikan satu perubahan state di antara dua tepi clock. Delay tetap ada. | [x] |
| 3 | menurunkan mengapa ADD dan ADDI memakai sumber B berbeda | Operasinya sama-sama ADD; B berasal dari rs2 atau immediate. | [x] |
| 4 | menjelaskan mengapa AUIPC butuh PC di ALU-A | Hasilnya PC + immediate U. | [x] |
| 5 | menjelaskan mengapa link butuh sumber writeback sendiri | Link = PC+4, bukan hasil ALU dan bukan target. | [x] |
| 6 | menjelaskan mengapa LUI bisa langsung menulis immediate | Nilainya sudah jadi dari immediate generator; tidak ada yang dihitung. | [x] |
| 7 | menyebut seluruh kode selector | A: 0 rs1, 1 PC, 2-3 ilegal. B: 0 rs2, 1 imm. WB: 0 ALU, 1 PC+4, 2 imm, 3 ilegal. | [ ] |
| 8 | membedakan field ISA dari kontrol internal | Field ada di kata mesin dan sama untuk semua prosesor. Selector adalah keputusan proyek. | [ ] |
| 9 | menulis dan membela HDS-DP-001 sampai 017 | Lihat requirements/HDS.md; tiap baris punya uji di KETERLACAKAN.md. | [ ] |
| 10 | membuat oracle rute tanpa menyalin mux | Oracle memakai tabel sumber dan arti kelas instruksi; NB8-002, 10.000 transaksi. | [ ] |
| 11 | membuat selector yang bisa disintesis dan pasti saat ilegal | Kode ilegal: keluaran nol dan illegal_o = 1. | [ ] |
| 12 | menggabungkan register file dan ALU tanpa mengubahnya | Dua modul beku dipakai apa adanya di edurv32_single_cycle_datapath. | [ ] |
| 13 | menjelaskan perilaku rd = rs1 atau rs2 | Nilai lama dibaca sebelum tepi; nilai baru muncul sesudahnya. add x5,x5,x12: 7 lalu 18. | [x] |
| 14 | menulis uji terarah untuk semua rute | OP, OP-IMM, AUIPC, LUI, dan link ada di RTL8-004. | [ ] |
| 15 | membuat scoreboard acak untuk nilai antara dan nilai commit | RTL8-005 membandingkan operand, ALU, writeback, dan register sesudah tepi. | [ ] |
| 16 | menulis assertion rute dan coverage silang | sva_datapath.sv; coverage: rute x tulis x alias. | [ ] |
| 17 | memasang dan mendeteksi defect mux, writeback, link, dan alias | Sepuluh mutan RTL8-005, semuanya gagal. | [ ] |
| 18 | menahan commit saat kontrol ilegal dan menjelaskan batasnya | ADR-DP-001. Ini kebijakan sementara sampai ada legalitas penuh dan trap. | [ ] |
| 19 | menunjuk jalur waktu tanpa klaim STA | Baca register, mux, ALU, mux WB, setup. Angka NB8-004 hipotetis. | [ ] |
| 20 | menjelaskan mengapa load/store tetap di Bab 10 | Alamat bisa dihitung ALU, tetapi belum ada port memori, strobe, dan data baca. | [x] |
| 21 | meninjau RTL buatan AI terhadap antarmuka beku | Cek nomor kode, port, dan apakah ada salinan logika x0 atau ALU baru. | [ ] |
| 22 | menyatakan apa yang terbukti dan yang belum | Terbukti: rute dan commit. Belum: kontrol otomatis, memori, trap, timing. | [ ] |

Catatan 2026-12-31: tanda `[x]` adalah pernyataan diri Davina, belum diuji mentor. Dinyatakan masih ragu: nomor 8. Nomor lain belum dinilai.
