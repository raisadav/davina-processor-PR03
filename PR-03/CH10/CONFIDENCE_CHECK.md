# Confidence check Bab 10: load, store, dan antarmuka memori

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | membaca `load rd, offset(rs1)` dan `store rs2, offset(rs1)` | rs1 selalu alamat dasar. Load: hasil ke rd. Store: data dari rs2. | [x] |
| 2 | menjelaskan beda LB/LBU dan LH/LHU sebelum melihat RTL | Data yang diambil sama. Bit atas disalin dari tanda atau diisi nol. | [x] |
| 3 | menerjemahkan instruksi ke kalimat, lalu ke tanggung jawab hardware | lbu: ambil satu byte di rs1+offset, isi nol, simpan ke rd. Butuh alamat, permintaan, pemilih byte, perluasan, commit. | [x] |
| 4 | menjelaskan mengapa arsitektur dulu, baru HDS dan RTL | Supaya RTL diuji terhadap kebutuhan, bukan kebutuhan ditulis mengikuti RTL. | [ ] |
| 5 | menurunkan daftar komponen dari pandangan arsitektur | Decode, alamat, alignment, unit load, unit store, status dan commit; NB10-001. | [ ] |
| 6 | menghitung alamat efektif | rs1 + immediate bertanda, modulo 2^32. FFFFFFFC + 8 = 4. | [x] |
| 7 | membedakan alamat byte dan alamat port | EA 0x2003: port 0x2000, offset 3. | [x] |
| 8 | menjelaskan peta jalur little-endian | Offset 0 = bit [7:0], offset 3 = bit [31:24]. | [x] |
| 9 | menghitung hasil lima load dengan tangan | Dari A1B2C3D4 offset 0: LB FFFFFFD4, LBU D4, LH FFFFC3D4, LHU C3D4, LW A1B2C3D4. | [x] |
| 10 | menghitung wdata dan wstrb tiga store dengan tangan | rs2 11223344: SB offset 1 = 00004400/0010; SH offset 2 = 33440000/1100; SW = 11223344/1111. | [x] |
| 11 | memisahkan aturan alignment ISA dan kebijakan proyek | ISA membolehkan keduanya; proyek ini menolak dan melaporkan. | [x] |
| 12 | menjelaskan mengapa load ke x0 tetap membaca memori | Akses bisa punya efek samping, misalnya register perangkat. Hanya hasilnya yang dibuang. | [x] |
| 13 | menjaga peta selector writeback Bab 8 | Kode 3 tetap cadangan; data load masuk lewat mux commit tahap kedua. | [ ] |
| 14 | memperluas Bab 9 tanpa menyunting modulnya | Lapis edurv32_mem_compose memakai status deferred untuk LOAD/STORE. | [ ] |
| 15 | menurunkan oracle Python dari HDS | Memori sebagai daftar byte, bukan word dengan mux seperti RTL. | [ ] |
| 16 | membandingkan bukti antarmuka terpisah dari bukti state | Alamat, req, wdata, wstrb dicek sebelum tepi; register dan memori sesudahnya. | [ ] |
| 17 | memasang dan mendeteksi defect jalur memori | Sebelas mutan Tabel 10.12, semuanya gagal di RTL10-005. | [ ] |
| 18 | menjelaskan asumsi tanpa wait state dan akibat waktunya | Data memori harus tiba di siklus yang sama, jadi memori ikut masuk jalur terpanjang. | [ ] |
| 19 | menyatakan apa yang tidak dibuktikan Bab 10 | Cache, bus, FENCE/RVWMO, trap, SRAM fisik, STA, FPGA, ASIC. | [ ] |

Catatan 2026-12-31: tanda `[x]` adalah pernyataan diri Davina, belum diuji mentor. Nomor lain belum dinilai.
