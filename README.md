# PR-03: Processor Design, Davina Raisa Azahra

Kiriman harian Davina, tim Processor YEKVO (integrasi SoC, FPGA, CI). Repo pribadi.

| Hari | Isi | Status |
|---|---|---|
| 1 (`DAVINA-D01`) | Bab 0 sampai 6: logika, ALU, register file, decoder | **OPEN**, uji teknis lulus |
| 2 (`DAVINA-D02`) | Bab 7 sampai 10: program counter, datapath, unit kontrol, load dan store | **OPEN**, uji teknis lulus |
| 3 (`DAVINA-D03`) | Bab 11 sampai 14: prosesor single-cycle, dokumen teknik, multi-cycle, pipeline | **OPEN**, uji teknis lulus |
| 4 | Bab 15 sampai 18 | belum dikerjakan |

## Mulai membaca dari sini

1. Laporan: [Hari 1 (PDF)](PR-03/final/LAPORAN_HARI1.pdf), [Hari 2 (PDF)](PR-03/final/LAPORAN_HARI2.pdf), [Hari 3 (PDF)](PR-03/final/LAPORAN_HARI3.pdf)
2. Bukti dan cara mengulang uji: [Hari 1](evidence/davina/day-01/index.md), [Hari 2](evidence/davina/day-02/index.md), [Hari 3](evidence/davina/day-03/index.md)
3. [Status setiap tugas buku](PR-03/final/MATRIKS_TUGAS.md)
4. [Yang belum selesai](PR-03/final/OPEN_NOT_RUN.md)

## Hasil Hari 1

34 dari 34 latihan RTL lulus, 96 dari 96 kesalahan yang disisipkan tertangkap, 11 uji SVA lulus, dan 169 dari 169 pemeriksaan notebook lulus. Semuanya simulasi dan sintesis generik; belum ada klaim prosesor lengkap, FPGA, timing, atau silikon.

Belum selesai: pernyataan diri confidence check (6 dari 146), demonstrasi tanpa AI, tinjauan keputusan desain, cek board FPGA, dan reviewer.

## Hasil Hari 2

22 dari 22 latihan RTL lulus, 110 dari 110 kesalahan yang disisipkan tertangkap, 6 uji SVA lulus, dan 93 dari 93 pemeriksaan notebook lulus. Empat program (98 instruksi) sama dengan Spike. Rangkaian menjalankan 37 instruksi dasar RV32I di simulasi; `fence`, `ecall`, dan `ebreak` belum didukung, jadi belum RV32I lengkap.

Belum selesai: pernyataan diri confidence check (34 dari 79), demonstrasi tanpa AI, persetujuan mentor atas keputusan desain, dan reviewer.

## Hasil Hari 3

19 dari 19 latihan RTL lulus, 91 dari 91 kesalahan yang disisipkan tertangkap, dan 60 dari 60 pemeriksaan notebook lulus. Tiga prosesor (single-cycle, multi-cycle, pipeline) memberi hasil yang sama pada 326 program (6.103 instruksi). Model acuannya cocok dengan GNU dan Spike pada 26 program. Pipeline baru benar untuk program bebas hazard; forwarding, stall, dan flush ada di Bab 15 dan 16.

Jawaban Davina: [lembar prediksi](PR-03/LEMBAR_PREDIKSI_HARI3.md) (9 benar, 4 sebagian, 3 keliru), [confidence check](PR-03/final/JAWABAN_CONFIDENCE_HARI3.pdf) (38 dari 45), dan [tinjauan keputusan desain](PR-03/requirements/DECISION_RECORD.md) (8 setuju, 1 ragu). Jawaban yang keliru dibiarkan apa adanya.

Belum selesai: pembelaan lisan SYS12-004, demonstrasi tanpa AI, persetujuan mentor atas keputusan desain, dan reviewer.

## Susunan

```
├── wbs/                       tugas dari WBS R4
│   └── individual/davina.md
├── templates/manifest.json    format bukti harian
├── PR-03/
│   ├── CH00 ... CH14          per bab: JAWABAN.md, DIAGRAM.md, rtl, tb, model, notebook
│   ├── evidence/              log uji, waveform, vektor
│   ├── requirements/          spesifikasi blok dan keputusan desain
│   ├── final/                 laporan dan rangkuman
│   └── tools/                 skrip uji
└── evidence/davina/
    ├── day-01/                index.md, manifest.json, AI_LOG.md, LISENSI.md, BOARD_D1.md
    ├── day-02/                index.md, manifest.json, AI_LOG.md
    └── day-03/                index.md, manifest.json, AI_LOG.md
```

Pekerjaan ini dibantu AI; rinciannya di AI_LOG [Hari 1](evidence/davina/day-01/AI_LOG.md), [Hari 2](evidence/davina/day-02/AI_LOG.md), dan [Hari 3](evidence/davina/day-03/AI_LOG.md). Berkas di `wbs/` dan `templates/` berasal dari repo YEKVO, bukan buatan Davina.
