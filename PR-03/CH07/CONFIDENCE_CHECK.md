# Confidence check Bab 07: program counter dan alur kontrol

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa PC adalah state arsitektural, bukan sekadar pencacah | PC mengingat instruksi mana yang sedang berjalan. Nilai berikutnya bisa PC+4, target cabang, atau target lompatan. | [x] |
| 2 | menurunkan transisi bawaan PC+4 | Satu instruksi RV32I = 32 bit = 4 byte, dan alamat dihitung per byte. | [x] |
| 3 | membedakan empat sumber next PC | Urut: PC+4. Cabang: PC + imm B bila benar. JAL: PC + imm J. JALR: rs1 + imm I. | [x] |
| 4 | menyebut enam kondisi cabang | BEQ sama, BNE beda, BLT dan BGE signed, BLTU dan BGEU unsigned. | [x] |
| 5 | menjelaskan mengapa ada versi signed dan unsigned | FFFFFFFF berarti -1 atau 4.294.967.295. Urutannya berbalik bila bit 31 kedua operand berbeda. | [x] |
| 6 | menghitung target cabang yang diambil | PC sekarang + imm B. Contoh 0x100 - 8 = 0xF8. Dasarnya bukan PC+4. | [x] |
| 7 | menghitung target dan link JAL terpisah | PC 0x200, imm 0x20: target 0x220, link 0x204. | [x] |
| 8 | menghitung target JALR dan menolkan bit 0 | 0x1001 + 4 = 0x1005, menjadi 0x1004. | [x] |
| 9 | menjelaskan mengapa misaligned dilaporkan tanpa klaim trap | Bab 7 hanya punya sinyal bukti dan menahan PC. mepc, mcause, dan lompat ke handler ada di Bab 25. | [x] |
| 10 | membela reset PC, tetapi register file tanpa reset | Program harus mulai di alamat pasti. ISA tidak menjanjikan nilai awal register. | [x] |
| 11 | menulis oracle Python yang independen | Dihitung dari integer dan aturan ISA, tidak menyalin struktur RTL (control_flow_model.py). | [ ] |
| 12 | membuat PC, pembanding cabang, dan logika next PC | Tiga modul: satu register dan dua blok kombinasional tanpa latch. | [ ] |
| 13 | menulis uji terarah diambil dan tidak diambil | Tiap relasi punya kasus benar dan salah; RTL7-002. | [ ] |
| 14 | membuat perbandingan acak dengan seed | Seed dicatat di log, jadi kegagalan bisa diulang. | [ ] |
| 15 | menulis invariant PC+4, link, redirect, dan bit 0 JALR | control_flow_invariants.sv dan sva_pc.sv. | [ ] |
| 16 | memasang dan mendeteksi enam jenis defect | Increment, dasar target, signedness, bit 0 JALR, link, dan kelas ganda: semua gagal di RTL7-003 atau RTL7-005. | [ ] |
| 17 | menggabungkan Bab 6, 5, dan 7 tanpa mengubah antarmuka beku | Berkas lama dipakai langsung; hash-nya tercatat di log. | [ ] |
| 18 | menunjuk kandidat jalur waktu baru | Register file, pembanding, mux next PC, setup PC. Belum ada STA. | [ ] |
| 19 | meninjau RTL buatan AI terhadap HDS | Tiap keputusan ditanya: requirement mana, dan uji mana yang gagal bila salah. | [ ] |
| 20 | menyatakan apa yang terbukti dan yang belum | Terbukti: perilaku fungsional pada vektor yang tercatat. Belum: datapath, trap, sintesis nyata, STA. | [ ] |

Catatan 2026-12-31: tanda `[x]` adalah pernyataan diri Davina, belum diuji mentor. Nomor lain belum dinilai.
