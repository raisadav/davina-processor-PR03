# Confidence check Bab 00: sebelum membangun prosesor

Pernyataan diparafrase dari buku. Kolom pegangan dipakai untuk belajar, bukan untuk disalin saat demo.
Davina mengisi `[x]` hanya setelah bisa menjelaskan atau mengerjakannya **tanpa melihat jawaban**.

| No | Saya bisa... | Jawaban pegangan | Davina |
|---|---|---|---|
| 1 | menjelaskan prosesor sebagai rantai bukti, bukan hanya diagram blok | Diagram hanya menunjukkan struktur. Prosesor baru bisa dipercaya bila tiap requirement terhubung ke arsitektur, RTL, uji, dan hasil yang bisa diulang. | [ ] |
| 2 | membedakan requirement, arsitektur, HDS, model acuan, RTL, verifikasi, dan bukti implementasi | Requirement: apa yang wajib. Arsitektur: siapa menanggung apa. HDS: kontrak satu blok. Model: harapan independen. RTL: wujudnya. Verifikasi: pembandingan. Bukti implementasi: laporan sintesis dan timing. | [ ] |
| 3 | menjelaskan urutan BIBC dan memakainya untuk konsep baru | Build Intuition Before Concept: kebutuhan, stimulus, pengamatan, tanda, hipotesis fungsi, representasi, lalu tanggung jawab komponen. | [ ] |
| 4 | mengenali sumber kebenaran normatif, proyek, eksekutabel, dan implementasi | Normatif: spesifikasi RISC-V. Proyek: HDS dan ADR. Eksekutabel: model dan uji. Implementasi: RTL dan netlist. Bila bertentangan, normatif menang. | [ ] |
| 5 | menyebutkan mengapa AI dan RAG hanya asisten | Keluarannya bisa lancar tetapi salah, dan tidak menanggung keputusan. Klaimnya harus diuji dengan spesifikasi, model, dan regresi. | [ ] |
| 6 | mengulang lingkungan alat dari perintah tertulis | Ikuti README: `lab.bat cek`, lalu `python3 tools/regresi.py`. Versi alat dicatat di tiap log. | [ ] |
| 7 | menjalankan contoh self-checking Bab 0 | `python3 tools/regresi.py CH00`; empat kombinasi AND diperiksa otomatis. | [ ] |
| 8 | merusak contoh dan menunjukkan uji mendeteksinya | Mutan M1 mengganti AND dengan OR; gagal pertama di a=0, b=1. | [ ] |
| 9 | menjelaskan mengapa PASS-FAIL-PASS lebih kuat dari PASS | PASS saja bisa berasal dari uji yang tidak memeriksa apa-apa. FAIL pada mutan membuktikan uji peka; PASS terakhir membuktikan perbaikannya. | [ ] |
| 10 | menjelaskan mengapa waveform terutama alat diagnosis | Mata mudah melewatkan satu siklus salah dan tidak bisa diulang otomatis. Keputusan lulus diambil pembandingan otomatis. | [ ] |
| 11 | menjelaskan peran Requirements Traceability Matrix | Menghubungkan tiap requirement ke desain, uji, dan bukti, sehingga yang belum teruji langsung terlihat. | [ ] |
| 12 | menjelaskan pentingnya pembekuan interface saat integrasi | Blok lain bergantung pada port dan arti kodenya. Perubahan diam-diam merusak blok yang tadinya sudah lulus. | [ ] |
| 13 | membedakan validasi FPGA dan sign-off ASIC | FPGA menunjukkan fungsi pada satu perangkat. ASIC masih butuh STA semua corner, DRC, LVS, DFT, daya, dan ESD. | [ ] |
| 14 | menyebutkan bukti sebelum memakai istilah siap tape-out | Verifikasi tertutup, STA bersih, DRC/LVS bersih, DFT, daya/IR, ESD, dan persetujuan sign-off. Paket ini tidak punya satu pun, jadi tidak mengklaimnya. | [ ] |
| 15 | menjelaskan apa yang membuat paket IP lebih dari satu berkas RTL | HDS, model, testbench, assertion, daftar defect, bukti, keputusan, versi, dan batas pemakaian. | [ ] |
| 16 | meninjau klaim teknik buatan AI | Tanyakan empat hal: sumbernya, asumsinya, batas berlakunya, dan buktinya. | [ ] |

Jumlah: 16 pernyataan. Status: OPEN sampai kolom Davina terisi.
