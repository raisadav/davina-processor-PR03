# Jawaban Bab 6: encoding dan decode instruksi (PR-D1.06)

| Item | Status | Bukti |
|---|---|---|
| NB6-001 sampai 004 | DONE | [notebook](notebook/NB_CH06.ipynb), CSV di [evidence/chapter06](../evidence/chapter06/) |
| RTL6-001 sampai 005 | DONE | log per ID di [evidence/chapter06](../evidence/chapter06/) |
| ISA6-001 sampai 005 | DONE | [ISA6_GNU.log](../evidence/chapter06/ISA6_GNU.log), [CSV](../evidence/chapter06/ISA6_GNU.csv), notebook |
| Mini-project Machine Word to ALU Evidence | DONE, kecuali reproduksi rekan | [RTL6-005.log](../evidence/chapter06/RTL6-005.log) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

Opsi ISA untuk semua latihan: `-march=rv32i -mabi=ilp32`. Versi alat, seed, dan hash berkas ada di kepala setiap log.

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB6-001 | posisi field stabil | ambil enam field | Python, spesifikasi | 12 kata, 6 format | iris teks biner, bandingkan pasangan kata | hanya field yang diubah berubah | NB6-001_fields.csv |
| NB6-002 | bit immediate berpindah, bit 31 tetap tanda | susun ulang I, S, B, U, J | Python, spesifikasi | min, negatif, nol, positif, maks | encode, rekonstruksi, bandingkan | nilai kembali sama; B dan J genap | NB6-002_batas.csv |
| NB6-003 | OP dan OP-IMM memilih kode ALU beku | oracle tabel | Python, spesifikasi | 2048 kombinasi dan yang cacat | hitung sah dan ilegal | OP 10 sah, OP-IMM 771 kombinasi sah | NB6-003_oracle.csv |
| NB6-004 | defect punya tanda | empat mutasi | Python, Icarus | kata pengaktif dan kata diam | prediksi, mutasi, amati | tiap mutasi punya kata pengaktif | NB6-004_matriks.csv |
| RTL6-001 | field adalah irisan kombinasional | pengekstrak field | Verilator (lint), Icarus | vektor NB6-001, balik satu bit, 1000 acak | bandingkan semua keluaran | sama dengan irisan teks | RTL6-001.log |
| RTL6-002 | permutasi bit dan perluasan tanda | pembangkit immediate | Icarus, Verilator, Python | batas, setiap bit tunggal, acak ber-tag format | bandingkan dengan integer asal | sama; mutan B gagal di offset cabang | RTL6-002.log |
| RTL6-003 | tipe R menjaga peta ALU | decoder OP | Icarus, Verilator, Python | 1024 kombinasi OP dan opcode lain | matriks habis | alias ADD/SUB gagal di f7=0100000 | RTL6-003.log |
| RTL6-004 | shift immediate punya aturan sendiri | decoder OP-IMM | Icarus, Verilator, Python | 1024 kombinasi OP-IMM dan opcode lain | matriks habis | SLLI cacat ditandai ilegal | RTL6-004.log |
| RTL6-005 | field menggerakkan blok lama | decode, register file, ALU | Icarus, Python | kata terarah dan 1000 acak | bandingkan field, operand, hasil | jangkar memberi 0x12; rd hanya metadata | RTL6-005.log |
| ISA6-001 | kata mesin adalah masukan, mnemonic tafsiran | dekode 0x00C283B3 | GNU binutils, Python | 0x00C283B3 | dekode tangan, lalu objdump | rd=7, rs1=5, rs2=12, ADD | ISA6_GNU.log |
| ISA6-002 | satu bit mengubah arti | ADD menjadi SUB | GNU, Python | bit 30 | ubah, assemble, bandingkan | 0x40C283B3, register tetap | ISA6_GNU.log |
| ISA6-003 | tanda berasal dari bit 31 | batas immediate I | GNU, Python | 2046, 2047, -2048, -2047, -1 | encode, bandingkan | 7FF10093 dan 80010093 | ISA6-003_batas.csv |
| ISA6-004 | format memakai ulang field | enam kata beranotasi | GNU, Python | xor, lw, sw, bne, lui, jal | assemble, sketsa | posisi field tetap, immediate berpindah | notebook |
| ISA6-005 | assembler pemeriksa silang, bukan oracle | prediksi lalu assemble | GNU, Python | `srai x5, x6, 3` | prediksi 0x40335293 | sama; `mul` ditolak di rv32i | ISA6_GNU.log |

Perintah tepat: `python3 tools/regresi.py --id <ID>` untuk RTL dan `python3 CH06/model/silang_gnu.py` untuk ISA.

## Dekode tangan kata jangkar

`0x00C283B3` = `0000000 | 01100 | 00101 | 000 | 00111 | 0110011`

| Field | Bit | Nilai |
|---|---|---|
| funct7 | [31:25] | 0 |
| rs2 | [24:20] | 12 |
| rs1 | [19:15] | 5 |
| funct3 | [14:12] | 0 |
| rd | [11:7] | 7 |
| opcode | [6:0] | 0x33 (OP) |

Jadi `add x7, x5, x12`. Dengan x5 = 7 dan x12 = 11, ALU memberi 18 (0x12). Mengubah bit 30 memberi `0x40C283B3`, `sub x7, x5, x12`, hasil -4 (FFFFFFFC).

## Tabel decode

| funct3 | OP, funct7 = 0000000 | OP, funct7 = 0100000 | OP-IMM |
|---|---|---|---|
| 000 | ADD (0) | SUB (1) | ADDI (0) |
| 001 | SLL (5) | ilegal | SLLI (5), funct7 harus 0000000 |
| 010 | SLT (8) | ilegal | SLTI (8) |
| 011 | SLTU (9) | ilegal | SLTIU (9) |
| 100 | XOR (4) | ilegal | XORI (4) |
| 101 | SRL (6) | SRA (7) | SRLI (6) atau SRAI (7) |
| 110 | OR (3) | ilegal | ORI (3) |
| 111 | AND (2) | ilegal | ANDI (2) |

`alu_operation_o` bernilai 0 saat tidak sah. Itu bukan izin menjalankan ADD; pemakai wajib melihat `valid_o`.

## Catatan akar masalah: SUB menjadi ADD

- **Tanda:** `0x40C283B3` memberi operasi 0, seharusnya 1.
- **Yang tetap benar:** rd, rs1, rs2, dan kedua operand. Jadi pengekstrak field dan register file bukan penyebabnya.
- **Divergensi pertama:** `alu_operation_o` di keluaran decoder.
- **Akar masalah:** funct7 diabaikan untuk funct3 = 000.
- **Requirement yang dilanggar:** HDS-DEC-011.
- **Perbaikan:** bedakan {0100000, 000} dari {0000000, 000}.
- **Regresi:** matriks OP habis dan jejak integrasi; RTL asli lulus.

## Temuan ISA6-005

Prediksi dibuat encoder sendiri, baru dibandingkan: 914 instruksi, 0 beda. Konfigurasi target memang berpengaruh: `mul` ditolak pada `rv32i`, sedangkan pada `rv32ic` instruksi `addi x1, x1, 1` berubah menjadi `c.addi` 16 bit. Tanpa `-M no-aliases,numeric` nama register tampil sebagai t2, t0, a2.

## Prediksi awal 6.1.2

Tidak berpindah. rd selalu [11:7], rs1 [19:15], rs2 [24:20] di setiap format yang memilikinya; yang berubah hanya apakah field itu bermakna. Karena posisinya tetap, alamat register bisa dikirim ke register file tanpa menunggu decode, dan jalur itu sering kritis. Akibatnya, bit immediate yang harus berpindah-pindah.

## Bukti tambahan yang diminta buku

- RTL6-002, harapan lawan hasil: [RTL6-002_hasil.csv](../evidence/chapter06/RTL6-002_hasil.csv), 1166 baris, 0 beda.
- RTL6-003, matriks habis OP: [RTL6-003_matriks.csv](../evidence/chapter06/RTL6-003_matriks.csv), 1024 baris, 0 beda.
- RTL6-004, tabel regresi OP-IMM: [RTL6-004_matriks.csv](../evidence/chapter06/RTL6-004_matriks.csv), 1024 baris, 0 beda.
