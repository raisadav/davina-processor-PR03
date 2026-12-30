# Confidence check Bab 06: encoding dan decode instruksi

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan mengapa penentu register tetap di posisi yang sama | Register file bisa mulai membaca sebelum format selesai dikenali, dan mux di jalur alamat berkurang. | [ ] |
| 2 | mengambil opcode, rd, funct3, rs1, rs2, funct7 | [6:0], [11:7], [14:12], [19:15], [24:20], [31:25]. | [ ] |
| 3 | menggambar enam format dari ingatan lalu mencocokkannya | R, I, S, B, U, J; sketsa ada di notebook ISA6-004. | [ ] |
| 4 | menyusun ulang immediate I, S, B, U, J | I [31:20]; S [31:25][11:7]; B [31][7][30:25][11:8]0; U [31:12] diikuti 12 nol; J [31][19:12][20][30:21]0. | [ ] |
| 5 | menjelaskan peran bit 31 pada sign extension | Bit tanda semua format ada di bit 31, jadi perluasan tanda bisa dimulai tanpa menunggu format. | [ ] |
| 6 | menjelaskan mengapa bit 0 immediate B/J nol | Tujuan selalu kelipatan 2 byte, jadi bit 0 tidak disimpan dan ditambahkan kembali saat rekonstruksi. | [ ] |
| 7 | membedakan pengambilan field dari makna pemakaiannya | rs2 pada ADDI hanyalah potongan immediate; pengekstrak tetap mengeluarkannya. | [ ] |
| 8 | membedakan legalitas decode aritmetika dari legalitas instruksi | LOAD tidak valid dan tidak ilegal di blok ini; legalitas menyeluruh ditentukan kontrol nanti. | [ ] |
| 9 | mendekode sepuluh operasi OP | Sepuluh pasang funct7/funct3 dari 1024 kombinasi; sisanya ilegal. | [ ] |
| 10 | mendekode OP-IMM tanpa mengarang SUBI | Sembilan instruksi. Pengurangan memakai ADDI dengan immediate negatif. | [ ] |
| 11 | menjelaskan funct7 sebagai pemisah ADD/SUB dan SRL/SRA | 0000000 untuk ADD dan SRL, 0100000 untuk SUB dan SRA; hanya bit 30 yang berbeda. | [ ] |
| 12 | membuat pengekstrak field yang bisa disintesis | Enam irisan `assign`; RTL6-001. | [ ] |
| 13 | membuat pembangkit immediate dan mempertahankan letak tiap bit | Diuji bolak-balik dari nilai integer dan dicek silang dengan GNU untuk 914 instruksi. | [ ] |
| 14 | membuat decoder terbatas tanpa mengubah peta ALU | Kode 0 sampai 9 sama dengan Bab 4; interface ALU tidak disentuh. | [ ] |
| 15 | membangun oracle Python yang independen | Berbasis teks biner dan tabel, bukan menerjemahkan case RTL. | [ ] |
| 16 | melakukan bolak-balik encode/decode acak | Nilai acak di-encode, RTL men-decode, hasil dibandingkan dengan nilai asal. | [ ] |
| 17 | menulis dan menjelaskan assertion rata alamat dan tanda | i_rata, i_tanda, i_rendah di decode_invariants.sv. | [ ] |
| 18 | memasang dan mendeteksi defect field, immediate, dan fungsi | 15 mutan di RTL6-001 sampai RTL6-005, semuanya tertangkap. | [ ] |
| 19 | mendekode 0x00C283B3 dan menelusurinya sampai ALU | add x7,x5,x12; 7 + 11 = 18 (0x12). | [ ] |
| 20 | menjelaskan mengapa mengenali rd belum berarti writeback | rd hanya keluaran informasi; port tulis masih dikendalikan testbench. | [ ] |
| 21 | menjelaskan mengapa niat OP-IMM belum berarti jalur datanya lengkap | Mux operand B belum ada, jadi `rtype_valid_o` = 0 untuk OP-IMM. | [ ] |
| 22 | meninjau decoder buatan AI terhadap bukti normatif | Tiap temuan harus disertai kata mesin yang membuktikannya; bandingkan dengan tabel spesifikasi dan matriks 2^17. | [ ] |

Jumlah: 22 pernyataan. Status: OPEN sampai kolom Davina terisi.
