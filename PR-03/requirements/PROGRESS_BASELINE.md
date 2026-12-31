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
| Hari 3 dan 4 | Bab 11 sampai 18 | NOT RUN | |

**Yang sudah bisa dilakukan EduRV-32:** menerima satu kata mesin, mengambil field dan immediate, membaca dua register, dan menghitung hasil sepuluh operasi. Sejak Hari 2: memilih instruksi berikutnya, menulis hasil ke rd, dan menjalankan load dan store pada memori pengajaran tanpa wait state.

**Yang belum ada:** inti lengkap dengan kebijakan reset dan fetch (Bab 11), FENCE, ECALL, EBREAK, CSR, trap, dan bus. Slice Bab 10 menjalankan 37 instruksi dasar RV32I di simulasi; belum boleh disebut RV32I lengkap.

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

- [x] Bab 1 sampai 6: representasi, kombinasional, sekuensial, ALU, register file, decode
- [x] Bab 7: program counter dan alur kendali
- [x] Bab 8: datapath satu siklus
- [x] Bab 9: control unit dan eksekusi RV32I non-memori
- [x] Bab 10: load, store, dan antarmuka memori
- [ ] Bab 11: inti satu siklus lengkap
