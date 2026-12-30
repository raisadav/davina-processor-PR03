# Daftar OPEN dan NOT RUN, Hari 1

## Harus dikerjakan Davina

| Item | Status | Cara |
|---|---|---|
| Prediksi pribadi | terisi, asal jawaban sebagian OPEN | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md). 27 soal terisi: 24 benar, 1 benar sebagian, 1 keliru, 1 tidak dijawab. Diisi setelah hasil uji ada; baru 5 jawaban yang dikonfirmasi dikerjakan sendiri |
| Confidence check Bab 0 sampai 6, 146 pernyataan | jawaban tertulis 146 dari 146; pernyataan diri OPEN, 6 dari 146 | `CHxx/CONFIDENCE_CHECK.md` |
| Demonstrasi tanpa AI (10 poin) | OPEN | lima latihan sudah dibahas di [PEMBAHASAN_HARI1](PEMBAHASAN_HARI1.md); demonstrasinya memakai kasus baru |
| Tinjau dan setujui ADR | OPEN | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md), alasan tiap keputusan di [PEMBAHASAN_HARI1](PEMBAHASAN_HARI1.md) |
| Repositori dan commit baseline | OPEN | repo pribadi `raisadav/davina-processor-PR03`; menunggu diperiksa Davina dan diterima mentor |

## Butuh pihak lain

| Item | Status | Yang dibutuhkan |
|---|---|---|
| Reproduksi oleh rekan (ALU, register file, decode) | OPEN | orang lain menjalankan README di komputernya |
| Colab atau RTL baseline resmi | OPEN | jawaban pembimbing |
| Cek stok atau peminjaman board, alat, part, dan izin akses (WBS R4, Hari 1) | OPEN | mentor dan Davina; daftar isiannya di `evidence/davina/day-01/BOARD_D1.md` |
| Letak folder PR-03 di repo dan batas waktu pengumpulan | OPEN | jawaban pembimbing |

## Tidak dijalankan

| Item | Status | Alasan |
|---|---|---|
| Bab 7 sampai 18 | NOT RUN | Hari 2 sampai 4 |
| Notebook di Google Colab | NOT RUN | dijalankan di Jupyter dalam container; Colab butuh akun |
| STA, area, daya | NOT RUN | di luar cakupan Bab 0 sampai 6 |

## Batasan lingkungan

- RAM 8 GB: kompilasi Verilator lambat, jadi uji SVA dijalankan satu per satu.
- Icarus tidak mendukung SVA temporal; Verilator tidak mendukung nilai X. Karena itu dua-duanya dipakai, dan uji X hanya ada di Icarus.
- Simulasi RTL tidak menunjukkan metastabilitas atau pelanggaran setup/hold.
- "Challenge" yang disebut WBS: satu-satunya di Bab 0 sampai 18 adalah `SYS12-002 Evidence Boundary Challenge` di Bab 12 (Hari 3). Hari 1 tidak punya challenge.
