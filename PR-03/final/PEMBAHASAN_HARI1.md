# Pembahasan Hari 1, bahan belajar sebelum ujian

Disusun dengan bantuan AI. Menurut Davina, mentor mengizinkan AI untuk tugas buku sebagai bahan belajar. Berkas ini **tidak** menggantikan demonstrasi tanpa AI, dan tidak menyatakan bahwa Davina sudah menguasainya.

Setiap angka dicek dengan `python3 tools/cek_pembahasan.py` dari folder PR-03.

| Bagian | Isi |
|---|---|
| [1](#1-lima-latihan-demonstrasi) | Lima latihan demonstrasi, dengan langkahnya |
| [2](#2-sebelas-keputusan-desain-adr) | Alasan 11 keputusan desain dan pertanyaan yang mungkin muncul |
| [3](#3-soal-latihan-per-bab) | Soal latihan per bab dengan jawabannya |

Jawaban tertulis untuk 146 pernyataan confidence check ada di kolom "Jawaban pegangan" pada `CHxx/CONFIDENCE_CHECK.md`.

## 1. Lima latihan demonstrasi

### Kasus 1: dekode `0x4062D1B3`

```
0100000 | 00110 | 00101 | 101 | 00011 | 0110011
funct7    rs2     rs1     f3    rd      opcode
```

1. Opcode `0110011` berarti aritmetika tipe R.
2. funct3 `101` berarti geser kanan: SRL atau SRA.
3. funct7 `0100000` memilih SRA. Kalau `0000000`, hasilnya SRL.
4. rs1 = 5, rs2 = 6, rd = 3.

**Jawaban:** `sra x3, x5, x6`.

### Kasus 2: kata mesin `xor x10, x11, x12`

Urutan di assembly adalah rd, rs1, rs2. Jadi rd = 10, rs1 = 11, rs2 = 12. XOR memakai funct3 `100` dan funct7 `0000000`.

```
0000000 | 01100 | 01011 | 100 | 01010 | 0110011
0000 0000 1100 0101 1100 0101 0011 0011
```

**Jawaban:** `0x00C5C533`.

### Kasus 3: `80000000` - 1

| Yang dicari | Nilai | Alasan |
|---|---|---|
| Hasil | `7FFFFFFF` | dihitung sebagai a + ~b + 1 |
| Carry | 1 | unsigned 2147483648 >= 1, jadi tidak meminjam |
| Overflow | 1 | signed -2147483648 - 1 keluar dari rentang; hasilnya malah positif |

### Kasus 4: `we_i` selalu 0

Tidak ada register yang pernah tertulis. Yang pertama gagal adalah tahap **inisialisasi**, tepat setelah penulisan pertama ke register bukan nol:

```
inisialisasi port1 sesudah tepi: wa=1  dapat=xxxxxxxx  harap=a4a40101
```

- Penulisan ke x0 lebih dulu tetap lulus, karena x0 memang harus nol.
- Pemeriksaan *sebelum* tepi juga lulus, karena x1 memang belum berisi.
- Uji "we-mati" justru tidak menangkapnya, karena di sana `we_i` memang harus 0.

Titik gagal ini dihitung dari vektor uji RTL5-004, bukan dari simulasi RTL tersendiri. Mutan M4 (indeks tulis bergeser) gagal di titik yang sama, lihat [RTL5-004.log](../evidence/chapter05/RTL5-004.log).

### Kasus 5: jalur `instruction_i` sampai `result_o`

```
instruction_i
     |
     v
pengambil field ---- opcode, funct3, funct7 ----> decoder ALU
     |                                                |
     | rs1, rs2                                       | alu_operation
     v                                                v
register file ------ rs1_data, rs2_data ------------> ALU ----> result_o
     ^
     | rf_we, rf_waddr, rf_wdata (dari testbench)

rd keluar sebagai informasi saja, belum dipakai untuk menulis.
```

- Seluruh jalur baca kombinasional, jadi hasil muncul tanpa menunggu clock. Clock hanya dipakai untuk menulis register file.
- Hasil hanya bermakna saat `rtype_valid_o` = 1. Untuk `addi`, mux operand immediate baru ada di Bab 8.

## 2. Sebelas keputusan desain (ADR)

Tabel lengkapnya di [DECISION_RECORD](../requirements/DECISION_RECORD.md). Persetujuan Davina dan mentor masih OPEN.

| ADR | Pertanyaan yang mungkin | Jawaban singkat |
|---|---|---|
| CH01-001 | Mengapa kata disimpan sebagai integer, bukan teks biner? | Mask dan geser lebih langsung. Kekurangannya, integer tidak menyimpan lebar, jadi lebar harus selalu diberikan. |
| CH02-001 | Mengapa selector ilegal tidak dibiarkan saja? | Keluaran nol membuat hasilnya pasti, dan `illegal_o` membuat kesalahannya terlihat. Nol tanpa tanda bisa dikira data sah. |
| CH03-001 | Mengapa Moore, bukan Mealy? | Keluaran hanya bergantung pada state, jadi glitch masukan tidak lolos. Harganya, reaksi satu siklus lebih lambat. |
| ALU-001 | Mengapa ADD dan SUB berbagi satu penjumlah? | a - b = a + ~b + 1, jadi cukup membalik b dan memberi carry-in 1. Tidak perlu penjumlah kedua. |
| ALU-002 | Mengapa kode A sampai F tidak dijalankan sebagai ADD? | Kesalahan kontrol akan tersembunyi. Hasil nol dengan tanda ilegal membuatnya terlihat. |
| RF-001 | Mengapa register file tidak di-reset? | ISA tidak menjanjikan nilai awal, dan reset 31 register menambah rangkaian. Program wajib menulis dulu sebelum membaca. |
| RF-002 | Apa yang terbaca saat register yang sama sedang ditulis? | Nilai lama sebelum tepi, nilai baru sesudahnya. Tidak ada bypass. Ini ditinjau lagi saat pipeline. |
| DEC-001 | Mengapa field diambil dengan irisan tetap? | Posisi field RV32I stabil, jadi tidak perlu mux. Akibatnya rs2 tetap keluar walau `addi` tidak memakainya. |
| DEC-002 | Mengapa pembangkit immediate dipisah? | Bisa diuji sendiri untuk lima jenis immediate. Harganya, jenisnya harus dikirim lewat sinyal tambahan. |
| DEC-003 | Mengapa `lw` tidak ditandai ilegal? | `lw` instruksi sah, hanya bukan urusan decoder aritmetika. Jadi `valid` = 0 dan `illegal` = 0. |
| DEC-004 | Mengapa `rd` belum dipakai untuk menulis balik? | Batas Bab 6. Mux operand datang di Bab 8 dan penulisan balik di Bab 9. |

## 3. Soal latihan per bab

Tutup kolom jawaban, kerjakan dulu, lalu cocokkan.

### Bab 0: cara kerja

| Soal | Jawaban |
|---|---|
| Mengapa "lulus" saja belum cukup? | Uji bisa lulus karena tidak memeriksa apa-apa. Kalau versi yang dirusak gagal, uji itu terbukti peka. |
| Mengapa melihat waveform tidak cukup? | Mata mudah melewatkan satu siklus yang salah dan tidak bisa diulang otomatis. Waveform dipakai untuk mencari penyebab, bukan memutuskan lulus. |
| Apa beda requirement, RTL, dan model acuan? | Requirement: apa yang wajib. RTL: wujud rangkaiannya. Model acuan: jawaban pembanding yang dibuat terpisah. |
| Bagaimana memeriksa klaim AI? | Tanyakan sumber, asumsi, batas, dan buktinya. Lalu uji dengan spesifikasi dan simulasi. |
| Mengapa port tidak boleh diubah diam-diam? | Blok lain bergantung padanya, sehingga blok yang tadinya lulus bisa rusak. |

### Bab 1: bit

| Soal | Jawaban |
|---|---|
| Pola 8 bit untuk -6 | 6 = `00000110`, dibalik `11111001`, tambah 1 = `11111010` |
| 9 + 8 pada 4 bit | `0001` dengan carry. Unsigned 17 meluap; signed -7 + -8 = -15 juga meluap |
| Rentang 6 bit | unsigned 0 sampai 63; signed -32 sampai 31 |
| VOL 0,4; VIL 0,8; VIH 2,0; VOH 2,4 V: noise margin? | rendah 0,8 - 0,4 = 0,4 V; tinggi 2,4 - 2,0 = 0,4 V |

### Bab 2: kombinasional

| Soal | Jawaban |
|---|---|
| Priority encoder untuk `00101100` | index 5, valid 1 |
| Decoder one-hot, index 9, enable 1 | `00000200` hex |
| `FFFFFFFF` < 1? | signed ya (-1 < 1); unsigned tidak |
| Apa akibat `if` tanpa `else` di logika kombinasional? | Ada jalur tanpa nilai, sehingga alat membuat latch. Beri nilai default di awal. |

### Bab 3: sekuensial

| Soal | Jawaban |
|---|---|
| (d, en) = (3,1) (7,0) (7,1) (1,0) | q = 3, 3, 7, 7 |
| `d` naik lalu turun lagi di antara dua tepi naik. Apa pengaruhnya pada q? | Tidak ada. Flip-flop hanya mengambil nilai d di tepi. |
| Clock-to-Q 100 ps, logika 2,1 ns, setup 80 ps, ketidakpastian 120 ps | 2400 ps, atau 2,4 ns |
| Setup gagal dan hold gagal: mana yang tertolong clock lebih lambat? | Hanya setup. Hold gagal karena data berubah terlalu cepat, bukan karena periodenya. |
| Apa beda latch dan flip-flop? | Latch mengikuti d selama enable tinggi. Flip-flop mengambil d hanya di tepi. |

### Bab 4: ALU

| Soal | Jawaban |
|---|---|
| `80000000` + `80000000` | `00000000`, carry 1, overflow 1 |
| 5 - 7 | `FFFFFFFE`, carry 0 (meminjam), overflow 0 |
| `F0000000` digeser kanan 4 | SRL `0F000000`; SRA `FF000000` |
| Apa beda carry dan overflow? | Carry: keluar rentang unsigned. Overflow: keluar rentang signed. |

### Bab 5: register file

| Soal | Jawaban |
|---|---|
| Mengapa dua port baca dan satu port tulis? | Instruksi tipe R membaca dua sumber dan menghasilkan satu tujuan. |
| Mengapa alamatnya 5 bit? | 2^5 = 32 register |
| x9 berisi 4 dan sedang ditulis 6. Berapa hasil bacanya? | 4 sebelum tepi, 6 sesudahnya |
| Mengapa x0 dijaga di jalur baca dan jalur tulis? | x0 harus nol setelah upaya tulis apa pun, bukan hanya di awal. |

### Bab 6: decoder

| Soal | Jawaban |
|---|---|
| `addi x5, x6, -1` | `0xFFF30293` |
| `sub x3, x4, x5` | `0x405201B3` |
| `0x00512423` | opcode `0100011` (store, `sw x5, 8(x2)`); valid 0, illegal 0 |
| `0x025281B3` | opcode aritmetika dengan funct7 `0000001`; valid 0, illegal 1 di blok ini |
| Mengapa tidak ada `subi`? | Cukup `addi` dengan immediate negatif. |
| Mengapa posisi rs1 dan rs2 tetap? | Register bisa mulai dibaca sebelum format dikenali, dan tidak perlu mux alamat. |
