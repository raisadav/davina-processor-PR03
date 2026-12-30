# Tinjauan AI terbatas, Bab 1 sampai 6

Setiap bab di buku memberi satu prompt tinjauan terbatas: periksa daftar tertentu, sebutkan satu vektor atau sifat per temuan, dan jangan mendesain ulang. Tinjauan ini mengikuti daftar itu.

**Batas:** peninjaunya AI yang sama dengan penulis RTL, jadi ini **bukan** tinjauan independen. Yang bisa dipercaya adalah kolom bukti, karena bisa dijalankan ulang. Tinjauan manusia: OPEN.

## Temuan yang ditindaklanjuti

| No | Temuan | Bukti | Tindakan |
|---|---|---|---|
| 1 | Dua FSM terlihat pulih ke IDLE di simulasi walau tidak pernah di-reset, karena `default` menangkap state X. Di perangkat keras state awalnya bisa apa saja. | [TINJAUAN_X.log](TINJAUAN_X.log) | RTL tetap, karena reset memang wajib. Mutan "reset diabaikan" ditambah di RTL3-005 dan MP03; keduanya tertangkap saat reset dari state aktif |
| 2 | `mask_unit32`, `decoder`, dan `priority_encoder8` mengeluarkan nilai yang tampak sah saat kendalinya X | TINJAUAN_X.log | dicatat sebagai batasan di [KATALOG_BLOK](../requirements/KATALOG_BLOK.md). HDS tidak menuntut deteksi X di blok ini; yang menuntut hanya register file, dan itu diuji |
| 3 | Immediate S, U, dan J belum punya mutan; hanya I dan B | RTL6-002 | mutan M5, M6, M7 ditambah, tertangkap |
| 4 | Dua kesalahan khas AI belum diuji: baca register menjadi sinkron, dan kode ALU dinomori ulang | RTL5-004, RTL6-003 | mutan M7 dan M4 ditambah, tertangkap |
| 5 | Gambar 3.1 di buku tidak sesuai aturan tepi naik yang ditulis di bawahnya | [NP3-GAMBAR31.log](chapter03/NP3-GAMBAR31.log) | jawaban mengikuti aturan, bukan gambar |

## Daftar periksa per bab

| Bab | Yang diperiksa | Vektor atau sifat yang membantahnya | Hasil |
|---|---|---|---|
| 1 | lebar dan signedness | 1 + 255, pola 80, 0 < -128, count = 15, 2 x 128 | bersih; lima versi cacat gagal |
| 2 | penugasan lengkap, prioritas, kendali tak didukung, loop | latch dan loop di LIB02 M2, M4; request 03; sel = 3 | bersih, dengan temuan 2 |
| 3 | tepi, nonblocking, polaritas dan prioritas reset, tahan | RTL3-002 M1, M2, M3, M9; RTL3-006 M2 | bersih |
| 3 | next-state, pemulihan, batas pencacah, CDC | RTL3-005 M1, M2; RTL3-004 M1; RTL3-006 M1 | bersih, dengan temuan 1 |
| 4 | carry dan overflow ADD/SUB | 7FFFFFFF + 1; 0 - 0; RTL4-005 M1, M2, M3 | bersih |
| 4 | SLT, SRA, jarak geser, kode ilegal | M4, M5, M6, M7, M8 | bersih |
| 5 | reset tak perlu, primitif vendor, nama port berubah | inspeksi: tidak ada port reset atau primitif, port sesuai HDS | bersih |
| 5 | x0, dua port, tepi, tabrakan, baca sinkron, X disamarkan | RTL5-004 M1, M2, M5, M6, M7; RTL5-001 M2 | bersih |
| 6 | rs1/rs2 tertukar, rd dari immediate | RTL6-005 M2; RTL6-001 M1, M2 | bersih |
| 6 | immediate tidak bersambung, tanda, bit 0 | RTL6-002 M1 sampai M7 | bersih |
| 6 | SUB dan SRA dari funct3 saja, kode ALU, opcode lain | RTL6-003 M1 sampai M4; matriks 1024 baris | bersih |
| 6 | tidak ada SUBI, writeback, atau kebijakan cabang | inspeksi: port tulis hanya dari testbench | bersih |

## Klaim yang ditolak

- "Simulasi RTL membuktikan metastabilitas aman": tidak, simulasi hanya menunjukkan latensi.
- "Dua flip-flop membuat semua CDC aman": hanya untuk level satu bit.
- "Semua register harus di-reset ke nol": register file sengaja tidak.
- "Jalur normal FSM yang lulus membuktikan pemulihan": tidak, kode ilegal harus dipaksa.
- "Clock turunan sama dengan clock enable": tidak; paket ini hanya memakai enable.
