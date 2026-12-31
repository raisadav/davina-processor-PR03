# Jawaban Bab 7: program counter dan alur kontrol (PR-D2.07)

| Item | Status | Bukti |
|---|---|---|
| NB7-001 sampai 004 | DONE | [notebook](notebook/NB_CH07.ipynb), CSV di [evidence/chapter07](../evidence/chapter07/) |
| RTL7-001 sampai 005 | DONE | log per ID di [evidence/chapter07](../evidence/chapter07/) |
| ISA7-001 sampai 005 | DONE | [ISA7_GNU.log](../evidence/chapter07/ISA7_GNU.log), [ISA7_SPIKE.log](../evidence/chapter07/ISA7_SPIKE.log), notebook |
| Mini-project Verified Control-Flow Explorer | DONE | [RTL7-005.log](../evidence/chapter07/RTL7-005.log), baris `JEJAK` |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

Opsi ISA: `-march=rv32i -mabi=ilp32`. Versi alat, seed, dan hash berkas ada di kepala setiap log.

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB7-001 | PC adalah state; bawaannya PC+4 | jelajahi transisi PC | Python, spesifikasi | PC dekat 0, batas 2^32, target | prediksi, hitung, catat | urut PC+4; redirect memilih target | NB7-001_transisi.csv |
| NB7-002 | tanda mengubah keputusan cabang | matriks enam relasi | Python, spesifikasi | 25 pasangan batas | bandingkan BLT dengan BLTU | berbeda tepat saat bit 31 kedua operand berbeda | NB7-002_matriks.csv |
| NB7-003 | oracle terpisah dari RTL | uji oracle | Python, spesifikasi | diambil/tidak, maju/mundur, JAL, JALR, cacat | unit test dan 10.000 acak | link selalu PC+4; kelas ganda ilegal | NB7-003_oracle.csv |
| NB7-004 | defect punya tanda | sembilan mutasi | Python | delapan vektor | mutasi, cari vektor pengaktif | tiap cacat punya vektor terpendek | NB7-004_mutasi.csv |
| RTL7-001 | satu nilai PC di-commit per tepi | register PC | Icarus, Verilator, Yosys | reset dan beberapa next PC | uji reset tanpa clock, tepi naik, tepi turun | reset memberi 0; berubah hanya di tepi naik | RTL7-001.log |
| RTL7-002 | enam relasi, dua jenis tanda | pembanding cabang | Icarus, Verilator, Python | pasangan batas dan acak | bandingkan dengan oracle | funct3 010 dan 011 ilegal | RTL7-002.log |
| RTL7-003 | calon next PC dan link | logika alur kontrol | Icarus, Verilator, Python | terarah dan acak | bandingkan semua keluaran | mutan dasar PC+4 gagal di target | RTL7-003.log |
| RTL7-004 | field dan register menggerakkan alur | integrasi Bab 6, 5, 7 | Icarus, Verilator, Python | kata mesin sah dan cacat | bandingkan target, link, PC | PC hanya maju bila sah dan rata | RTL7-004.log |
| RTL7-005 | bukti urutan program | jejak sembilan skenario | Icarus, Verilator, Python | program terarah dan acak | cetak jejak, bandingkan | delapan skenario buku ada; mutan mengubah jejak | RTL7-005.log |
| ISA7-001 | offset negatif relatif PC | loop mundur | GNU, Spike | `bne x5, x0, .-8` | hitung tangan, assemble, jalankan | 80000010 - 8 = 80000008 | ISA7_GNU, ISA7_SPIKE |
| ISA7-002 | pola bit sama, arti berbeda | BLT dan BLTU | GNU, Spike | FFFFFFFF dan 1 | prediksi, jalankan | BLT diambil, BLTU tidak | ISA7_SPIKE.csv |
| ISA7-003 | link bukan target | JAL | GNU, Spike | `jal x1, .+12` | hitung keduanya | link PC+4 | ISA7_SPIKE.csv |
| ISA7-004 | bit 0 dinolkan | JALR ganjil | GNU, Spike | rs1 + imm ganjil | hitung, jalankan | target genap | ISA7_SPIKE.csv |
| ISA7-005 | misaligned adalah bukti, bukan trap | target tidak rata | GNU, Spike, model | `jal x1, .+6` | bandingkan batas profil | dilaporkan; PC ditahan | ISA7_SPIKE.log, baris BATAS |

Perintah: `python3 tools/regresi.py --id <ID>` untuk RTL dan `python3 tools/isa_hari2.py` untuk ISA.

## Aturan next PC

| Kelas | Kondisi | next PC | link |
|---|---|---|---|
| urut | bukan branch atau jump | PC + 4 | PC + 4, tidak dipakai |
| branch | relasi benar | PC + imm B | tidak dipakai |
| branch | relasi salah | PC + 4 | tidak dipakai |
| JAL | selalu | PC + imm J | PC + 4 |
| JALR | funct3 = 000 | (rs1 + imm I), bit 0 dinolkan | PC + 4 |
| ilegal atau kelas ganda | - | PC + 4 sebagai calon; PC ditahan | - |

## Hitungan tangan

- **Loop mundur:** PC = 0x80000010, imm = -8, jadi target 0x80000008.
- **JAL:** PC = 0x200, imm = 0x20, target 0x220, link 0x204.
- **JALR ganjil:** 0x1001 + 4 = 0x1005 = ...0101; bit 0 dinolkan menjadi 0x1004.
- **BLT dan BLTU:** FFFFFFFF adalah -1 (signed) atau 4.294.967.295 (unsigned). -1 < 1 benar; 4.294.967.295 < 1 salah.

## Prediksi 7.1.2: apa yang harus diingat antar-siklus?

Hanya alamat instruksi sekarang, 32 bit. Instruksinya sendiri tidak perlu disimpan karena bisa diambil lagi dari alamat itu. Sumber nilai berikutnya bisa PC+4 atau target.

## Catatan akar masalah: target cabang meleset 4

- **Tanda:** BEQ mundur menuju PC + imm + 4 (RTL7-003 M2).
- **Yang tetap benar:** keputusan diambil atau tidak, link, dan instruksi urut.
- **Divergensi pertama:** `next_pc_o` pada cabang yang diambil.
- **Akar masalah:** target dihitung dari PC+4, bukan dari PC sekarang.
- **Requirement yang dilanggar:** HDS-CF-004.
- **Perbaikan:** target = `pc_i + imm_i`.
- **Regresi:** RTL7-003 dan RTL7-005; RTL asli lulus lagi.

## Jalur waktu kandidat

Baca register, pembanding cabang, mux next PC, setup PC. Belum ada STA, jadi panjang jalur ini tidak diklaim.

## Batasan

- Misaligned hanya dilaporkan. Trap, mepc, dan mcause ada di Bab 25.
- Reset diuji sebagai fungsi. Pelepasan reset (recovery/removal, RDC) di luar bukti ini.
- Link belum ditulis ke rd; jalurnya ada di Bab 8.
