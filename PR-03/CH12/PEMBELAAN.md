# SYS12-004: pembelaan sepuluh dokumen

Satu perilaku dipakai sebagai benang: **instruksi yang ditolak tidak boleh meninggalkan efek.** Grafnya di [keterlacakan.svg](diagram/keterlacakan.svg).

Versi tertulis ini disusun dengan bantuan AI. Pembelaan lisan oleh Davina: **OPEN**.

| No | Dokumen | Lapis | Perannya dalam cerita |
|---|---|---|---|
| 1 | Manual RISC-V, versi 20260120 | 1 | menentukan kata mana yang sah |
| 2 | HDS-CORE-017 sampai 027 | 2 | menentukan lima status dan apa yang ditahan |
| 3 | ADR-CORE-002 | 2 | memilih berhenti di tempat |
| 4 | `CH11/model/arsitektur.py` | 3 | meramal: tidak ada yang berubah |
| 5 | `edurv32_status_compose.sv` | 4 | membuat satu status |
| 6 | `edurv32_commit_compose.sv` | 4 | memegang izin |
| 7 | RTL11-005.log | 5 | tiga mutan M9, M10, M11 tertangkap |
| 8 | RTL11-005_sva.log | 5 | `a_no_bad_store` dan `a_no_bad_rf_commit` tidak pernah dilanggar |
| 9 | MP11-CORE_coverage.csv | 5 | keempat status penolakan pernah terjadi |
| 10 | RTL14-005.log | 5 | aturan yang sama tetap berlaku di pipeline (M11) |

## Ceritanya

Prosesor akan bertemu kata yang tidak ia kenal: program rusak, memori kosong, atau instruksi yang belum dibuat. Manual menentukan mana yang sah (1). Proyek memutuskan apa yang dilakukan bila tidak bisa dikerjakan: menahan semuanya dan melaporkan (2, 3). Model menulis harapannya (4). RTL mewujudkannya dalam dua blok kecil, satu untuk status dan satu untuk izin (5, 6). Lalu kita mencoba merusaknya. Store tidak rata dipaksa menulis, SYSTEM dipaksa maju, kata nol dianggap ADD. Ketiganya ketahuan (7). Assertion menjaga setiap siklus (8), dan coverage memastikan keadaannya sungguh pernah terjadi (9). Saat organisasinya berubah menjadi pipeline, aturannya tetap (10).

## Satu kontradiksi

Bab 10 mencatat instruksi di alamat 0 belum ditahan selama reset. RTL Bab 11 menahannya. Keduanya benar pada tanggalnya. ADR-CORE-001 yang menghubungkan, dan catatan lama tidak dihapus supaya riwayatnya terbaca.

## Satu tautan yang hilang

Kebutuhan "prosesor harus bisa dipercaya" tidak punya dokumen sendiri. Ia disimpulkan dari HDS. Di graf, sisinya digambar putus-putus. Yang menutupnya: spesifikasi produk, dan itu belum ada di proyek belajar ini.

## Satu klaim yang ditolak

**"Pipeline ini lebih cepat daripada inti single-cycle."** Tidak akan dikatakan. Yang terukur hanya jumlah siklus: 5.175 instruksi selesai dalam 5.175 siklus di single-cycle dan 6.151 siklus di pipeline. Menurut siklus, pipeline malah kalah. Keunggulannya ada di periode clock yang lebih pendek, dan itu belum diukur.

## Pertanyaan yang mungkin diajukan

| Pertanyaan | Jawaban |
|---|---|
| Kalau HDS dan RTL berbeda, mana yang diubah? | bandingkan dengan lapis di atasnya dulu. HDS biasanya menentukan, tetapi HDS juga bisa salah terhadap ISA |
| Modelnya ditulis orang yang sama. Apa gunanya? | terbatas. Karena itu ada GNU, Spike, dan mutan |
| Mengapa Spike tidak dipakai untuk instruksi yang ditolak? | Spike masuk ke trap, prosesor ini berhenti. Kebijakannya memang berbeda |
| Apa yang membuat klaimmu gugur? | satu kata yang ditolak tetapi mengubah register, memori, atau PC |
