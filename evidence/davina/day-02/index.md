# DAVINA-D02: Bab 7 sampai 10

**Status: OPEN.** Pengujian teknis lulus. Prediksi pribadi sudah diisi; pernyataan diri confidence check belum lengkap; demonstrasi tanpa AI dan reviewer belum ada.

| Isi | Letak |
|---|---|
| Berkas bukti untuk validator | [manifest.json](manifest.json), berlaku untuk commit `8a3b865`; log uji ditulis ulang saat regresi Hari 3 |
| Laporan | [Word](../../../PR-03/final/LAPORAN_HARI2.docx), [PDF](../../../PR-03/final/LAPORAN_HARI2.pdf) |
| Gate Hari 2 | [GATE_HARI2](../../../PR-03/final/GATE_HARI2.md) |
| Hasil semua latihan dan mutan | [RINGKASAN](../../../PR-03/evidence/RINGKASAN.md) |
| Status setiap tugas asli | [MATRIKS_TUGAS](../../../PR-03/final/MATRIKS_TUGAS.md) |
| Spesifikasi dan keputusan desain | [HDS](../../../PR-03/requirements/HDS.md), [ADR](../../../PR-03/requirements/DECISION_RECORD.md) |
| Tinjauan kode buatan AI | [AI_REVIEW](../../../PR-03/evidence/AI_REVIEW_BAB7-10.md) |
| Reproduksi di salinan bersih | [REPRODUKSI_HARI2.log](../../../PR-03/evidence/REPRODUKSI_HARI2.log) |
| Yang belum selesai | [OPEN_NOT_RUN](../../../PR-03/final/OPEN_NOT_RUN.md) |
| Pemakaian AI | [AI_LOG](AI_LOG.md) |

## Terhadap acceptance `DAVINA-D02`

WBS R4 meminta trace instruksi dan memori, serta fault dan repair untuk CH07 sampai CH10, dengan semua latihan dikerjakan.

| Bab | Diagram dan waveform | RTL, testbench | Model | Trace | Pihak luar |
|---|---|---|---|---|---|
| 7 | [DIAGRAM](../../../PR-03/CH07/DIAGRAM.md) | [rtl](../../../PR-03/CH07/rtl), [tb](../../../PR-03/CH07/tb) | [control_flow_model.py](../../../PR-03/CH07/model/control_flow_model.py) | [vektor RTL7-005](../../../PR-03/evidence/chapter07/RTL7-005_vektor.txt) | [GNU](../../../PR-03/evidence/chapter07/ISA7_GNU.log), [Spike, 21 langkah](../../../PR-03/evidence/chapter07/ISA7_SPIKE.log) |
| 8 | [DIAGRAM](../../../PR-03/CH08/DIAGRAM.md) | [rtl](../../../PR-03/CH08/rtl), [tb](../../../PR-03/CH08/tb) | [datapath_model.py](../../../PR-03/CH08/model/datapath_model.py) | [vektor RTL8-004](../../../PR-03/evidence/chapter08/RTL8-004_vektor.txt) | [GNU](../../../PR-03/evidence/chapter08/ISA8_GNU.log), [Spike, 11 langkah](../../../PR-03/evidence/chapter08/ISA8_SPIKE.log) |
| 9 | [DIAGRAM](../../../PR-03/CH09/DIAGRAM.md) | [rtl](../../../PR-03/CH09/rtl), [tb](../../../PR-03/CH09/tb) | [inti_model.py](../../../PR-03/CH09/model/inti_model.py) | [jejak program](../../../PR-03/evidence/chapter09/MP09-PROGRAM_jejak.csv) | [GNU](../../../PR-03/evidence/chapter09/ISA9_GNU.log), [Spike, 30 langkah](../../../PR-03/evidence/chapter09/ISA9_SPIKE.log) |
| 10 | [DIAGRAM](../../../PR-03/CH10/DIAGRAM.md) | [rtl](../../../PR-03/CH10/rtl), [tb](../../../PR-03/CH10/tb) | [memori_model.py](../../../PR-03/CH10/model/memori_model.py) | [jejak instruksi dan memori](../../../PR-03/evidence/chapter10/MP10-PROGRAM_jejak.csv) | [GNU](../../../PR-03/evidence/chapter10/ISA10_GNU.log), [Spike, 36 langkah](../../../PR-03/evidence/chapter10/ISA10_SPIKE.log) |

**Fault dan repair:** 110 dari 110 mutan Bab 7 sampai 10 gagal diuji, lalu RTL asli lulus lagi. Rinciannya di [RINGKASAN](../../../PR-03/evidence/RINGKASAN.md) dan log tiap latihan.

**Semua latihan:** 60 dari 60 latihan dan mini-project Bab 7 sampai 10 punya bukti. Challenge tidak ada di bab-bab ini.

**Batas "independen":** model ditulis AI yang sama dengan RTL. Acuan dari pihak luar adalah assembler GNU dan Spike.

## Mengulang uji (untuk reviewer)

Butuh Docker. Dari folder `PR-03`:

```bash
docker run --rm -v "$PWD:/foss/designs" -w /foss/designs hpretl/iic-osic-tools@sha256:2a21dd4f866df8b10a2ec1754348306339087e0315be6b7915a699a2aa869c19 --skip bash tools/uji_semua.sh
```

Di Windows: `.\lab.bat uji`. Hasil yang diharapkan: `HASIL: SEMUA LULUS` dan kode keluar 0. Uji ini menulis ulang `evidence/`, jadi jalankan di salinan terpisah.
