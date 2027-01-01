# SYS12-005: paket dokumen asing menjadi rencana kerja

Paketnya bukan buatan proyek ini: makro SRAM `RM_IHPSG13_1P_256x32_c2_bm_bist` dari PDK terbuka IHP SG13G2, lisensi Apache-2.0. Letaknya di dalam container. Berkasnya tidak disalin ke repo; yang dicatat hanya nama, ukuran, dan [hash](../evidence/chapter12/SYS12-005_inventaris.csv).

Pertanyaannya: **bisakah memori ini dipasang ke prosesor kita?**

Tinjauan oleh manusia: **OPEN**.

## Penerimaan dan golongan

| Berkas | Jenis | Lapis | Dipakai untuk |
|---|---|---|---|
| `doc/....txt` | datasheet | 1, aturan dari pihak luar | fungsi, waktu, syarat pin |
| `verilog/RM_....v` | pembungkus simulasi | 3, model dari pemasok | nama port, pemeriksaan A_DLY |
| `verilog/..._core_behavioral_bm_bist.v` | model perilaku | 3 | kapan data keluar |
| `lib/..._slow, typ, fast` | tabel timing | 5, hasil karakterisasi; menjadi acuan STA | waktu akses per sudut |
| `lef/....lef` | bentuk dan letak pin | 4 | penempatan |
| `gds/....gds` | layout | 4 | pabrik |
| `cdl/....cdl` | rangkaian transistor | 4 | LVS |

Tanggal pembuatan di datasheet: 21 Agustus 2025. Revisi pustaka 1.0.0. Apakah ini yang terbaru: tidak diketahui.

## Fakta dari dokumen

| No | Fakta | Sumber |
|---|---|---|
| F1 | 256 kata x 32 bit, satu port | datasheet |
| F2 | data baca keluar sesudah tepi naik clock | model perilaku, disimulasikan: [log](../evidence/chapter12/SYS12-005.log) |
| F3 | clock ke data 5,19 ns (1,08 V, 125 C), 3,09 ns (1,20 V, 25 C), 1,90 ns (1,32 V, -55 C) | datasheet |
| F4 | penyamaran tulis per **bit**, 32 jalur | datasheet, port A_BM |
| F5 | A_DLY wajib 1 | datasheet, diperiksa modelnya |
| F6 | port uji BIST terpisah | datasheet |
| F7 | nilai keluaran sebelum pembacaan pertama tidak dikenal | simulasi: `xxxxxxxx` |

## Pertentangan dengan prosesor kita

| Hal | Prosesor | SRAM | Akibat |
|---|---|---|---|
| waktu baca | HDS-MEM-029: siklus yang sama | satu tepi clock | load di Bab 11 akan mengambil data lama |
| strobe | 4, satu per byte | 32, satu per bit | butuh pengganda 4 ke 32 |
| alamat | 32 bit, per byte | 8 bit, per kata | pakai bit [9:2]; sisanya harus diputuskan |

Tidak ada yang salah di antara keduanya. Mereka dibuat dengan anggapan yang berbeda.

## Cocokkah dengan tiap organisasi?

| Organisasi | Penilaian |
|---|---|
| single-cycle | tidak cocok tanpa perubahan |
| multi-cycle | paling dekat. Fase MEMORY dan sinyal `mem_complete` sudah ada, tinggal dibuat menunggu |
| pipeline | satu port cocok dengan ADR-PL-002, tetapi datanya datang satu tahap lebih lambat |

Ini penilaian dari dokumen, belum dicoba di RTL.

## Asumsi

- A1. Instruksi dan data memakai dua makro terpisah. Kalau satu makro, fetch dan load akan berebut.
- A2. Kapasitas 1 KiB cukup untuk percobaan.
- A3. Model perilaku sesuai dengan makro fisiknya. Ini janji pemasok, belum diperiksa.

## Usulan langkah berikutnya

| No | Paket kerja | Hasil yang bisa diperiksa |
|---|---|---|
| 1 | ADR baru: memori satu siklus, mulai dari inti multi-cycle | keputusan disetujui pembimbing |
| 2 | HDS adaptor: alamat, pengganda strobe, alamat di luar jangkauan | setiap kewajiban punya uji |
| 3 | model jadwal: load menunggu satu siklus lagi | prediksi sebelum RTL |
| 4 | RTL adaptor dan uji dengan model IHP | jejak commit sama dengan Bab 11, hanya siklusnya berbeda |
| 5 | STA dengan berkas lib | baru sesudah ini boleh menyebut frekuensi |

Yang sengaja **tidak** diusulkan: cache, ganti PDK, atau tata letak. Belum ada bukti yang memintanya. Keputusan memulai langkah 1 milik pembimbing.

## Pembelaan singkat

- **Terbukti:** model perilaku SRAM ini mengeluarkan data sesudah tepi clock, sesuai datasheet.
- **Tidak terbukti:** prosesor bisa berjalan dengannya. Belum pernah disambungkan.
- **Yang membantah rencana ini:** kalau pembimbing menentukan memori lain, langkah 2 sampai 4 harus dihitung ulang.
