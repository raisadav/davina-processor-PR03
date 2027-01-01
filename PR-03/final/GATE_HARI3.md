# Gate Hari 3

Gate WBS: bedakan single-cycle, multi-cycle, dan pipeline dengan membandingkan efek arsitektural yang sama. Pipeline dasar bukan inti yang lengkap menangani hazard; klaimnya dibatasi cakupan uji Bab 14. Gate per bab dari buku ada di [READINESS_GATES](READINESS_GATES.md).

**Penilaian teknis: terpenuhi pada simulasi.** Penilaian akhir tetap milik pembimbing, dan bagian Davina masih OPEN.

| Syarat | Hasil | Bukti |
|---|---|---|
| Program yang sama dijalankan di tiga inti | ya, 326 program | [GATE3.log](../evidence/hari3/GATE3.log), [per program](../evidence/hari3/GATE3_tiga_inti.csv) |
| Efek arsitekturalnya sama | ya, jejak commit 6.103 instruksi sama: PC, kata mesin, status, register, memori | GATE3.log bagian A |
| Waktunya berbeda dan perbedaannya terukur | ya, lihat tabel di bawah | GATE3.log bagian A |
| Pembanding peka terhadap kesalahan | ya, baris pertama yang dirusak langsung ditunjuk | GATE3.log bagian B |
| Batas pipeline diperlihatkan, bukan disembunyikan | ya, RAW jarak 1 sampai 3, load-use, store lalu load, dan branch diambil gagal seperti diprediksi; jarak 4 aman | GATE3.log bagian C |
| Cacat sengaja dan repair | ya, 91 mutan Bab 11, 13, 14 tertangkap, lalu RTL asli lulus lagi | [RINGKASAN](../evidence/RINGKASAN.md) |
| Dokumen bisa ditelusuri | ya, kebutuhan sampai bukti | [KETERLACAKAN](../requirements/KETERLACAKAN.md), [CH12](../CH12/JAWABAN.md) |
| Bisa diulang dari salinan bersih | ya, kode keluar 0 | [REPRODUKSI_HARI3.log](../evidence/REPRODUKSI_HARI3.log) |

## Arti sama, waktu berbeda

Hanya program tanpa instruksi yang ditolak, 5.175 instruksi.

| Organisasi | Siklus | Siklus per instruksi | Instruksi aktif bersamaan | Kapan efeknya terlihat |
|---|---|---|---|---|
| single-cycle | 5.175 | 1,00 | 1 | akhir siklus itu juga |
| multi-cycle | 22.231 | 4,30 | 1 | COMMIT, siklus ke-4 atau ke-5 |
| pipeline | 6.151 | 1,19 | sampai 5 | WB, siklus ke-5 |

Angka pipeline lebih besar dari 1 karena setiap program membayar empat siklus untuk mengosongkan pipa. Programnya pendek, jadi biaya itu terasa.

Tabel ini **bukan** lomba kecepatan. Panjang satu siklus ketiganya berbeda dan belum pernah diukur.

## Satu instruksi, tiga cara

`add x3, x1, x2` dengan x1 = 5 dan x2 = 7. Hasilnya selalu x3 = 12 dan PC + 4.

| | Siklus 1 | Siklus 2 | Siklus 3 | Siklus 4 | Siklus 5 |
|---|---|---|---|---|---|
| single-cycle | semua pekerjaan, commit | | | | |
| multi-cycle | FETCH | DECODE | EXECUTE | COMMIT | |
| pipeline | IF | ID | EX | MEM, tanpa pekerjaan | WB, commit |

## Batas klaim

Yang terbukti: perilaku fungsional pada program yang tercatat, di dua simulator untuk blok ber-SVA, model acuan yang cocok dengan GNU dan Spike pada 26 program, dan sintesis generik tanpa latch atau loop.

Yang **tidak** diklaim: RV32I lengkap (FENCE, ECALL, EBREAK ditunda), RV32IMAC, privileged atau trap, hazard di pipeline, prosesor produksi, bus, FPGA, timing, daya, area, RF, ASIC, dan GDSII.
