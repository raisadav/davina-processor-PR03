# Tinjauan AI terbatas, Bab 7 sampai 10

Mengikuti prompt tinjauan terbatas di tiap bab: periksa daftar tertentu, sebutkan bukti per temuan, jangan mendesain ulang.

**Batas:** peninjaunya AI yang sama dengan penulis RTL, jadi ini **bukan** tinjauan independen. Yang bisa dipercaya adalah kolom bukti, karena bisa dijalankan ulang. Tinjauan manusia: OPEN.

## Temuan yang ditindaklanjuti

| No | Temuan | Bukti | Tindakan |
|---|---|---|---|
| 1 | Mutan "BRANCH menulis rd" tidak terlihat bila bit [11:7] kebetulan 0, karena x0 tidak bisa ditulis | RTL9-005 M5 | vektor `bne x5, x12, .+44` (bit [11:7] = 12) ditambah; mutan tertangkap di x12 |
| 2 | Mutan "LH memakai bit offset salah" semula memberi alamat ganjil yang memang ditolak, jadi cacatnya tersamar | RTL10-002 M3 | mutan dipersempit supaya gagal di offset 2 yang sah |
| 3 | Unit kontrol Bab 9 memilih rs2 untuk LOAD dan STORE yang deferred, jadi ALU tidak menghitung alamat | RTL10-005 | lapis Bab 10 memaksa immediate; modul beku tidak diubah (ADR-MEM-001) |
| 4 | Selama reset, instruksi di PC 0 bisa meminta tulis memori | inspeksi `edurv32_mem_slice` | dicatat sebagai batasan; testbench memberi NOP; diselesaikan bersama kebijakan reset Bab 11 |
| 5 | Selector ALU-B satu bit tidak punya kode ilegal, padahal latihan meminta selector ilegal diuji | RTL8-002 | nilai x disuntikkan; assertion menolaknya |
| 6 | Nilai x pada funct3 load dan alamat memori | [TINJAUAN_X.log](TINJAUAN_X.log) | tetap terlihat sebagai x, tidak tersamar |

## Daftar periksa per bab

| Bab | Yang diperiksa | Vektor yang membantahnya | Hasil |
|---|---|---|---|
| 7 | dasar target, signedness, bit 0 JALR, link | RTL7-003 M2, M3, M4; RTL7-002 M1 | bersih |
| 7 | prioritas kelas, misaligned disamarkan, klaim trap | RTL7-003 M7, M8; inspeksi: tidak ada mepc atau mcause | bersih |
| 8 | nomor selector berubah, x0 kedua, ALU disalin | RTL8-001 M1; inspeksi: satu ALU dan satu register file | bersih |
| 8 | commit saat ilegal, tulis terlalu dini | RTL8-005 M8, M9 | bersih |
| 9 | satu modul CPU raksasa, kode ALU dinomori ulang | inspeksi; RTL9-005 M9 | bersih |
| 9 | LOAD dianggap ilegal, branch menulis, JALR cacat diterima | RTL9-005 M5, M6, M7 | bersih |
| 10 | endian, tanda, strobe, offset | RTL10-002 M1 sampai M5; RTL10-003 M1 sampai M4 | bersih |
| 10 | load x0 dibatalkan, store menulis register, kode 3 dipakai | RTL10-005 M9, M10, M11 | bersih |

## Klaim yang ditolak

- "Prosesor ini sudah RV32I lengkap": belum. FENCE, ECALL, dan EBREAK masih deferred, dan inti lengkap ada di Bab 11.
- "Misaligned sudah ditangani dengan trap": belum, hanya dilaporkan dan ditahan.
- "Satu siklus berarti cepat": tidak. Periodenya mengikuti jalur terpanjang.
- "Sama dengan Spike berarti RTL benar": tidak. Yang dibandingkan hanya program yang dijalankan.
