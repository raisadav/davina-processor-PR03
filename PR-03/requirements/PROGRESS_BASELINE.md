# Progress baseline

| Paket WBS | Isi | Status teknis | Menunggu Davina |
|---|---|---|---|
| PR-D1.00 | metode, alat, gerbang pertama | DONE | commit baseline, confidence check |
| PR-D1.01 | bit dan logika | DONE | prediksi, confidence check |
| PR-D1.02 | kombinasional | DONE | prediksi, confidence check |
| PR-D1.03 | sekuensial | DONE | prediksi, confidence check |
| PR-D1.04 | ALU | DONE | prediksi, confidence check, reproduksi rekan |
| PR-D1.05 | register file | DONE | prediksi, confidence check, reproduksi rekan |
| PR-D1.06 | decode | DONE | prediksi, confidence check, reproduksi rekan |
| PR-D2.07 | program counter dan alur kontrol | DONE | confidence check |
| PR-D2.08 | datapath satu siklus | DONE | confidence check |
| PR-D2.09 | kontrol dan eksekusi RV32I non-memori | DONE | confidence check, reproduksi rekan |
| PR-D2.10 | load, store, antarmuka memori | DONE | confidence check, reproduksi rekan |
| PR-D3.11 | inti single-cycle lengkap | DONE | prediksi, confidence check, reproduksi rekan |
| PR-D3.12 | dokumen, requirement, keterlacakan | DONE | pembelaan lisan, tinjauan manusia |
| PR-D3.13 | inti multi-cycle | DONE | prediksi, confidence check, reproduksi rekan |
| PR-D3.14 | pipeline lima tahap, bebas hazard | DONE | prediksi, confidence check, reproduksi rekan |
| Hari 4 | Bab 15 sampai 18 | NOT RUN | |

**Yang sudah bisa dilakukan EduRV-32:** menerima satu kata mesin, mengambil field dan immediate, membaca dua register, dan menghitung hasil sepuluh operasi. Sejak Hari 2: memilih instruksi berikutnya, menulis hasil ke rd, dan menjalankan load dan store pada memori pengajaran tanpa wait state.

Sejak Hari 3: mengambil program sendiri dari memori dan menjalankannya sampai selesai, dalam tiga organisasi yang memberi hasil sama: single-cycle, multi-cycle, dan pipeline lima tahap.

**Yang belum ada:** penanganan data hazard dan control hazard di pipeline (Bab 15, 16), FENCE, ECALL, EBREAK, CSR, trap, bus, dan timing. Ketiga inti menjalankan 37 dari 40 instruksi dasar RV32I di simulasi; belum boleh disebut RV32I lengkap.

## Kemajuan per bab

| Bab | Diwarisi | Kemampuan baru | Belum ada |
|---|---|---|---|
| 1 | metode bukti Bab 0 | arti bit, lebar, signedness, fungsi Boolean teruji | pemilihan jalur, state |
| 2 | gerbang dan representasi | mux, decoder, prioritas, comparator, router field | ingatan antar-siklus |
| 3 | pustaka kombinasional | register, pencacah, FSM, sinkronisator, uji temporal | komputasi 32 bit |
| 4 | bit, mux, disiplin waktu | sepuluh operasi ALU dan status | operand yang tersimpan |
| 5 | ALU beku | 32 register, dua baca, satu tulis, x0 | siapa yang memilih alamat dan operasi |
| 6 | register file dan ALU beku | field, immediate, niat ALU dari kata mesin | asal kata mesin, mux immediate, writeback |
| 7 | field, immediate, register | PC, enam relasi cabang, JAL, JALR | writeback link |
| 8 | ALU, register file, link | tiga selector dan commit register | siapa yang memilih selector |
| 9 | rute Bab 8 dan alur Bab 7 | instruksi memilih rutenya sendiri; status supported, deferred, illegal | memori data |
| 10 | kontrol Bab 9 | load dan store byte, halfword, word | inti lengkap, trap, bus |
| 11 | semua blok Bab 4 sampai 10 | prosesor menjalankan program sendiri; aturan reset dan berhenti | lebih dari satu siklus per instruksi |
| 12 | bukti Bab 0 sampai 11 | tahu dokumen mana yang menentukan dan mana yang hanya bukti | tidak menambah hardware |
| 13 | arti instruksi Bab 11 | pekerjaan dipecah ke 3, 4, atau 5 siklus; efek hanya di COMMIT | instruksi tumpang tindih |
| 14 | arti Bab 11, pembagian kerja Bab 13 | lima instruksi berjalan bersamaan, commit tetap berurutan | forwarding, stall, flush |

- [x] Bab 1 sampai 6: representasi, kombinasional, sekuensial, ALU, register file, decode
- [x] Bab 7: program counter dan alur kendali
- [x] Bab 8: datapath satu siklus
- [x] Bab 9: control unit dan eksekusi RV32I non-memori
- [x] Bab 10: load, store, dan antarmuka memori
- [x] Bab 11: inti satu siklus lengkap untuk profil 37 instruksi
- [x] Bab 12: dasar dokumentasi prosesor
- [x] Bab 13: inti multi-cycle
- [x] Bab 14: pipeline lima tahap, kandidat, hanya program bebas hazard
- [ ] Bab 15: data hazard, forwarding, stall
- [ ] Bab 16: control hazard, flush
