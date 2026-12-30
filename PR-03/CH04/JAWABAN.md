# Jawaban Bab 4: ALU (PR-D1.04)

| Item | Status | Bukti |
|---|---|---|
| NB4-001 sampai 004 | DONE | [notebook](notebook/NB_CH04.ipynb), CSV di [evidence/chapter04](../evidence/chapter04/) |
| RTL4-001 sampai 005 | DONE | log per ID di [evidence/chapter04](../evidence/chapter04/) |
| ISA4-001 sampai 004 | DONE | notebook |
| Mini-project ALU release candidate | DONE, kecuali reproduksi rekan | [final/RILIS_ALU.md](../final/RILIS_ALU.md) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

Spesifikasi lengkap ALU ada di [HDS.md](../requirements/HDS.md).

## NB4

- **001.** Untuk lebar w, carry ADD terjadi pada 2^(w-1) x (2^w - 1) pasangan dan overflow tepat seperempat pasangan, terbukti untuk w = 2 sampai 8.
- **003.** Carry bit 1 ke bit 2 diputus: 96 dari 256 pasangan salah, pertama a=1, b=3, selisih selalu 4. Defect aktif hanya bila (a mod 4) + (b mod 4) >= 4.
- **004.** Keempat kombinasi carry dan overflow muncul pada 4 bit: 1+1, 15+1, 7+1, 8+8. Jadi salah satu flag tidak bisa menggantikan yang lain.

## RTL4

| ID | Verifikasi | Defect dan tanda pertama |
|---|---|---|
| 001 full adder | 8 kombinasi lawan a+b+c | suku `b & cin` hilang: a=0, b=1, cin=1 |
| 002 ripple adder | lebar 2, 4, 8 habis, carry-in 0 dan 1 | rantai putus di bit 2: 0+3+1 memberi 0 |
| 003 add/sub | lebar 5 habis; 32 bit batas dan acak | tanpa +1: 0-0 memberi 31; carry dipakai sebagai overflow: 1+15 |
| 004 shift/compare | 32 jarak geser dengan bit atas B kotor | SRA isi nol: 80000001; SLT unsigned |
| 005 ALU | 5072 vektor model, invariant, 16 kode | delapan mutan, lihat log |

Invariant RTL4-001 sampai 004 adalah kesamaan dengan aritmetika integer pada setiap vektor. RTL4-005 punya modul invariant tersendiri; mutan M8 juga tertangkap oleh modul itu saja.

## ISA4

- **001.** Tabel lengkap di notebook. ADD dan SUB menghasilkan bit yang sama untuk signed maupun unsigned; yang peka tanda hanya SRL/SRA dan SLT/SLTU.
- **002.** A = FFFFFFFF, B = 1: SLT 1 karena -1 < 1; SLTU 0 karena 4294967295 > 1. Bit sama, bobot MSB berbeda.
- **003.** 0x12345621, b[4:0] = 1. Bit 5 bernilai 1 dan harus diabaikan; implementasi yang memakai 6 bit akan menggeser 33.
- **004.** 0xC, 0xA, 0xFFFFFFF5, 0. SUB memberi carry 1 karena tidak ada borrow.

## Apa yang dibuktikan

Terbukti: fungsi, status, dan kebijakan kode ilegal pada vektor di log, serta bebas latch dan loop kombinasional. Belum terbukti: frekuensi, area, daya, dan perilaku setelah tata letak.

## Prediksi awal 4.1.2

| a | b | sum | carry |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Jadi sum = a XOR b dan carry = a AND b. Satu bit hasil tidak cukup untuk 1 + 1; carry membuat bit berikutnya bergantung pada bit ini.
