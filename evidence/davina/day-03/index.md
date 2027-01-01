# DAVINA-D03: Bab 11 sampai 14

**Status: OPEN.** Pengujian teknis lulus. Lembar prediksi sudah terisi (9 benar, 4 sebagian, 3 keliru). Confidence check dijawab, 38 dari 45 pernyataan dicentang. Demonstrasi tanpa AI dan pembelaan lisan belum dikerjakan. Reviewer belum ada.

| Isi | Letak |
|---|---|
| Berkas bukti untuk validator | [manifest.json](manifest.json) |
| Laporan | [Word](../../../PR-03/final/LAPORAN_HARI3.docx), [PDF](../../../PR-03/final/LAPORAN_HARI3.pdf) |
| Gate Hari 3 | [GATE_HARI3](../../../PR-03/final/GATE_HARI3.md), [hasil bandingan](../../../PR-03/evidence/hari3/GATE3.log) |
| Hasil semua latihan dan mutan | [RINGKASAN](../../../PR-03/evidence/RINGKASAN.md) |
| Status setiap tugas asli | [MATRIKS_TUGAS](../../../PR-03/final/MATRIKS_TUGAS.md) |
| Spesifikasi dan keputusan desain | [HDS](../../../PR-03/requirements/HDS.md), [ADR](../../../PR-03/requirements/DECISION_RECORD.md) |
| Tinjauan kode buatan AI | [AI_REVIEW](../../../PR-03/evidence/AI_REVIEW_BAB11-14.md) |
| Lembar prediksi Davina | [LEMBAR_PREDIKSI_HARI3](../../../PR-03/LEMBAR_PREDIKSI_HARI3.md) |
| Jawaban confidence check Davina | [PDF](../../../PR-03/final/JAWABAN_CONFIDENCE_HARI3.pdf), [teks](../../../PR-03/JAWABAN_CONFIDENCE_HARI3.md) |
| Uji ulang dari salinan bersih | [REPRODUKSI_HARI3.log](../../../PR-03/evidence/REPRODUKSI_HARI3.log) |
| Yang belum selesai | [OPEN_NOT_RUN](../../../PR-03/final/OPEN_NOT_RUN.md) |
| Pemakaian AI | [AI_LOG](AI_LOG.md) |

## Terhadap acceptance `DAVINA-D03`

WBS meminta model core, jejak commit, dan uji untuk Bab 11 sampai 14.

| Bab | Model | Jejak commit | RTL dan uji | Jawaban |
|---|---|---|---|---|
| 11 | [arsitektur.py](../../../PR-03/CH11/model/arsitektur.py) | [RTL11-004](../../../PR-03/evidence/chapter11/RTL11-004_dut.csv) | [rtl](../../../PR-03/CH11/rtl), [tb](../../../PR-03/CH11/tb) | [JAWABAN](../../../PR-03/CH11/JAWABAN.md) |
| 12 | tidak ada RTL baru | [SYS12-001](../../../PR-03/evidence/chapter12/SYS12-001_commit.csv) | [log](../../../PR-03/evidence/chapter12/SYS12-001.log) | [JAWABAN](../../../PR-03/CH12/JAWABAN.md), [PEMBELAAN](../../../PR-03/CH12/PEMBELAAN.md), [DOKUMEN_ASING](../../../PR-03/CH12/DOKUMEN_ASING.md), [BASELINE](../../../PR-03/CH12/BASELINE_DOKUMENTASI.md) |
| 13 | [jadwal_mc.py](../../../PR-03/CH13/model/jadwal_mc.py) | [log inti](../../../PR-03/evidence/chapter13/RTL13-005.log) | [rtl](../../../PR-03/CH13/rtl), [tb](../../../PR-03/CH13/tb) | [JAWABAN](../../../PR-03/CH13/JAWABAN.md) |
| 14 | [jadwal_pl.py](../../../PR-03/CH14/model/jadwal_pl.py) | [HDS14-001](../../../PR-03/evidence/chapter14/HDS14-001_pipa.csv) | [rtl](../../../PR-03/CH14/rtl), [tb](../../../PR-03/CH14/tb) | [JAWABAN](../../../PR-03/CH14/JAWABAN.md) |

**Tiga prosesor:** 326 program yang sama menghasilkan jejak commit yang sama untuk 6.103 instruksi.

**Fault dan repair:** 91 dari 91 mutan gagal diuji, lalu RTL asli lulus lagi.

**Semua latihan:** 61 dari 61 latihan dan mini-project punya bukti, termasuk Evidence Boundary Challenge (SYS12-002).

**Batas "independen":** model ditulis AI yang sama dengan RTL. Acuan dari pihak luar adalah assembler GNU dan Spike, yang dibandingkan dengan model acuan pada 26 program.

**Batas pipeline:** hanya benar untuk program bebas hazard. Forwarding, stall, dan flush ada di Bab 15 dan 16.

## Mengulang uji (untuk reviewer)

Butuh Docker. Dari folder `PR-03`:

```bash
docker run --rm -v "$PWD:/foss/designs" -w /foss/designs hpretl/iic-osic-tools@sha256:2a21dd4f866df8b10a2ec1754348306339087e0315be6b7915a699a2aa869c19 --skip bash tools/uji_semua.sh
```

Di Windows: `.\lab.bat uji`. Hasil yang diharapkan: `HASIL: SEMUA LULUS` dan kode keluar 0, sekitar empat menit. Uji ini menulis ulang `evidence/`, jadi jalankan di salinan terpisah.
