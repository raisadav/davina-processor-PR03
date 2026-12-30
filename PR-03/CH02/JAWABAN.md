# Jawaban Bab 2: logika kombinasional (PR-D1.02)

| Item | Status | Bukti |
|---|---|---|
| NB02-001, 002, 003 | DONE | [notebook](notebook/NB_CH02.ipynb), CSV di [evidence/chapter02](../evidence/chapter02/) |
| RTL02-001 sampai 004, pustaka LIB02 | DONE | log per ID di [evidence/chapter02](../evidence/chapter02/) |
| ISA02-001, 002, 003 | DONE | notebook |
| Mini-project Instruction Field Router | DONE | [log](../evidence/chapter02/MP02-ROUTER.log), ADR-CH02-001 |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Diagram logika: Instruction Field Router

```mermaid
flowchart LR
  I["kata 32 bit"] --> R1["rs1 = [19:15]"] & R2["rs2 = [24:20]"] & RD["rd = [11:7]"]
  R1 & R2 & RD --> M{"mux, sel_i"}
  M --> F["field_o, 5 bit"] --> D["decoder 5 ke 32"] --> H["onehot_o"]
  S["sel_i = 3"] --> X["illegal_o = 1, keluaran dipaksa 0"]
```

## NB02

- **001.** Mux empat masukan memilih A, B, C, D untuk selector 0 sampai 3. Defect geser kelebihan satu gagal sejak index 0 dan mengenai semua index. Index 7 menjadi nol, sedangkan sisanya tetap one-hot di tempat yang salah; karena itu invariant one-hot saja tidak cukup.
- **002.** Bentuk kanonik 001, 011, 101, 111 setara dengan C. Kandidat salah `B AND C` disangkal oleh (0,0,1).
- **003.** AND empat masukan: rantai 3 tg, pohon 2 tg. Graf yang memuat loop ditolak dengan menyebutkan jalurnya.

## RTL02

| ID | Kontrak | Tanda kegagalan mutan |
|---|---|---|
| 001 mux berparameter | 2 sampai 16 sumber, selector `$clog2(SOURCES)`; kode tak terpakai memberi 0 dan galat; SOURCES 1 dan 17 ditolak saat elaborasi | SOURCES=3, sel=3: mutan memberi sumber 0 tanpa galat |
| 002 decoder 5 ke 32 | one-hot bila enable, nol bila tidak | index 31 muncul di bit 30 |
| 003 priority encoder | bit terbesar menang, `valid_o` 0 bila kosong, 256 pola | `request=00000011`: mutan memberi 0, harus 1 |
| 004 comparator | sama, kurang unsigned, kurang signed | a=0, b=80000000: unsigned benar, signed salah |

Pustaka LIB02 juga memuat dua defect struktural: `default` dihapus (latch) dan umpan balik kombinasional. Keduanya gagal di simulasi dan ditolak Yosys.

## ISA02

- **001.** Opcode empat kata: `0110011`, `0000011`, `0100011`, `0010011`; semuanya berbeda.
- **002.** `0x00C283B3`: rs1 = 5, rs2 = 12, rd = 7. Pada store `0x00112223`, posisi "rd" berisi 4, padahal store tidak punya rd; bit itu potongan immediate.
- **003.** `0xFFD`: zero-extend 4093, sign-extend -3. Keduanya sama persis bila bit 11 = 0, jadi uji dengan immediate positif tidak akan menemukan extender yang salah.

## Prediksi awal 2.1.1

Pilihan 0 memberi 0 (nilai register), pilihan 1 memberi 1 (nilai immediate). Bila kedua nilai sama, keluaran sama untuk pilihan apa pun, jadi uji dengan nilai sama tidak bisa menemukan mux yang tertukar. Bila pilihan berubah saat nilainya berbeda, keluaran ikut berubah setelah delay, dan bisa ada glitch sebelum stabil. Mux tidak menyimpan apa pun.
