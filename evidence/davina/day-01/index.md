# DAVINA-D01: Bab 0 sampai 6

**Status: OPEN.** Pengujian teknis lulus, tetapi pernyataan diri confidence check baru 6 dari 146, dan demonstrasi tanpa AI serta reviewer belum ada.

| Isi | Letak |
|---|---|
| Berkas bukti untuk validator | [manifest.json](manifest.json), berlaku untuk commit `3d027ff`; log uji ditulis ulang saat regresi Hari 2 |
| Portofolio Bab 0 sampai 6 | [../PR-03](../../../PR-03/README.md) |
| Hasil semua latihan dan mutan | [RINGKASAN](../../../PR-03/evidence/RINGKASAN.md) |
| Status setiap tugas asli | [MATRIKS_TUGAS](../../../PR-03/final/MATRIKS_TUGAS.md) |
| Laporan | [Word](../../../PR-03/final/LAPORAN_HARI1.docx), [PDF](../../../PR-03/final/LAPORAN_HARI1.pdf) |
| Pembahasan latihan, ADR, dan soal ujian | [PEMBAHASAN_HARI1](../../../PR-03/final/PEMBAHASAN_HARI1.md) |
| Yang belum selesai | [OPEN_NOT_RUN](../../../PR-03/final/OPEN_NOT_RUN.md) |
| Pemakaian AI | [AI_LOG](AI_LOG.md) |
| Lisensi alat | [LISENSI](LISENSI.md) |

## Terhadap acceptance `DAVINA-D01`

WBS R4 meminta diagram logic, RTL testbench, model independen, dan waveform untuk CH00 sampai CH06. Tiap halaman diagram juga memuat gambar GTKWave dan tautan ke VCD mentah.

| Bab | Diagram dan waveform | RTL, testbench | Model atau acuan |
|---|---|---|---|
| 0 | [DIAGRAM](../../../PR-03/CH00/DIAGRAM.md) | [rtl](../../../PR-03/CH00/rtl), [tb](../../../PR-03/CH00/tb) | [gate_model.py](../../../PR-03/CH00/model/gate_model.py) |
| 1 | [DIAGRAM](../../../PR-03/CH01/DIAGRAM.md) | [rtl](../../../PR-03/CH01/rtl), [tb](../../../PR-03/CH01/tb) | [bitfield.py](../../../PR-03/CH01/model/bitfield.py) |
| 2 | [DIAGRAM](../../../PR-03/CH02/DIAGRAM.md) | [rtl](../../../PR-03/CH02/rtl), [tb](../../../PR-03/CH02/tb) | [combinational.py](../../../PR-03/CH02/model/combinational.py) |
| 3 | [DIAGRAM](../../../PR-03/CH03/DIAGRAM.md) | [rtl](../../../PR-03/CH03/rtl), [tb](../../../PR-03/CH03/tb) | [sequential.py](../../../PR-03/CH03/model/sequential.py) |
| 4 | [DIAGRAM](../../../PR-03/CH04/DIAGRAM.md) | [rtl](../../../PR-03/CH04/rtl), [tb](../../../PR-03/CH04/tb) | [alu_model.py](../../../PR-03/CH04/model/alu_model.py) |
| 5 | [DIAGRAM](../../../PR-03/CH05/DIAGRAM.md) | [rtl](../../../PR-03/CH05/rtl), [tb](../../../PR-03/CH05/tb) | [regfile_model.py](../../../PR-03/CH05/model/regfile_model.py) |
| 6 | [DIAGRAM](../../../PR-03/CH06/DIAGRAM.md) | [rtl](../../../PR-03/CH06/rtl), [tb](../../../PR-03/CH06/tb) | [decode_model.py](../../../PR-03/CH06/model/decode_model.py), [assembler GNU](../../../PR-03/CH06/model/silang_gnu.py) |

**Batas "independen":** model tidak menyalin rumus RTL, tetapi ditulis AI yang sama. Assembler GNU di Bab 6 adalah satu-satunya acuan dari pihak luar.

"Seluruh latihan asli": 80 dari 80 latihan dan mini-project punya bukti di [MATRIKS_TUGAS](../../../PR-03/final/MATRIKS_TUGAS.md). Prediksi: 27 soal terisi: 24 benar, 1 benar sebagian, 1 keliru, 1 tidak dijawab. Diisi setelah hasil uji ada; baru 5 jawaban yang dikonfirmasi dikerjakan sendiri ([lembar](../../../PR-03/LEMBAR_PREDIKSI.md)). Confidence check: jawaban tertulis 146 dari 146, pernyataan diri 6 dari 146. Pernyataan diri dan demonstrasi masih OPEN.

Tugas Hari 1 lain untuk mentor dan Davina di WBS R4, yaitu cek board: [BOARD_D1](BOARD_D1.md), OPEN.

## Mengulang uji (untuk reviewer)

Butuh Docker. Dari folder `PR-03`:

```bash
docker run --rm -v "$PWD:/foss/designs" -w /foss/designs hpretl/iic-osic-tools@sha256:2a21dd4f866df8b10a2ec1754348306339087e0315be6b7915a699a2aa869c19 --skip bash tools/uji_semua.sh
```

Di Windows: `.\lab.bat uji`. Hasil yang diharapkan: `HASIL: SEMUA LULUS` dan kode keluar 0.

Uji ini menulis ulang berkas di `evidence/` dengan waktu baru, sehingga hash di manifest tidak cocok lagi. Jalankan di salinan terpisah, atau kembalikan dengan `git restore .` setelah selesai.

Setelah mengulang, reviewer mengisi namanya di `manifest.json` dan menulis hasilnya di Issues repo ini.
