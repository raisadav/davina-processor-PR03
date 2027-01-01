# Kunci lembar prediksi, Hari 3

Disusun dengan bantuan AI. Angkanya dihitung ulang dengan model Bab 11, 13, dan 14. **Dibuka sesudah lembarnya diisi.**

| No | Jawaban | Alasan |
|---|---|---|
| 1 | register tetap; word di 0x108 menjadi isi x6; PC 0x44 | store tidak punya rd |
| 2 | deferred; PC tetap 0x20 | sah menurut ISA, jalurnya belum ada |
| 3 | dibaca di 0x204; x0 tetap 0; PC maju 4 | yang dibuang hanya hasilnya |
| 4 | target tidak rata; x1 tetap; PC tetap 0x80 | target 0x8A bukan kelipatan 4. Ini bukan illegal dan bukan trap |
| 5 | tidak | kesalahan di tengah bisa tertutup oleh instruksi sesudahnya |
| 6 | HDS, lalu aturan di atasnya (ISA, ADR) | uji yang lulus hanya berarti uji dan RTL sepakat. Dokumen yang menentukan dicek lebih dulu, baru yang keliru diubah |
| 7 | contoh didukung: 500 pemeriksaan store pada uji ini cocok dengan harapannya. Contoh tidak didukung: semua store benar, atau prosesornya benar | log hanya berbicara tentang yang dijalankan |
| 8 | contoh: "data baca harus tersedia di siklus yang sama dengan permintaannya", atau "paling lambat satu siklus sesudahnya" | ada kejadian awal, batas, dan cara mengukurnya |
| 9 | 4, 5, 3, 4 | F D X C; F D X M C; F D C; F D X C |
| 10 | 43 siklus; CPI 4,3 | 7 x 4 + 3 x 5 = 28 + 15 |
| 11 | 6 selama EXECUTE; 12 sesudah COMMIT | hasilnya menunggu di exec_q |
| 12 | pemeriksaan waktu (model jadwal atau assertion) | model arsitektur hanya melihat hasil |
| 13 | 12 siklus; commit di siklus 7 | N + 4; instruksi ke-k commit di siklus k + 4 |
| 14 | EX | masuk di siklus 2, ID di 3, EX di 4 |
| 15 | ISA: 4. Pipeline Bab 14: 101 | x5 yang baru belum ditulis. Pemeriksa profil menolak program ini; obatnya di Bab 15 |
| 16 | tidak | tanpa valid, isi kawat tidak berarti apa-apa |
