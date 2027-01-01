# Daftar OPEN dan NOT RUN, Hari 1, 2, dan 3

## Harus dikerjakan Davina

| Item | Status | Cara |
|---|---|---|
| Prediksi pribadi | terisi, asal jawaban sebagian OPEN | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md). 27 soal terisi: 24 benar, 1 benar sebagian, 1 keliru, 1 tidak dijawab. Diisi setelah hasil uji ada; baru 5 jawaban yang dikonfirmasi dikerjakan sendiri |
| Confidence check Bab 0 sampai 6, 146 pernyataan | jawaban tertulis 146 dari 146; pernyataan diri OPEN, 6 dari 146 | `CHxx/CONFIDENCE_CHECK.md` |
| Prediksi pribadi Hari 2, 16 soal | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI2_B.md](../LEMBAR_PREDIKSI_HARI2_B.md): 12 benar, 3 sebagian, 1 keliru, dinyatakan dikerjakan sendiri sesudah hasil uji ada. Empat jawaban awal yang dibantu AI diganti soal baru. Kunci berbantuan AI: [kunci belajar](../LEMBAR_PREDIKSI_HARI2_KUNCI.md) |
| Confidence check Bab 7 sampai 10, 79 pernyataan | jawaban tertulis 79 dari 79; pernyataan diri OPEN, 34 dari 79 | `CHxx/CONFIDENCE_CHECK.md` |
| Prediksi pribadi Hari 3, 16 soal | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI3.md](../LEMBAR_PREDIKSI_HARI3.md): 9 benar, 4 sebagian, 3 keliru, dinyatakan dikerjakan sendiri sesudah hasil uji ada. Koreksi 7 nomor ditulis Davina sesudah penjelasan pemeriksa, ketujuhnya benar |
| Confidence check Bab 11, 13, 14, 45 pernyataan | jawaban tertulis 45 dari 45; pernyataan diri OPEN, 38 dari 45 | `CHxx/CONFIDENCE_CHECK.md`, [jawaban Davina apa adanya](../JAWABAN_CONFIDENCE_HARI3.md), belum diuji mentor. Bab 12 tidak punya confidence check |
| Pembelaan lisan SYS12-004 | OPEN | [PEMBELAAN](../CH12/PEMBELAAN.md) |
| Demonstrasi tanpa AI (10 poin) | OPEN | lima latihan sudah dibahas di [PEMBAHASAN_HARI1](PEMBAHASAN_HARI1.md); demonstrasinya memakai kasus baru |
| Tinjau dan setujui ADR | Hari 2: ditinjau Davina, 9 dari 9; Hari 1: OPEN, 0 dari 11; Hari 3: ditinjau Davina, 9 dari 9 (8 setuju, 1 ragu: ADR-PL-002); pembimbing OPEN | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md), alasan tiap keputusan di [PEMBAHASAN_HARI1](PEMBAHASAN_HARI1.md) |
| Repositori dan commit baseline | OPEN | repo pribadi `raisadav/davina-processor-PR03`; menunggu diperiksa Davina dan diterima mentor |

## Butuh pihak lain

| Item | Status | Yang dibutuhkan |
|---|---|---|
| Reproduksi oleh rekan (Bab 0 sampai 14) | OPEN | orang lain menjalankan README di komputernya; reproduksi sendiri di salinan bersih sudah lulus ([Hari 1](../evidence/chapter00/REPRODUKSI.log), [Hari 2](../evidence/REPRODUKSI_HARI2.log), [Hari 3](../evidence/REPRODUKSI_HARI3.log)) |
| Paket dokumen asing untuk gate Bab 12 | OPEN | pembimbing memberi paket yang belum pernah dilihat Davina |
| Tinjauan manusia atas HDS-CORE, HDS-MC, HDS-PL, dan SYS12-005 | OPEN | rekan atau pembimbing |
| Usulan DOC12-003 (alamat di luar memori, waktu tulis) dan CR-001 (PC reset) | OPEN | keputusan pembimbing; rekomendasi CR-001: tolak |
| Colab atau RTL baseline resmi | OPEN | jawaban pembimbing |
| Cek stok atau peminjaman board, alat, part, dan izin akses (WBS R4, Hari 1) | OPEN | mentor dan Davina; daftar isiannya di `evidence/davina/day-01/BOARD_D1.md` |
| Letak folder PR-03 di repo dan batas waktu pengumpulan | OPEN | jawaban pembimbing |

## Tidak dijalankan

| Item | Status | Alasan |
|---|---|---|
| Bab 15 sampai 18 | NOT RUN | Hari 4 |
| Forwarding, stall, flush | NOT RUN | Bab 15 dan 16; pipeline hanya untuk program bebas hazard |
| Prosesor dengan SRAM IHP | NOT RUN | makronya baru diperiksa sendiri (SYS12-005) |
| Notebook di Google Colab | NOT RUN | dijalankan di Jupyter dalam container; Colab butuh akun |
| STA, area, daya | NOT RUN | di luar cakupan Bab 0 sampai 14; angka delay NB8-004 hipotetis |

## Batasan lingkungan

- RAM 8 GB: kompilasi Verilator lambat, jadi uji SVA dijalankan satu per satu.
- Icarus tidak mendukung SVA temporal; Verilator tidak mendukung nilai X. Karena itu dua-duanya dipakai, dan uji X hanya ada di Icarus.
- Simulasi RTL tidak menunjukkan metastabilitas atau pelanggaran setup/hold.
- "Challenge" yang disebut WBS: satu-satunya di Bab 0 sampai 18 adalah `SYS12-002 Evidence Boundary Challenge` di Bab 12, selesai di Hari 3.
- Batasan reset Bab 10 (instruksi di PC 0 belum ditahan) sudah ditutup di Bab 11, ADR-CORE-001. Modul Bab 10 sendiri tidak diubah.
- Kiriman Hari 2 diunggah ke repo pribadi dan Drive pada 2027-01-01, atas permintaan Davina.
- Hasil Hari 3 belum diunggah ke mana pun.
