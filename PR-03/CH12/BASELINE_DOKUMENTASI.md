# Mini-project: dasar dokumentasi prosesor

Setiap keluarga dokumen di Tabel 12.3 buku diberi status. Yang tidak ada diberi alasan, supaya folder kosong tidak terbaca sebagai pekerjaan selesai.

| Keluarga | Status | Letak atau alasan |
|---|---|---|
| Kebutuhan produk dan sistem | **tidak diketahui** | proyek belajar ini tidak punya dokumen produk. Kebutuhan disimpulkan dari buku |
| Arsitektur | ada, sebagian | [DECISION_RECORD](../requirements/DECISION_RECORD.md), `CHxx/DIAGRAM.md`. Partisi SoC: ditunda ke Bab 18 |
| Kontrak rinci | ada | [HDS](../requirements/HDS.md), [KATALOG_BLOK](../requirements/KATALOG_BLOK.md). Peta register dan peta memori: ditunda, belum ada perangkat |
| Model yang bisa dijalankan | ada | `CHxx/model`. Model kinerja: ditunda |
| Implementasi | ada | `CHxx/rtl`. Firmware: ditunda ke Bab 18 |
| Verifikasi | ada | `CHxx/tb`, `assertions`, [evidence](../evidence/). Formal: belum dikerjakan. Waiver: tidak ada yang diajukan |
| Implementasi ASIC | ditunda | di luar Hari 1 sampai 4. Yang ada hanya sintesis generik |
| Prototipe dan silikon | ditunda | FPGA di Bab 18, butuh board |
| Produksi dan siklus hidup | tidak berlaku | tidak ada produk yang dibuat |
| Tata kelola | ada, sebagian | [KETERLACAKAN](../requirements/KETERLACAKAN.md), [CHANGE_CONTROL](../requirements/CHANGE_CONTROL.md), [gate](../final/READINESS_GATES.md). Tinjauan manusia: OPEN |

## Kesegaran dokumen

| Dokumen | Revisi | Keadaan |
|---|---|---|
| Buku Part I, Bab 0 sampai 26 | tidak tertulis nomor revisi di berkas | sidik jari dicatat di [LEDGER](../final/LEDGER_P0_P1.md) |
| WBS 4 hari | satu versi dipakai | berlaku |
| HDS Hari 1, 2, 3 | 1.0, 1.1, 1.0 | berlaku |
| RTL Bab 4 sampai 10 | beku, 1.0 | hash tidak berubah |
| Catatan batasan reset Bab 10 | Hari 2 | digantikan ADR-CORE-001 |
| Lembar D16 | tidak diketahui | tidak dipakai |

## Berjalan mundur

Mulai dari satu bukti: RTL11-005 M10 gagal dengan `next_pc expected=00000014 actual=00000018`.

| Langkah | Tautan | Kuat? |
|---|---|---|
| bukti | EBREAK memajukan PC di versi rusak | ya, ada log |
| implementasi | `next_pc_commit = accept ? next_pc_raw : pc` | ya |
| model | `tahan()` mengembalikan PC lama | ya |
| HDS | HDS-CORE-021 | ya |
| arsitektur | ADR-CORE-002, berhenti di tempat | ya |
| requirement | yang ditolak tidak meninggalkan efek | ya, tertulis di HDS |
| kebutuhan | prosesor bisa dipercaya | **tidak**, disimpulkan |

## Berjalan maju

Kebutuhan, requirement, ADR-CORE-002, HDS-CORE-021 sampai 023, model dan RTL dibuat terpisah, lalu program berhenti, tiga mutan, dan assertion. Sesudah itu jalannya putus: keputusan rilis menunggu pembimbing, dan perilaku penggantinya (trap) menunggu Bab 25.

## Yang terbukti dan yang tidak

**Terbukti:** untuk satu perilaku, kita bisa berjalan dari bukti ke HDS dan kembali lagi tanpa tautan yang dikarang.

**Tidak terbukti:** semua perilaku punya jalur selengkap itu, atau dokumennya cukup untuk produksi.
