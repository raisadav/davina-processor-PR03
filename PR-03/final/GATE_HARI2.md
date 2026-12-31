# Gate Hari 2

Gate WBS: instruksi legal menghasilkan efek register dan memori yang diharapkan; instruksi di luar profil tidak dianggap didukung; byte, halfword, dan word diuji sesuai kontrak. Gate per bab dari buku ada di [READINESS_GATES](READINESS_GATES.md).

**Penilaian teknis: terpenuhi pada simulasi.** Penilaian akhir tetap milik pembimbing, dan bagian Davina masih OPEN.

| Syarat | Hasil | Bukti |
|---|---|---|
| Instruksi legal memberi efek register yang benar | ya, 7 kelas non-memori | [RTL9-005.log](../evidence/chapter09/RTL9-005.log), [ISA9_SPIKE.log](../evidence/chapter09/ISA9_SPIKE.log) |
| Instruksi legal memberi efek memori yang benar | ya, 5 load dan 3 store | [RTL10-005.log](../evidence/chapter10/RTL10-005.log), [ISA10_SPIKE.log](../evidence/chapter10/ISA10_SPIKE.log) |
| Di luar profil tidak dianggap didukung | ya: FENCE, ECALL, EBREAK deferred; kata cacat illegal; keduanya tidak commit | [RTL9-001.log](../evidence/chapter09/RTL9-001.log), [RTL9-002.log](../evidence/chapter09/RTL9-002.log) |
| Byte, halfword, word sesuai kontrak | ya, semua offset | [tabel load](../evidence/chapter10/RTL10-002_tabel.csv), [jalur store](../evidence/chapter10/RTL10-003_jalur.csv), [alignment](../evidence/chapter10/RTL10-004_matriks.csv) |
| Trace instruksi dan memori | ya | [jejak Bab 9](../evidence/chapter09/MP09-PROGRAM_jejak.csv), [jejak Bab 10](../evidence/chapter10/MP10-PROGRAM_jejak.csv) |
| Fault dan repair | ya, semua mutan gagal dan RTL asli lulus lagi | [RINGKASAN](../evidence/RINGKASAN.md) |
| Bisa diulang dari salinan bersih | ya, kode keluar 0 | [REPRODUKSI_HARI2.log](../evidence/REPRODUKSI_HARI2.log) |

## Jejak satu load: `lbu x7, 1(x5)`, x5 = 0x2000, word memori 00008000

| Tahap | Blok | Nilai |
|---|---|---|
| Kelas | control_unit, mem_decode | LOAD, 1 byte, unsigned |
| Alamat efektif | ALU | 00002001 |
| Port | mem_path | alamat 00002000, read 1, offset 1 |
| Ambil dan perluas | load_unit | byte 80 menjadi 00000080 |
| Commit | mem_compose, mux tahap kedua | x7 = 00000080, PC + 4 |

## Batas klaim

Yang terbukti: perilaku fungsional pada vektor yang tercatat, di dua simulator untuk blok ber-SVA, sama dengan Spike pada empat program, dan sintesis generik tanpa latch atau loop.

Yang **tidak** diklaim: inti lengkap (Bab 11), RV32I lengkap, RV32IMAC, privileged atau trap, bus, FPGA, timing, ASIC, GDSII.
