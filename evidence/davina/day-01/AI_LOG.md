# Catatan pemakaian AI, Hari 1

**Alat:** Claude Code, model `claude-opus-5-6`. **Tanggal:** 29 sampai 30 Desember 2026.

RTL, testbench, model acuan, notebook, jawaban latihan, dan naskah laporan ditulis AI dari WBS dan buku. Davina belum menandai bagian mana yang sudah ditinjau dan dipahami; lihat kolom terakhir.

## Permintaan ke AI (diringkas, bukan kutipan)

| No | Permintaan | Keluaran | Ditinjau Davina |
|---|---|---|---|
| 1 | Baca buku dan WBS, siapkan toolchain, model, baseline RTL, dan panduan | susunan folder, `lab.bat`, `tools/`, `PANDUAN_PERSIAPAN.md` | OPEN |
| 2 | Kerjakan Hari 1 keseluruhan (Bab 0 sampai 6) | `CH00` sampai `CH06`, `requirements/`, `evidence/`, `final/` | OPEN |
| 3 | Pastikan semua exercise track, mini-project, confidence check, challenge, dan artefak tercakup | audit 80 tugas, tambahan mutan, `MATRIKS_TUGAS.md` | OPEN |
| 4 | Buat laporan Word berisi tabel, waveform, dan coverage | `LAPORAN_HARI1.docx` dan PDF | sebagian: Word mencatat penyuntingan 30 Desember |
| 5 | Baca repo YEKVO dan siapkan kiriman Hari 1 | folder ini | OPEN |
| 6 | Cocokkan kiriman dengan acceptance `DAVINA-D01` di WBS R4 | `CHxx/DIAGRAM.md`, waveform mentah RTL benar, model Bab 0, daftar cek board | OPEN |
| 7 | Bantu menyelesaikan bagian yang belum selesai | tanya jawab prediksi Bab 0 sampai 6, enam centang confidence check | jawaban dari Davina; hasil akhir OPEN |

## Perubahan yang berasal dari tinjauan AI

Ada di [AI_REVIEW_BAB1-6](../../../PR-03/evidence/AI_REVIEW_BAB1-6.md) dan [CHANGE_CONTROL](../../../PR-03/requirements/CHANGE_CONTROL.md). Diff per permintaan tidak tersedia, karena pekerjaan Hari 1 belum dicatat di Git saat dibuat.

## Batas

- Model acuan dan RTL ditulis AI yang sama, jadi tidak sepenuhnya independen. Risikonya dikurangi dengan 96 mutan, simulator kedua, dan assembler GNU.
- Prediksi: soal, bekal konsep, koreksi, dan pengetikan ke lembar oleh AI; jawabannya dari Davina lewat chat. Davina menyatakan lima jawaban pertama dikerjakan sendiri. Asal jawaban lainnya belum dikonfirmasi. Tiga jawaban yang belum diketahui atau keliru dijelaskan AI dan ditandai di lembar.
- Confidence check: enam centang diketik AI berdasarkan jawaban Davina di chat, belum diperiksa ulang oleh Davina. Sisanya kosong.
- Demonstrasi tanpa AI belum dilakukan.
