# Tinjauan AI terbatas, Bab 11 sampai 14

Mengikuti prompt tinjauan terbatas di tiap bab: periksa daftar tertentu, sebutkan bukti per temuan, jangan mendesain ulang.

**Batas:** peninjaunya AI yang sama dengan penulis RTL, jadi ini **bukan** tinjauan independen. Yang bisa dipercaya adalah kolom bukti, karena bisa dijalankan ulang. Tinjauan manusia: OPEN.

## Temuan yang ditindaklanjuti

| No | Temuan | Bukti | Tindakan |
|---|---|---|---|
| 1 | Selama reset, instruksi di alamat 0 bisa menulis register dan memori | RTL11-005 M2, M3 | status melihat reset (ADR-CORE-001); menutup temuan nomor 4 Bab 7 sampai 10 |
| 2 | Listing 13.3 di buku commit diam-diam dari kode state asing, padahal HDS-MC-045 meminta pelaporan | RTL13-005 M12, M13 | mengikuti HDS (ADR-MC-003) |
| 3 | Mutan "store menulis register" tidak terlihat bila bit [11:7] nol | RTL11-005 M7 | program `lane` memakai bit [11:7] bukan nol |
| 4 | Register instruksi yang selalu terbuka tidak terlihat dengan memori yang menjawab seketika | RTL13-005 M4 | testbench memberi kata acak di luar FETCH |
| 5 | Prediksi kami untuk RTL13-005 M2 meleset satu baris | catatan akar masalah di [CH13](../CH13/JAWABAN.md) | prediksi diperbaiki, alasannya ditulis |
| 6 | Contoh cacat HDS-PL-026 di buku menyebut ID/EX, tetapi nilainya berasal dari IF/ID | HDS14-001 M1, M2 | dua-duanya diuji, perbedaannya dicatat |
| 7 | Store di WB dan load di MEM berebut satu port memori | GATE3 store-lalu-load | store didahulukan; kombinasinya dilarang profil (ADR-PL-002), milik Bab 15 |
| 8 | Instruksi muda yang sudah di pipa bisa commit sesudah instruksi yang ditolak | RTL14-005 M11 | `berhenti_q` mencabut izinnya (ADR-PL-003) |
| 9 | Alamat di luar memori dan waktu tulis memori tidak tertulis di HDS | DOC12-003 | diajukan sebagai revisi; belum diubah |
| 10 | SRAM IHP tidak menjawab di siklus yang sama | [SYS12-005.log](chapter12/SYS12-005.log) | dicatat sebagai risiko integrasi |

## Daftar periksa per bab

| Bab | Yang diperiksa | Vektor yang membantahnya | Hasil |
|---|---|---|---|
| 11 | efek saat ditolak: register, memori, PC | RTL11-005 M8, M9, M10, M11 | bersih |
| 11 | kode writeback 3 dipakai, Bab 9 diubah diam-diam | RTL11-005 M4; hash sumber tetap | bersih |
| 11 | load x0 dibatalkan, store menulis register | RTL11-005 M6, M7 | bersih |
| 12 | kutipan tanpa revisi dianggap berlaku | 16 dari 20 berkas tidak menyebut revisi | dicatat sebagai tidak diketahui |
| 12 | kontradiksi diputuskan otomatis | NB12-004: kedua sumber selalu ditampilkan | bersih |
| 13 | efek sebelum COMMIT | RTL13-005 M1, M2, M3, M9 | bersih |
| 13 | nilai sementara basi atau tertimpa | RTL13-005 M4, M5, M6, M8 | bersih |
| 13 | disebut lebih cepat atau pipeline | inspeksi | tidak ada klaim |
| 14 | valid dan isi terpisah | RTL14-001, RTL14-005 M1, M4 | bersih |
| 14 | tujuan atau data dari token lain | RTL14-005 M9, M10 | bersih |
| 14 | efek dari slot kosong | RTL14-005 M2, M3, M5 | bersih |
| 14 | hazard disembunyikan dengan NOP | pemeriksa profil menolak programnya lebih dulu | bersih |

## Klaim yang ditolak

- "Pipeline lebih cepat": periode clock belum diukur.
- "Pipeline sudah bisa menjalankan program biasa": belum, hanya yang bebas hazard.
- "Semua mutan tertangkap berarti bebas bug": tidak. Itu hanya menunjukkan pengujinya peka terhadap cacat yang dicoba.
- "Sama dengan Spike berarti lulus kepatuhan RISC-V": tidak.
