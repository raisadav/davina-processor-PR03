# PR-03 Davina: Processor Design, Hari 1 sampai 3 (Bab 0 sampai 14)

Portofolio EduRV-32 dari satu gerbang sampai program kecil yang menghitung, bercabang, serta membaca dan menulis memori, lalu tiga cara menyusun prosesornya: single-cycle, multi-cycle, dan pipeline. Hari 4 belum dikerjakan.

## Mulai

Yang dibutuhkan: Windows dengan Docker Desktop yang menyala. Semua alat ada di image `hpretl/iic-osic-tools`; yang dipakai di paket ini `sha256:2a21dd4f866d...` (lengkapnya di [CATATAN_TEKNIK](evidence/chapter00/CATATAN_TEKNIK.md)).

Dari folder ini, di PowerShell:

```powershell
.\lab.bat uji cepat
```

Ini menjalankan semua uji RTL, mutan, lint, sintesis, notebook, dan pemeriksaan silang GNU, 2 sampai 3 menit di laptop ini. Hasil yang diharapkan: `HASIL: SEMUA LULUS`. Tanpa kata `cepat`, assertion temporal Verilator ikut dijalankan, 5 sampai 10 menit.

| Kebutuhan | Perintah |
|---|---|
| Cek alat | `.\lab.bat cek` |
| Terminal lab | `.\lab.bat` |
| Notebook di browser | `.\lab.bat jupyter` |
| Satu latihan (di terminal lab) | `python3 tools/regresi.py --id RTL4-005` |
| Satu bab | `python3 tools/regresi.py CH04` |
| Linux, tanpa lab.bat | `docker run --rm -v "$PWD:/foss/designs" -w /foss/designs hpretl/iic-osic-tools:latest --skip bash tools/uji_semua.sh cepat` |

Menjalankan uji menulis ulang berkas di `evidence/` dengan tanggal baru.

## Membaca hasil

1. [GATE_HARI1](final/GATE_HARI1.md), [GATE_HARI2](final/GATE_HARI2.md), dan [GATE_HARI3](final/GATE_HARI3.md): apakah gate terpenuhi dan buktinya.
2. [evidence/RINGKASAN.md](evidence/RINGKASAN.md): semua latihan RTL, jumlah mutan, dan hash.
3. [final/MATRIKS_TUGAS.md](final/MATRIKS_TUGAS.md): setiap tugas asli buku, status, dan buktinya.
4. `CHxx/JAWABAN.md`: jawaban semua jalur latihan. `CHxx/DIAGRAM.md`: diagram logika dan waveform.
5. [final/PEMBAHASAN_HARI1.md](final/PEMBAHASAN_HARI1.md): pembahasan latihan demonstrasi, alasan keputusan desain, dan soal latihan ujian.
6. [final/OPEN_NOT_RUN.md](final/OPEN_NOT_RUN.md): yang belum selesai.

## Untuk Davina

1. Pelajari [PEMBAHASAN_HARI1](final/PEMBAHASAN_HARI1.md), lalu kerjakan soalnya tanpa melihat jawaban.
2. Centang `CONFIDENCE_CHECK.md` untuk pernyataan yang sudah bisa dijelaskan sendiri.
3. Isi [LEMBAR_PREDIKSI_HARI3](LEMBAR_PREDIKSI_HARI3.md) tanpa membuka kuncinya.
4. Kiriman ada di repo pribadi `raisadav/davina-processor-PR03` (alurnya di [PANDUAN_PERSIAPAN](PANDUAN_PERSIAPAN.md), bagian 5).

## Struktur

| Folder | Isi |
|---|---|
| `CHxx/rtl`, `tb`, `assertions`, `model`, `notebook` | desain, uji, SVA, oracle Python, notebook. Setara dengan folder `ip/...` di buku |
| `CHxx/uji.py` | daftar uji dan mutan untuk bab itu |
| `requirements/` | HDS, keputusan, change control, baseline, keterlacakan |
| `evidence/` | log, waveform, vektor, manifest |
| `final/` | gate, rilis ALU, ledger, daftar terbuka |
| `tools/` | runner uji dan alat bantu |

Pada waveform dan log, sinyal `h_...` atau `hr` adalah nilai harapan dari model.

Mutan dibuat di `build/` dari salinan RTL. RTL asli tidak pernah diubah oleh uji.

## Laporan

[Laporan Word](final/LAPORAN_HARI1.docx) dan [PDF](final/LAPORAN_HARI1.pdf). Naskahnya di `tools/laporan/isi.md`; angka dan tabel uji diambil dari `evidence/`. Laporan Hari 2: [Word](final/LAPORAN_HARI2.docx) dan [PDF](final/LAPORAN_HARI2.pdf), naskahnya `tools/laporan/isi2.md`. Laporan Hari 3: [Word](final/LAPORAN_HARI3.docx) dan [PDF](final/LAPORAN_HARI3.pdf), naskahnya `tools/laporan/isi3.md`. Untuk membuat ulang, jalankan `bash tools/laporan/jalankan.sh` di container setelah `uji_semua.sh`, lalu `tools/laporan/word.ps1` di Windows (tambahkan angka 2 atau 3 pada keduanya untuk Hari 2 atau 3) untuk daftar isi dan PDF. Pembuatan ulang menimpa suntingan yang dibuat langsung di Word.
