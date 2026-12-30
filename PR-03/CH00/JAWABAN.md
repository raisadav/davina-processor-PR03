# Jawaban Bab 0: sebelum membangun prosesor (PR-D1.00)

| Item | Status | Bukti |
|---|---|---|
| Eksperimen pertama: gerbang AND, PASS-FAIL-PASS | DONE | [log](../evidence/chapter00/CH00-AND.log), [waveform gagal](../evidence/chapter00/CH00-AND_M1_gelombang.svg) |
| Versi alat dan cek lingkungan | DONE | [00_lingkungan.txt](../evidence/00_lingkungan.txt) |
| README berisi setup dan perintah | DONE | [README.md](../README.md) |
| Catatan notebook teknik satu halaman | DONE | [CATATAN_TEKNIK.md](../evidence/chapter00/CATATAN_TEKNIK.md) |
| Catatan review AI awal | DONE | [ai_review.md](../evidence/chapter00/ai_review.md) |
| Batasan lingkungan yang masih terbuka | DONE | [final/OPEN_NOT_RUN.md](../final/OPEN_NOT_RUN.md) |
| Reproduksi di folder bersih hanya dari README | DONE (oleh AI, komputer yang sama) | [REPRODUKSI.log](../evidence/chapter00/REPRODUKSI.log) |
| Repositori git dengan commit baseline | OPEN | dilakukan Davina dengan identitasnya sendiri |
| Reproduksi oleh orang lain | OPEN | butuh rekan |

## Prediksi dan hasil gerbang AND

| a | b | y (AND) | y (mutan OR) | Terlihat beda |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | tidak |
| 0 | 1 | 0 | 1 | **ya, kegagalan pertama** |
| 1 | 0 | 0 | 1 | ya |
| 1 | 1 | 1 | 1 | tidak |

Prediksi: uji yang hanya memakai 00 dan 11 akan meloloskan OR. Hasil: `FAIL t=2 a=0 b=1 y=1 expected=0`, sesuai prediksi.

## Pertanyaan yang perlu diajukan ke AI, dan jawabannya untuk contoh ini

- **Defect apa yang membuat testbench lulus padahal salah?** Harapan yang dihitung dengan `a & b` dari berkas RTL yang sama, atau loop yang berhenti sebelum 01 dan 10. Karena itu harapannya literal tabel dan jumlah pemeriksaan ikut dicetak.
- **Apa beda kontrak dan implementasi?** Kontraknya "y = 1 hanya bila keduanya 1". `assign y = a & b` hanyalah satu cara memenuhinya.
- **Mengapa blok ini belum boleh disebut selesai untuk silikon?** Belum ada timing, daya, tata letak, atau target teknologi.

Bab 0 tidak punya bagian latihan RTL/ISA terpisah. Yang wajib adalah mini-project baseline (0.9.1) dan confidence check.
