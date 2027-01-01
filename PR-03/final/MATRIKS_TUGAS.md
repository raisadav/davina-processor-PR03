# Matriks tugas asli, Hari 1 sampai 3

Dibuat `tools/matriks.py`. WBS menyatakan daftar work package hanya pengelompokan, jadi yang dihitung di sini adalah setiap tugas asli di buku. DONE berarti buktinya ada dan pemeriksaannya lulus: untuk RTL termasuk mutan yang gagal dan PASS setelah repair.

## Bab 0 (PR-D1.00)

| Tugas | Status | Bukti |
|---|---|---|
| Gerbang AND, PASS-FAIL-PASS | DONE | [CH00-AND.log](../evidence/chapter00/CH00-AND.log) |
| Versi alat | DONE | [00_lingkungan.txt](../evidence/00_lingkungan.txt) |
| README setup dan perintah | DONE | [README.md](../README.md) |
| Catatan teknik satu halaman | DONE | [CATATAN_TEKNIK.md](../evidence/chapter00/CATATAN_TEKNIK.md) |
| Catatan ai_review | DONE | [ai_review.md](../evidence/chapter00/ai_review.md) |
| Daftar batasan lingkungan | DONE | [OPEN_NOT_RUN.md](../final/OPEN_NOT_RUN.md) |
| Reproduksi di folder bersih | DONE | [REPRODUKSI.log](../evidence/chapter00/REPRODUKSI.log) |
| Repositori dan commit baseline | OPEN, Davina | [OPEN_NOT_RUN.md](../final/OPEN_NOT_RUN.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH00/CONFIDENCE_CHECK.md) |

## Bab 1 (PR-D1.01)

| Tugas | Status | Bukti |
|---|---|---|
| NB01-001 | DONE | [NB_CH01.ipynb](../CH01/notebook/NB_CH01.ipynb), [NB01-001_defect_ambang4.csv](../evidence/chapter01/NB01-001_defect_ambang4.csv), [NB01-001_defect_ambang9.csv](../evidence/chapter01/NB01-001_defect_ambang9.csv), [NB01-001_sweep4.csv](../evidence/chapter01/NB01-001_sweep4.csv) |
| NB01-002 | DONE | [NB_CH01.ipynb](../CH01/notebook/NB_CH01.ipynb), [NB01-002_AND.csv](../evidence/chapter01/NB01-002_AND.csv), [NB01-002_execute_allowed.csv](../evidence/chapter01/NB01-002_execute_allowed.csv), [NB01-002_OR.csv](../evidence/chapter01/NB01-002_OR.csv), [NB01-002_XOR.csv](../evidence/chapter01/NB01-002_XOR.csv) |
| RTL01-001 | DONE | [RTL01-001.log](../evidence/chapter01/RTL01-001.log) |
| RTL01-002 | DONE | [RTL01-002.log](../evidence/chapter01/RTL01-002.log) |
| RTL01-003 | DONE | [RTL01-003.log](../evidence/chapter01/RTL01-003.log) |
| ISA01-001 | DONE | [NB_CH01.ipynb](../CH01/notebook/NB_CH01.ipynb) |
| ISA01-002 | DONE | [NB_CH01.ipynb](../CH01/notebook/NB_CH01.ipynb), [ISA01-002_fields.csv](../evidence/chapter01/ISA01-002_fields.csv) |
| ISA01-003 | DONE | [NB_CH01.ipynb](../CH01/notebook/NB_CH01.ipynb) |
| Mini-project Bitfield Inspector | DONE | [MP01-BITFIELD.log](../evidence/chapter01/MP01-BITFIELD.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB1-6.md](../evidence/AI_REVIEW_BAB1-6.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | OPEN, Davina | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH01/CONFIDENCE_CHECK.md) |

## Bab 2 (PR-D1.02)

| Tugas | Status | Bukti |
|---|---|---|
| NB02-001 | DONE | [NB_CH02.ipynb](../CH02/notebook/NB_CH02.ipynb), [NB02-001_decoder.csv](../evidence/chapter02/NB02-001_decoder.csv) |
| NB02-002 | DONE | [NB_CH02.ipynb](../CH02/notebook/NB_CH02.ipynb), [NB02-002_kesetaraan.csv](../evidence/chapter02/NB02-002_kesetaraan.csv) |
| NB02-003 | DONE | [NB_CH02.ipynb](../CH02/notebook/NB_CH02.ipynb), [NB02-003_jalur.csv](../evidence/chapter02/NB02-003_jalur.csv) |
| RTL02-001 | DONE | [RTL02-001.log](../evidence/chapter02/RTL02-001.log) |
| RTL02-002 | DONE | [RTL02-002.log](../evidence/chapter02/RTL02-002.log) |
| RTL02-003 | DONE | [RTL02-003.log](../evidence/chapter02/RTL02-003.log) |
| RTL02-004 | DONE | [RTL02-004.log](../evidence/chapter02/RTL02-004.log) |
| ISA02-001 | DONE | [NB_CH02.ipynb](../CH02/notebook/NB_CH02.ipynb), [ISA02-001_opcode.csv](../evidence/chapter02/ISA02-001_opcode.csv) |
| ISA02-002 | DONE | [NB_CH02.ipynb](../CH02/notebook/NB_CH02.ipynb) |
| ISA02-003 | DONE | [NB_CH02.ipynb](../CH02/notebook/NB_CH02.ipynb), [ISA02-003_extend.csv](../evidence/chapter02/ISA02-003_extend.csv) |
| Mini-project Instruction Field Router | DONE | [MP02-ROUTER.log](../evidence/chapter02/MP02-ROUTER.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB1-6.md](../evidence/AI_REVIEW_BAB1-6.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | OPEN, Davina | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH02/CONFIDENCE_CHECK.md) |

## Bab 3 (PR-D1.03)

| Tugas | Status | Bukti |
|---|---|---|
| NB3-001 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [NB3-001_cuplikan.csv](../evidence/chapter03/NB3-001_cuplikan.csv) |
| NB3-002 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [NB3-002_enable.csv](../evidence/chapter03/NB3-002_enable.csv) |
| NB3-003 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [NB3-003_pencacah.csv](../evidence/chapter03/NB3-003_pencacah.csv) |
| NB3-004 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [NB3-004_keluaran.csv](../evidence/chapter03/NB3-004_keluaran.csv) |
| NB3-005 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [NB3-005_waktu.csv](../evidence/chapter03/NB3-005_waktu.csv) |
| NB3-006 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [NB3-006_sinkronisator.csv](../evidence/chapter03/NB3-006_sinkronisator.csv) |
| RTL3-001 | DONE | [RTL3-001.log](../evidence/chapter03/RTL3-001.log) |
| RTL3-002 | DONE | [RTL3-002.log](../evidence/chapter03/RTL3-002.log) |
| RTL3-003 | DONE | [RTL3-003.log](../evidence/chapter03/RTL3-003.log) |
| RTL3-004 | DONE | [RTL3-004.log](../evidence/chapter03/RTL3-004.log) |
| RTL3-005 | DONE | [RTL3-005.log](../evidence/chapter03/RTL3-005.log) |
| RTL3-006 | DONE | [RTL3-006.log](../evidence/chapter03/RTL3-006.log) |
| ISA3-001 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [ISA3-001_pc.csv](../evidence/chapter03/ISA3-001_pc.csv) |
| ISA3-002 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [ISA3-002_persistensi.csv](../evidence/chapter03/ISA3-002_persistensi.csv) |
| ISA3-003 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [ISA3-003_retire.csv](../evidence/chapter03/ISA3-003_retire.csv) |
| ISA3-004 | DONE | [NB_CH03.ipynb](../CH03/notebook/NB_CH03.ipynb), [ISA3-004_inventaris.csv](../evidence/chapter03/ISA3-004_inventaris.csv) |
| Mini-project Verified Control Sequencer | DONE | [MP03-SEQUENCER.log](../evidence/chapter03/MP03-SEQUENCER.log) |
| Notice and Predict 3.1.1 | DONE | [NP3-GAMBAR31.log](../evidence/chapter03/NP3-GAMBAR31.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB1-6.md](../evidence/AI_REVIEW_BAB1-6.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | OPEN, Davina | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH03/CONFIDENCE_CHECK.md) |

## Bab 4 (PR-D1.04)

| Tugas | Status | Bukti |
|---|---|---|
| NB4-001 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [NB4-001_aritmetika.csv](../evidence/chapter04/NB4-001_aritmetika.csv), [NB4-001_batas4.csv](../evidence/chapter04/NB4-001_batas4.csv) |
| NB4-002 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [NB4-002_uji_unit.csv](../evidence/chapter04/NB4-002_uji_unit.csv) |
| NB4-003 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [NB4-003_distribusi.csv](../evidence/chapter04/NB4-003_distribusi.csv) |
| NB4-004 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [NB4-004_kelas.csv](../evidence/chapter04/NB4-004_kelas.csv) |
| RTL4-001 | DONE | [RTL4-001.log](../evidence/chapter04/RTL4-001.log) |
| RTL4-002 | DONE | [RTL4-002.log](../evidence/chapter04/RTL4-002.log) |
| RTL4-003 | DONE | [RTL4-003.log](../evidence/chapter04/RTL4-003.log) |
| RTL4-004 | DONE | [RTL4-004.log](../evidence/chapter04/RTL4-004.log) |
| RTL4-005 | DONE | [RTL4-005.log](../evidence/chapter04/RTL4-005.log) |
| ISA4-001 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [ISA4-001_pemetaan.csv](../evidence/chapter04/ISA4-001_pemetaan.csv) |
| ISA4-002 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb) |
| ISA4-003 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [ISA4-003_geser.csv](../evidence/chapter04/ISA4-003_geser.csv) |
| ISA4-004 | DONE | [NB_CH04.ipynb](../CH04/notebook/NB_CH04.ipynb), [ISA4-004_jejak.csv](../evidence/chapter04/ISA4-004_jejak.csv) |
| Mini-project Verified ALU Release Candidate | DONE | [RTL4-005.log](../evidence/chapter04/RTL4-005.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB1-6.md](../evidence/AI_REVIEW_BAB1-6.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | OPEN, Davina | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH04/CONFIDENCE_CHECK.md) |

## Bab 5 (PR-D1.05)

| Tugas | Status | Bukti |
|---|---|---|
| NB5-001 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb), [NB5-001_indeks.csv](../evidence/chapter05/NB5-001_indeks.csv) |
| NB5-002 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb), [NB5-002_tabrakan.csv](../evidence/chapter05/NB5-002_tabrakan.csv) |
| NB5-003 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb) |
| NB5-004 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb), [NB5-004_mutasi.csv](../evidence/chapter05/NB5-004_mutasi.csv) |
| RTL5-001 | DONE | [RTL5-001.log](../evidence/chapter05/RTL5-001.log) |
| RTL5-002 | DONE | [RTL5-002.log](../evidence/chapter05/RTL5-002.log) |
| RTL5-003 | DONE | [RTL5-003.log](../evidence/chapter05/RTL5-003.log) |
| RTL5-004 | DONE | [RTL5-004.log](../evidence/chapter05/RTL5-004.log) |
| RTL5-005 | DONE | [RTL5-005.log](../evidence/chapter05/RTL5-005.log) |
| ISA5-001 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb), [ISA5-001_alamat.csv](../evidence/chapter05/ISA5-001_alamat.csv) |
| ISA5-002 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb) |
| ISA5-003 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb), [ISA5-003_jejak.csv](../evidence/chapter05/ISA5-003_jejak.csv) |
| ISA5-004 | DONE | [NB_CH05.ipynb](../CH05/notebook/NB_CH05.ipynb) |
| Mini-project Verified Register-ALU Slice | DONE | [RTL5-005.log](../evidence/chapter05/RTL5-005.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB1-6.md](../evidence/AI_REVIEW_BAB1-6.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | OPEN, Davina | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH05/CONFIDENCE_CHECK.md) |

## Bab 6 (PR-D1.06)

| Tugas | Status | Bukti |
|---|---|---|
| NB6-001 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [NB6-001_fields.csv](../evidence/chapter06/NB6-001_fields.csv) |
| NB6-002 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [NB6-002_batas.csv](../evidence/chapter06/NB6-002_batas.csv) |
| NB6-003 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [NB6-003_oracle.csv](../evidence/chapter06/NB6-003_oracle.csv) |
| NB6-004 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [NB6-004_matriks.csv](../evidence/chapter06/NB6-004_matriks.csv) |
| RTL6-001 | DONE | [RTL6-001.log](../evidence/chapter06/RTL6-001.log) |
| RTL6-002 | DONE | [RTL6-002.log](../evidence/chapter06/RTL6-002.log) |
| RTL6-003 | DONE | [RTL6-003.log](../evidence/chapter06/RTL6-003.log) |
| RTL6-004 | DONE | [RTL6-004.log](../evidence/chapter06/RTL6-004.log) |
| RTL6-005 | DONE | [RTL6-005.log](../evidence/chapter06/RTL6-005.log) |
| ISA6-001 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [ISA6_GNU.log](../evidence/chapter06/ISA6_GNU.log) |
| ISA6-002 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [ISA6_GNU.log](../evidence/chapter06/ISA6_GNU.log) |
| ISA6-003 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [ISA6-003_batas.csv](../evidence/chapter06/ISA6-003_batas.csv), [ISA6_GNU.log](../evidence/chapter06/ISA6_GNU.log) |
| ISA6-004 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [ISA6_GNU.log](../evidence/chapter06/ISA6_GNU.log) |
| ISA6-005 | DONE | [NB_CH06.ipynb](../CH06/notebook/NB_CH06.ipynb), [ISA6_GNU.log](../evidence/chapter06/ISA6_GNU.log) |
| Mini-project Machine Word to ALU Evidence | DONE | [RTL6-005.log](../evidence/chapter06/RTL6-005.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB1-6.md](../evidence/AI_REVIEW_BAB1-6.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | OPEN, Davina | [LEMBAR_PREDIKSI.md](../LEMBAR_PREDIKSI.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH06/CONFIDENCE_CHECK.md) |

## Bab 7 (PR-D2.07)

| Tugas | Status | Bukti |
|---|---|---|
| NB7-001 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [NB7-001_transisi.csv](../evidence/chapter07/NB7-001_transisi.csv) |
| NB7-002 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [NB7-002_matriks.csv](../evidence/chapter07/NB7-002_matriks.csv) |
| NB7-003 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [NB7-003_oracle.csv](../evidence/chapter07/NB7-003_oracle.csv) |
| NB7-004 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [NB7-004_mutasi.csv](../evidence/chapter07/NB7-004_mutasi.csv) |
| RTL7-001 | DONE | [RTL7-001.log](../evidence/chapter07/RTL7-001.log) |
| RTL7-002 | DONE | [RTL7-002.log](../evidence/chapter07/RTL7-002.log) |
| RTL7-003 | DONE | [RTL7-003.log](../evidence/chapter07/RTL7-003.log) |
| RTL7-004 | DONE | [RTL7-004.log](../evidence/chapter07/RTL7-004.log) |
| RTL7-005 | DONE | [RTL7-005.log](../evidence/chapter07/RTL7-005.log) |
| ISA7-001 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [ISA7_GNU.log](../evidence/chapter07/ISA7_GNU.log), [ISA7_SPIKE.log](../evidence/chapter07/ISA7_SPIKE.log) |
| ISA7-002 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [ISA7_GNU.log](../evidence/chapter07/ISA7_GNU.log), [ISA7_SPIKE.log](../evidence/chapter07/ISA7_SPIKE.log) |
| ISA7-003 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [ISA7_GNU.log](../evidence/chapter07/ISA7_GNU.log), [ISA7_SPIKE.log](../evidence/chapter07/ISA7_SPIKE.log) |
| ISA7-004 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [ISA7_GNU.log](../evidence/chapter07/ISA7_GNU.log), [ISA7_SPIKE.log](../evidence/chapter07/ISA7_SPIKE.log) |
| ISA7-005 | DONE | [NB_CH07.ipynb](../CH07/notebook/NB_CH07.ipynb), [ISA7_GNU.log](../evidence/chapter07/ISA7_GNU.log), [ISA7_SPIKE.log](../evidence/chapter07/ISA7_SPIKE.log) |
| Mini-project Verified Control-Flow Explorer | DONE | [RTL7-005.log](../evidence/chapter07/RTL7-005.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB7-10.md](../evidence/AI_REVIEW_BAB7-10.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI2_B.md](../LEMBAR_PREDIKSI_HARI2_B.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH07/CONFIDENCE_CHECK.md) |

## Bab 8 (PR-D2.08)

| Tugas | Status | Bukti |
|---|---|---|
| NB8-001 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [nb8_001_route_table.csv](../evidence/chapter08/nb8_001_route_table.csv) |
| NB8-002 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb) |
| NB8-003 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [NB8-003_alias.csv](../evidence/chapter08/NB8-003_alias.csv) |
| NB8-004 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [NB8-004_sensitivitas.csv](../evidence/chapter08/NB8-004_sensitivitas.csv) |
| RTL8-001 | DONE | [RTL8-001.log](../evidence/chapter08/RTL8-001.log) |
| RTL8-002 | DONE | [RTL8-002.log](../evidence/chapter08/RTL8-002.log) |
| RTL8-003 | DONE | [RTL8-003.log](../evidence/chapter08/RTL8-003.log) |
| RTL8-004 | DONE | [RTL8-004.log](../evidence/chapter08/RTL8-004.log) |
| RTL8-005 | DONE | [RTL8-005.log](../evidence/chapter08/RTL8-005.log) |
| ISA8-001 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [ISA8_GNU.log](../evidence/chapter08/ISA8_GNU.log), [ISA8_SPIKE.log](../evidence/chapter08/ISA8_SPIKE.log) |
| ISA8-002 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [ISA8_GNU.log](../evidence/chapter08/ISA8_GNU.log), [ISA8_SPIKE.log](../evidence/chapter08/ISA8_SPIKE.log) |
| ISA8-003 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [ISA8_GNU.log](../evidence/chapter08/ISA8_GNU.log), [ISA8_SPIKE.log](../evidence/chapter08/ISA8_SPIKE.log) |
| ISA8-004 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [ISA8_GNU.log](../evidence/chapter08/ISA8_GNU.log), [ISA8_SPIKE.log](../evidence/chapter08/ISA8_SPIKE.log) |
| ISA8-005 | DONE | [NB_CH08.ipynb](../CH08/notebook/NB_CH08.ipynb), [ISA8_GNU.log](../evidence/chapter08/ISA8_GNU.log), [ISA8_SPIKE.log](../evidence/chapter08/ISA8_SPIKE.log) |
| Mini-project Controlled One-Cycle Execution Slice | DONE | [RTL8-005.log](../evidence/chapter08/RTL8-005.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB7-10.md](../evidence/AI_REVIEW_BAB7-10.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI2_B.md](../LEMBAR_PREDIKSI_HARI2_B.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH08/CONFIDENCE_CHECK.md) |

## Bab 9 (PR-D2.09)

| Tugas | Status | Bukti |
|---|---|---|
| NB9-001 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [nb9_001_control_table.csv](../evidence/chapter09/nb9_001_control_table.csv) |
| NB9-002 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb) |
| NB9-003 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [NB9-003_mutasi.csv](../evidence/chapter09/NB9-003_mutasi.csv) |
| NB9-004 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [NB9-004_jejak.csv](../evidence/chapter09/NB9-004_jejak.csv) |
| RTL9-001 | DONE | [RTL9-001.log](../evidence/chapter09/RTL9-001.log) |
| RTL9-002 | DONE | [RTL9-002.log](../evidence/chapter09/RTL9-002.log) |
| RTL9-003 | DONE | [RTL9-003.log](../evidence/chapter09/RTL9-003.log) |
| RTL9-004 | DONE | [RTL9-004.log](../evidence/chapter09/RTL9-004.log) |
| RTL9-005 | DONE | [RTL9-005.log](../evidence/chapter09/RTL9-005.log) |
| ISA9-001 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [ISA9_GNU.log](../evidence/chapter09/ISA9_GNU.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log) |
| ISA9-002 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [ISA9_GNU.log](../evidence/chapter09/ISA9_GNU.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log) |
| ISA9-003 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [ISA9_GNU.log](../evidence/chapter09/ISA9_GNU.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log) |
| ISA9-004 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [ISA9_GNU.log](../evidence/chapter09/ISA9_GNU.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log) |
| ISA9-005 | DONE | [NB_CH09.ipynb](../CH09/notebook/NB_CH09.ipynb), [ISA9_GNU.log](../evidence/chapter09/ISA9_GNU.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log) |
| Mini-project Instruction-Driven Execution Slice | DONE | [MP09-PROGRAM.log](../evidence/chapter09/MP09-PROGRAM.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB7-10.md](../evidence/AI_REVIEW_BAB7-10.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI2_B.md](../LEMBAR_PREDIKSI_HARI2_B.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH09/CONFIDENCE_CHECK.md) |

## Bab 10 (PR-D2.10)

| Tugas | Status | Bukti |
|---|---|---|
| NB10-001 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [NB10-001_matriks.csv](../evidence/chapter10/NB10-001_matriks.csv) |
| NB10-002 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [NB10-002_oracle.csv](../evidence/chapter10/NB10-002_oracle.csv) |
| NB10-003 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [NB10-003_jalur.csv](../evidence/chapter10/NB10-003_jalur.csv) |
| NB10-004 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [NB10-004_mutasi.csv](../evidence/chapter10/NB10-004_mutasi.csv) |
| RTL10-001 | DONE | [RTL10-001.log](../evidence/chapter10/RTL10-001.log) |
| RTL10-002 | DONE | [RTL10-002.log](../evidence/chapter10/RTL10-002.log) |
| RTL10-003 | DONE | [RTL10-003.log](../evidence/chapter10/RTL10-003.log) |
| RTL10-004 | DONE | [RTL10-004.log](../evidence/chapter10/RTL10-004.log) |
| RTL10-005 | DONE | [RTL10-005.log](../evidence/chapter10/RTL10-005.log) |
| ISA10-001 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [ISA10_GNU.log](../evidence/chapter10/ISA10_GNU.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log) |
| ISA10-002 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [ISA10_GNU.log](../evidence/chapter10/ISA10_GNU.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log) |
| ISA10-003 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [ISA10_GNU.log](../evidence/chapter10/ISA10_GNU.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log) |
| ISA10-004 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [ISA10_GNU.log](../evidence/chapter10/ISA10_GNU.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log) |
| ISA10-005 | DONE | [NB_CH10.ipynb](../CH10/notebook/NB_CH10.ipynb), [ISA10_GNU.log](../evidence/chapter10/ISA10_GNU.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log) |
| Mini-project HDS-Driven Memory Execution | DONE | [MP10-PROGRAM.log](../evidence/chapter10/MP10-PROGRAM.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB7-10.md](../evidence/AI_REVIEW_BAB7-10.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI2_B.md](../LEMBAR_PREDIKSI_HARI2_B.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH10/CONFIDENCE_CHECK.md) |

## Bab 11 (PR-D3.11)

| Tugas | Status | Bukti |
|---|---|---|
| NB11-001 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [NB11-001_state_step.csv](../evidence/chapter11/NB11-001_state_step.csv) |
| NB11-002 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [NB11-002_pembanding.csv](../evidence/chapter11/NB11-002_pembanding.csv) |
| NB11-003 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [NB11-003_program.csv](../evidence/chapter11/NB11-003_program.csv) |
| NB11-004 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [NB11-004_manifest.csv](../evidence/chapter11/NB11-004_manifest.csv) |
| RTL11-001 | DONE | [RTL11-001.log](../evidence/chapter11/RTL11-001.log) |
| RTL11-002 | DONE | [RTL11-002.log](../evidence/chapter11/RTL11-002.log) |
| RTL11-003 | DONE | [RTL11-003.log](../evidence/chapter11/RTL11-003.log) |
| RTL11-004 | DONE | [RTL11-004.log](../evidence/chapter11/RTL11-004.log) |
| RTL11-005 | DONE | [RTL11-005.log](../evidence/chapter11/RTL11-005.log) |
| ISA11-001 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [ISA11_GNU_SPIKE.log](../evidence/chapter11/ISA11_GNU_SPIKE.log) |
| ISA11-002 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [ISA11_GNU_SPIKE.log](../evidence/chapter11/ISA11_GNU_SPIKE.log) |
| ISA11-003 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [ISA11_GNU_SPIKE.log](../evidence/chapter11/ISA11_GNU_SPIKE.log) |
| ISA11-004 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [ISA11-004_005_berhenti.csv](../evidence/chapter11/ISA11-004_005_berhenti.csv), [ISA11_GNU_SPIKE.log](../evidence/chapter11/ISA11_GNU_SPIKE.log) |
| ISA11-005 | DONE | [NB_CH11.ipynb](../CH11/notebook/NB_CH11.ipynb), [ISA11_GNU_SPIKE.log](../evidence/chapter11/ISA11_GNU_SPIKE.log) |
| Mini-project Whole-Core Evidence Package | DONE | [MP11-CORE.log](../evidence/chapter11/MP11-CORE.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB11-14.md](../evidence/AI_REVIEW_BAB11-14.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI3.md](../LEMBAR_PREDIKSI_HARI3.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH11/CONFIDENCE_CHECK.md) |

## Bab 12 (PR-D3.12)

| Tugas | Status | Bukti |
|---|---|---|
| NB12-001 | DONE | [NB_CH12.ipynb](../CH12/notebook/NB_CH12.ipynb) |
| NB12-002 | DONE | [NB_CH12.ipynb](../CH12/notebook/NB_CH12.ipynb), [NB12-002_lapis.csv](../evidence/chapter12/NB12-002_lapis.csv) |
| NB12-003 | DONE | [NB_CH12.ipynb](../CH12/notebook/NB_CH12.ipynb), [NB12-003_sisi.csv](../evidence/chapter12/NB12-003_sisi.csv) |
| NB12-004 | DONE | [NB_CH12.ipynb](../CH12/notebook/NB_CH12.ipynb), [NB12-004_konflik.csv](../evidence/chapter12/NB12-004_konflik.csv) |
| DOC12-001 | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| DOC12-002 | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| DOC12-003 | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| DOC12-004 | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| DOC12-005 | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| SYS12-001 | DONE | [JAWABAN.md](../CH12/JAWABAN.md), [SYS12-001.log](../evidence/chapter12/SYS12-001.log) |
| SYS12-002 Challenge | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| SYS12-003 | DONE | [JAWABAN.md](../CH12/JAWABAN.md), [SYS12-003.log](../evidence/chapter12/SYS12-003.log) |
| SYS12-004 | DONE, pembelaan lisan OPEN | [PEMBELAAN.md](../CH12/PEMBELAAN.md) |
| SYS12-005 | DONE | [DOKUMEN_ASING.md](../CH12/DOKUMEN_ASING.md), [SYS12-005.log](../evidence/chapter12/SYS12-005.log) |
| Mini-project Processor Documentation Baseline | DONE | [BASELINE_DOKUMENTASI.md](../CH12/BASELINE_DOKUMENTASI.md) |
| Lab Unknown Document Set | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| Lab First Contradiction | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| Lab Requirement to Waveform | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| Lab Evidence Without Labels | DONE | [JAWABAN.md](../CH12/JAWABAN.md) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB11-14.md](../evidence/AI_REVIEW_BAB11-14.md) |
| Readiness gate | contoh ada, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |

## Bab 13 (PR-D3.13)

| Tugas | Status | Bukti |
|---|---|---|
| NB13-001 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [NB13-001_umur_nilai.csv](../evidence/chapter13/NB13-001_umur_nilai.csv) |
| NB13-002 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [NB13-002_setara.csv](../evidence/chapter13/NB13-002_setara.csv) |
| NB13-003 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [NB13-003_cpi.csv](../evidence/chapter13/NB13-003_cpi.csv) |
| NB13-004 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [NB13-004_mutasi.csv](../evidence/chapter13/NB13-004_mutasi.csv) |
| RTL13-001 | DONE | [RTL13-001.log](../evidence/chapter13/RTL13-001.log) |
| RTL13-002 | DONE | [RTL13-002.log](../evidence/chapter13/RTL13-002.log) |
| RTL13-003 | DONE | [RTL13-003.log](../evidence/chapter13/RTL13-003.log) |
| RTL13-004 | DONE | [RTL13-004.log](../evidence/chapter13/RTL13-004.log) |
| RTL13-005 | DONE | [RTL13-005.log](../evidence/chapter13/RTL13-005.log) |
| ISA13-001 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [ISA13_GNU_SPIKE.log](../evidence/chapter13/ISA13_GNU_SPIKE.log) |
| ISA13-002 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [ISA13_GNU_SPIKE.log](../evidence/chapter13/ISA13_GNU_SPIKE.log) |
| ISA13-003 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [ISA13_GNU_SPIKE.log](../evidence/chapter13/ISA13_GNU_SPIKE.log) |
| ISA13-004 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [ISA13_GNU_SPIKE.log](../evidence/chapter13/ISA13_GNU_SPIKE.log) |
| ISA13-005 | DONE | [NB_CH13.ipynb](../CH13/notebook/NB_CH13.ipynb), [ISA13_GNU_SPIKE.log](../evidence/chapter13/ISA13_GNU_SPIKE.log) |
| Mini-project Functional Evidence Package, multi-cycle | DONE | [RTL13-RILIS.log](../evidence/chapter13/RTL13-RILIS.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB11-14.md](../evidence/AI_REVIEW_BAB11-14.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI3.md](../LEMBAR_PREDIKSI_HARI3.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH13/CONFIDENCE_CHECK.md) |

## Bab 14 (PR-D3.14)

| Tugas | Status | Bukti |
|---|---|---|
| NB14-001 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [NB14-001_ruang_waktu.csv](../evidence/chapter14/NB14-001_ruang_waktu.csv) |
| NB14-002 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [NB14-002_arsitektur.csv](../evidence/chapter14/NB14-002_arsitektur.csv), [NB14-002_siklus.csv](../evidence/chapter14/NB14-002_siklus.csv) |
| NB14-003 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [NB14-003_ditolak.csv](../evidence/chapter14/NB14-003_ditolak.csv), [NB14-003_jarak.csv](../evidence/chapter14/NB14-003_jarak.csv) |
| NB14-004 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [NB14-004_mutasi.csv](../evidence/chapter14/NB14-004_mutasi.csv) |
| RTL14-001 | DONE | [RTL14-001.log](../evidence/chapter14/RTL14-001.log) |
| RTL14-002 | DONE | [RTL14-002.log](../evidence/chapter14/RTL14-002.log) |
| RTL14-003 | DONE | [RTL14-003.log](../evidence/chapter14/RTL14-003.log) |
| RTL14-004 | DONE | [RTL14-004.log](../evidence/chapter14/RTL14-004.log) |
| RTL14-005 | DONE | [RTL14-005.log](../evidence/chapter14/RTL14-005.log) |
| ISA14-001 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [ISA14_GNU_SPIKE.log](../evidence/chapter14/ISA14_GNU_SPIKE.log) |
| ISA14-002 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [ISA14_GNU_SPIKE.log](../evidence/chapter14/ISA14_GNU_SPIKE.log) |
| ISA14-003 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [ISA14_GNU_SPIKE.log](../evidence/chapter14/ISA14_GNU_SPIKE.log) |
| ISA14-004 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [ISA14-004_005.csv](../evidence/chapter14/ISA14-004_005.csv), [ISA14_GNU_SPIKE.log](../evidence/chapter14/ISA14_GNU_SPIKE.log) |
| ISA14-005 | DONE | [NB_CH14.ipynb](../CH14/notebook/NB_CH14.ipynb), [ISA14_GNU_SPIKE.log](../evidence/chapter14/ISA14_GNU_SPIKE.log) |
| Mini-project Functional Evidence Package, pipeline | DONE | [RTL14-RILIS.log](../evidence/chapter14/RTL14-RILIS.log) |
| HDS14-001 | DONE | [HDS14-001.log](../evidence/chapter14/HDS14-001.log) |
| Tinjauan AI terbatas | DONE | [AI_REVIEW_BAB11-14.md](../evidence/AI_REVIEW_BAB11-14.md) |
| Keputusan desain | DONE | [DECISION_RECORD.md](../requirements/DECISION_RECORD.md) |
| HDS dan catatan blok | DONE | [KATALOG_BLOK.md](../requirements/KATALOG_BLOK.md) |
| Catatan kemajuan prosesor | DONE | [PROGRESS_BASELINE.md](../requirements/PROGRESS_BASELINE.md) |
| Readiness gate | teknis terpenuhi, penuh OPEN | [READINESS_GATES.md](../final/READINESS_GATES.md) |
| Prediksi sendiri | terisi, belum diuji mentor | [LEMBAR_PREDIKSI_HARI3.md](../LEMBAR_PREDIKSI_HARI3.md) |
| Confidence check | OPEN, Davina | [CONFIDENCE_CHECK.md](../CH14/CONFIDENCE_CHECK.md) |

## Challenge

Satu-satunya di Bab 0 sampai 18 adalah `SYS12-002 Evidence Boundary Challenge` di Bab 12: DONE, lihat [JAWABAN](../CH12/JAWABAN.md).
