# Jawaban Bab 10: load, store, dan antarmuka memori (PR-D2.10)

| Item | Status | Bukti |
|---|---|---|
| NB10-001 sampai 004 | DONE | [notebook](notebook/NB_CH10.ipynb), CSV di [evidence/chapter10](../evidence/chapter10/) |
| RTL10-001 sampai 005 | DONE | log per ID di [evidence/chapter10](../evidence/chapter10/) |
| ISA10-001 sampai 005 | DONE | [ISA10_GNU.log](../evidence/chapter10/ISA10_GNU.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log), notebook |
| Mini-project HDS-Driven Memory Execution | DONE | [MP10-PROGRAM.log](../evidence/chapter10/MP10-PROGRAM.log), [akses per instruksi](../evidence/chapter10/MP10_akses.csv) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB10-001 | komponen turun dari tanggung jawab | matriks arsitektur ke HDS | Python, HDS | HDS-MEM-001 sampai 030 | petakan pemilik dan bukti | tidak ada RTL atau HDS yatim | NB10-001_matriks.csv |
| NB10-002 | oracle byte independen | uji oracle | Python | batas tanda, offset, alamat berputar | uji, mutasi endian, perbaiki | endian salah gagal di semua offset | NB10-002_oracle.csv |
| NB10-003 | offset memilih jalur byte | penjelajah jalur | Python | A1B2C3D4 dan 11223344 | sapu offset 0 sampai 3 | D4, C3, B2, A1 | NB10-003_jalur.csv |
| NB10-004 | cacat punya vektor terpendek | sebelas mutasi | Python, RTL10-005 | sebelas vektor | mutasi, cari pengaktif | tiap cacat tertangkap | NB10-004_mutasi.csv |
| RTL10-001 | funct3 menentukan lebar dan tanda | decode memori | Icarus, Verilator, Yosys | 1024 kombinasi habis | matriks | 5 load, 3 store sah | RTL10-001.log |
| RTL10-002 | ambil lalu perluas | unit load | Icarus, Verilator, Yosys | semua offset, batas tanda, acak | bandingkan | tanda benar per jenis | RTL10-002_tabel.csv |
| RTL10-003 | geser data dan strobe bersama | unit store | Icarus, Verilator, Yosys | semua offset, acak | bandingkan | strobe hanya di byte tujuan | RTL10-003_jalur.csv |
| RTL10-004 | alamat rata sebelum permintaan | komposer port | Icarus, Verilator, Yosys | lebar x offset x kelas | matriks | misaligned tanpa permintaan | RTL10-004_matriks.csv |
| RTL10-005 | commit register dan memori aman | slice terintegrasi | Icarus, Verilator, Python | terarah dan acak | scoreboard register, PC, memori | sebelas mutan Tabel 10.12 tertangkap | RTL10-005_coverage.csv |
| ISA10-001 | tanda pada byte | LB dan LBU | GNU, Spike | byte 0x80 | hitung, jalankan | FFFFFF80 dan 00000080 | ISA10_akses.csv |
| ISA10-002 | tanda pada halfword | LH dan LHU | GNU, Python | 0x8000 di offset 2 | hitung | FFFF8000 dan 00008000 | ISA10_akses.csv |
| ISA10-003 | strobe berjalan | SB offset 0 sampai 3 | GNU, Python | D4 | sapu | 0001, 0010, 0100, 1000 | ISA10_akses.csv |
| ISA10-004 | instruksi sah, alamat bisa ditolak | batas alignment | GNU, Spike | LH, LW, SW di offset 0 sampai 3 | matriks legalitas | half genap, word kelipatan 4 | ISA10_akses.csv |
| ISA10-005 | efek samping load ke x0 | `lw x0, 0(x5)` | GNU, Python | word 12345678 | cek permintaan dan x0 | memori dibaca, x0 tetap 0 | ISA10_akses.csv |

Perintah: `python3 tools/regresi.py --id <ID>` dan `python3 tools/isa_hari2.py`.

## Tabel load dan store

| Instruksi | funct3 | Lebar | Aturan alamat | Hasil |
|---|---|---|---|---|
| LB | 000 | 1 byte | bebas | byte, tanda disalin |
| LH | 001 | 2 byte | genap | halfword, tanda disalin |
| LW | 010 | 4 byte | kelipatan 4 | word utuh |
| LBU | 100 | 1 byte | bebas | byte, diisi nol |
| LHU | 101 | 2 byte | genap | halfword, diisi nol |
| SB | 000 | 1 byte | bebas | satu strobe |
| SH | 001 | 2 byte | genap | dua strobe bersebelahan |
| SW | 010 | 4 byte | kelipatan 4 | strobe 1111 |

## Hitungan tangan

Word memori di 0x2000 = `A1B2C3D4`. Little-endian: byte paling rendah ada di alamat terkecil.

| Alamat | 0x2000 | 0x2001 | 0x2002 | 0x2003 |
|---|---|---|---|---|
| Byte | D4 | C3 | B2 | A1 |
| Strobe | 0001 | 0010 | 0100 | 1000 |

- `lb x10, 0(x5)`: byte D4 = 1101 0100, bit tertinggi 1, jadi FFFFFFD4. Dengan `lbu`: 000000D4.
- `sb x6, 1(x5)` dengan x6 = 11223344: data 00004400, strobe 0010. Hasil memori: A1B244D4.
- `sh x6, 2(x5)`: data 33440000, strobe 1100.
- Alamat efektif 0x2003 dikirim ke port sebagai 0x2000; angka 3 menjadi pemilih byte.

## Mini-project

Program mengambil keempat byte D4, C3, B2, A1, lalu menjumlahkannya: D4 + C3 + B2 + A1 = 2EA. Hasil disimpan ke 0x2004 dan dibaca lagi. Byte 0x80 ditulis di 0x2001 dan dibaca dengan LB dan LBU. Instruksi terakhir `lw x18, 2(x5)` sengaja misaligned: prosesor berhenti tanpa mengubah register, PC, atau memori. 36 instruksi sebelumnya sama dengan Spike.

## Yang ISA, yang proyek

| Perilaku | Asal |
|---|---|
| alamat = rs1 + immediate bertanda; lebar; perluasan tanda | ISA |
| load ke x0 tetap mengakses memori | ISA |
| akses misaligned boleh didukung atau ditolak | diserahkan ISA ke lingkungan eksekusi |
| misaligned ditolak dan dilaporkan | proyek |
| port 32 bit dengan empat strobe, tanpa wait state | proyek |
| selector writeback kode 3 tetap cadangan | proyek |

## Catatan akar masalah: LBU menghasilkan FFFFFF80

- **Tanda:** `lbu` pada byte 0x80 memberi FFFFFF80, seharusnya 00000080 (RTL10-005 M3).
- **Yang tetap benar:** alamat, permintaan baca, byte yang dipilih, dan LB.
- **Divergensi pertama:** `load_data_o` di keluaran unit load.
- **Akar masalah:** penanda unsigned diabaikan pada jalur byte.
- **Requirement yang dilanggar:** HDS-MEM-010.
- **Perbaikan:** isi 24 bit atas dengan nol bila unsigned.
- **Regresi:** RTL10-002 dan RTL10-005; RTL asli lulus lagi.

## Batasan

- Memori menjawab di siklus yang sama. SRAM nyata umumnya tidak begitu, jadi hasil ini bukan klaim waktu.
- Selama reset, instruksi di PC 0 belum ditahan dari menulis memori. Testbench memberi NOP selama reset. Kebijakan reset inti lengkap ada di Bab 11.
- Tidak ada cache, bus, FENCE, RVWMO, atau trap.
