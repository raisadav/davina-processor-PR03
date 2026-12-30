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
| Hari 2 sampai 4 | Bab 7 sampai 18 | NOT RUN | |

**Yang sudah bisa dilakukan EduRV-32:** menerima satu kata mesin, mengambil field dan immediate, membaca dua register, dan menghitung hasil sepuluh operasi tipe R.

**Yang belum ada:** program counter, fetch, mux operand immediate, writeback, memori, branch, CSR. Jadi belum boleh disebut prosesor.

## Kemajuan per bab

| Bab | Diwarisi | Kemampuan baru | Belum ada |
|---|---|---|---|
| 1 | metode bukti Bab 0 | arti bit, lebar, signedness, fungsi Boolean teruji | pemilihan jalur, state |
| 2 | gerbang dan representasi | mux, decoder, prioritas, comparator, router field | ingatan antar-siklus |
| 3 | pustaka kombinasional | register, pencacah, FSM, sinkronisator, uji temporal | komputasi 32 bit |
| 4 | bit, mux, disiplin waktu | sepuluh operasi ALU dan status | operand yang tersimpan |
| 5 | ALU beku | 32 register, dua baca, satu tulis, x0 | siapa yang memilih alamat dan operasi |
| 6 | register file dan ALU beku | field, immediate, niat ALU dari kata mesin | asal kata mesin, mux immediate, writeback |

- [x] Bab 1 sampai 6: representasi, kombinasional, sekuensial, ALU, register file, decode
- [ ] Bab 7: program counter dan alur kendali
- [ ] Bab 8: datapath satu siklus
- [ ] Bab 9: control unit dan eksekusi RV32I
