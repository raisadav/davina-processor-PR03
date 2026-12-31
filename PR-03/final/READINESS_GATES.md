# Readiness gate Bab 1 sampai 10

Buku menutup setiap bab dengan gate sendiri. **Teknis** dinilai dari bukti. **Penuh** baru tercapai setelah bagian Davina dan rekan selesai, jadi belum ada gate yang ditandai lulus penuh.

| Bab | Teknis | Penuh | Yang masih menahan |
|---|---|---|---|
| 1 | terpenuhi | OPEN | Davina mempertahankan confidence check tanpa AI |
| 2 | terpenuhi | OPEN | confidence check |
| 3 | terpenuhi | OPEN | reproduksi rekan, confidence check |
| 4 | terpenuhi | OPEN | tinjauan rekan, confidence check |
| 5 | terpenuhi | OPEN | tinjauan HDS oleh manusia, confidence check |
| 6 | terpenuhi | OPEN | tinjauan rekan, confidence check |
| 7 | terpenuhi | OPEN | confidence check |
| 8 | terpenuhi | OPEN | confidence check |
| 9 | terpenuhi | OPEN | reproduksi di lingkungan bersih lain, confidence check |
| 10 | terpenuhi | OPEN | reproduksi di lingkungan bersih lain, confidence check |

## Rincian

| Bab | Syarat gate | Bukti |
|---|---|---|
| 1 | uji notebook lulus | NB_CH01 |
| 1 | regresi unit logika dan mask lulus, satu defect terdeteksi dan diperbaiki | RTL01-001, RTL01-002 |
| 1 | latihan bitfield ISA selesai | ISA01-001 sampai 003 |
| 2 | NB02, RTL02, ISA02, dan router punya bukti; defect terdeteksi; regresi bersih | [MATRIKS_TUGAS](MATRIKS_TUGAS.md) |
| 3 | NB3, RTL3, ISA3, dan sequencer punya bukti temporal | log dan `_sva.log` |
| 3 | defect reset, tahan, wrap, pemulihan, dan latensi terdeteksi | RTL3-002 M1 dan M3, RTL3-003 M1, RTL3-005 M2 dan M5, RTL3-006 M1 |
| 4 | NB4, RTL4, ISA4, dan rilis ALU memenuhi kontrak; mutan gagal; sintesis tanpa latch | [RILIS_ALU](RILIS_ALU.md) |
| 4, 5, 6 | lingkungan bersih lain bisa mengulang hasil | [REPRODUKSI.log](../evidence/chapter00/REPRODUKSI.log): container dan folder baru, tetapi komputer yang sama |
| 5 | ADR-RF-001 dan ADR-RF-002 tercatat | [DECISION_RECORD](../requirements/DECISION_RECORD.md) |
| 5 | model lulus; RTL tanpa reset atau ikatan teknologi | NB5-001, inspeksi |
| 5 | uji x0, tulis, dua baca, alamat sama, WE, tabrakan, dan acak lulus | RTL5-004 |
| 5 | sifat x0 dan kendali dikenal aktif | sva_regfile, rf_kendali_dikenal, injeksi we = x |
| 5 | integrasi menjaga perilaku ALU beku | RTL5-005 |
| 6 | setiap latihan mencatat tujuh kolom | [CH06/JAWABAN](../CH06/JAWABAN.md) |
| 6 | field dan immediate sama dengan oracle independen | RTL6-001, RTL6-002, silang GNU |
| 6 | setiap pasangan OP dan OP-IMM sah sampai ke kode ALU beku; yang cacat terdeteksi; opcode lain tidak salah digolongkan | RTL6-003, RTL6-004 |
| 6 | mutan field, immediate, dan fungsi gagal; antarmuka ALU dan register file tidak berubah | RTL6-001 sampai 005, [CHANGE_CONTROL](../requirements/CHANGE_CONTROL.md) |
| 7 | NB7, RTL7, ISA7 memenuhi tujuh kolom | [CH07/JAWABAN](../CH07/JAWABAN.md) |
| 7 | reset, urut, enam relasi diambil dan tidak, signedness, target maju dan mundur, link, bit 0 | RTL7-001 sampai 005 |
| 7 | misaligned tidak disebut trap; mutan gagal; antarmuka Bab 4 sampai 6 tetap | RTL7-003 M8, RTL7-004 M3, [CHANGE_CONTROL](../requirements/CHANGE_CONTROL.md) |
| 8 | NB8, RTL8, ISA8 memenuhi tujuh kolom | [CH08/JAWABAN](../CH08/JAWABAN.md) |
| 8 | semua selector, dua kelas selector ilegal, alias rd, x0, commit ditahan | RTL8-001 sampai 005, sva_datapath |
| 9 | NB9, RTL9, ISA9 memenuhi tujuh kolom | [CH09/JAWABAN](../CH09/JAWABAN.md) |
| 9 | setiap kelas supported benar; LOAD, STORE, MISC-MEM, SYSTEM deferred; yang cacat ditolak; tidak commit | RTL9-001, 002, 005 |
| 10 | NB10, RTL10, ISA10 memenuhi tujuh kolom; matriks tanpa yatim | [CH10/JAWABAN](../CH10/JAWABAN.md), NB10-001 |
| 10 | funct3, semua jalur byte, alignment, load x0, store tidak menulis rd, kode 3 tetap cadangan | RTL10-001 sampai 005 |

Lulus gate hanya berarti RTL belajar ini lulus uji yang tercatat. Itu bukan penutupan timing, kesiapan foundry, atau bukti silikon.
