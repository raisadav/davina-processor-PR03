# Jawaban Bab 1: bit menjadi perangkat keras (PR-D1.01)

| Item | Status | Bukti |
|---|---|---|
| NB01-001, NB01-002 | DONE | [notebook](notebook/NB_CH01.ipynb), CSV di [evidence/chapter01](../evidence/chapter01/) |
| RTL01-001, 002, 003 | DONE | [001](../evidence/chapter01/RTL01-001.log), [002](../evidence/chapter01/RTL01-002.log), [003](../evidence/chapter01/RTL01-003.log) |
| ISA01-001, 002, 003 | DONE | notebook |
| Mini-project Bitfield Inspector | DONE | [log](../evidence/chapter01/MP01-BITFIELD.log), ADR-CH01-001 di [DECISION_RECORD](../requirements/DECISION_RECORD.md) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Tegangan, noise margin, dan delay

VIL = 0,8 V dan VIH = 2,0 V: 0,1 V dan 0,7 V terbaca 0; 1,4 V tidak terdefinisi; 2,0 V dan 3,2 V terbaca 1. Noise margin contoh buku: NML = VIL - VOL = 0,4 V dan NMH = VOH - VIH = 0,4 V.

**Penalaran delay.** Dua gerbang berurutan 40 ps dan 70 ps memberi 110 ps, karena gerbang kedua baru bisa stabil setelah masukannya stabil. Dua gerbang paralel memberi 70 ps, yaitu yang terlambat. Angka ini ilustrasi, bukan data pustaka.

## RTL01-001 Unit logika

| Port | Arah | Arti |
|---|---|---|
| `a_i`, `b_i` | masuk, 1 bit | operand |
| `and_o or_o xor_o not_a_o nand_o nor_o xnor_o` | keluar, 1 bit | satu fungsi per keluaran |

| a | b | AND | OR | XOR | NOT a | NAND | NOR | XNOR |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |

XOR yang ditulis sebagai OR hanya berbeda di 11, jadi keempat kombinasi memang harus diuji.

## RTL01-002 Unit mask 32 bit

`op_i`: 00 AND, 01 OR, 10 XOR, 11 NOT a. Vektor: semua nol, semua satu, pola selang-seling, one-hot, dan acak ber-seed. Mutan "op 10 memberi OR" gagal pada a = b = FFFFFFFF: XOR harus 0, mutan memberi FFFFFFFF.

## RTL01-003 Tinjauan lebar dan signedness

| Kasus | Maksud penulis | Kontrak sebenarnya | Risiko | RTL benar | Uji batas |
|---|---|---|---|---|---|
| F1 `{1'b0, a_i + b_i}` | jumlah 9 bit | operand concat berlebar sendiri, jadi penjumlahan 8 bit | carry hilang | `{1'b0,a_i} + {1'b0,b_i}` | 1 + 255 = 256, mutan 0 |
| F2 `{24'b0, a_i}` | nilai signed 32 bit | selalu zero-extend | -128 menjadi 128 | `{{24{a_i[7]}}, a_i}` | pola 80 |
| F3 `$signed(a_i) < b_i` | banding signed | satu operand unsigned membuat keduanya unsigned | urutan terbalik untuk nilai negatif | `$signed` di kedua sisi | 0 < -128 harus salah |
| F4 `(count_i + 1) == 0` | deteksi wrap 4 bit | konstanta tanpa ukuran 32 bit, jadi 15 + 1 = 16 | wrap tidak pernah terdeteksi | `(count_i + 4'd1) == 4'd0` | count = 15 |
| F5 `logic [7:0] antara` | hasil kali 16 bit | hasil antara dipotong 8 bit | bit atas hilang | `logic [15:0] antara` | 2 x 128 = 256, mutan 0 |

**Temuan penting:** Verilator `-Wall` hanya memperingatkan F5. F1 sampai F4 lolos lint tanpa peringatan dan baru terlihat lewat uji batas. Lint bersih bukan bukti lebar dan signedness benar.

## ISA01

- **001.** `0x003100B3` = `0000000 00011 00010 000 00001 0110011`; `0xFFF28293` = `111111111111 00101 000 00101 0010011`; `0x00000013` = hanya bit 4, 1, 0 yang bernilai 1.
- **002.** Field `0x003100B3`: [6:0]=0x33, [11:7]=1, [19:15]=2, [24:20]=3, [31:25]=0. Lima slice soal tidak mencakup [14:12]; tanpa itu rekonstruksi `0x00012083` salah, jadi [14:12] ikut diambil.
- **003.** `1111 1111 1101`: unsigned 4093, signed -3, sign-extend `0xFFFFFFFD`. Mengulang bit tanda menjaga nilai karena -2^11 = -2^31 + 2^30 + ... + 2^11.

## Mini-project Bitfield Inspector

Interface RTL ditulis lebih dulu: `edurv32_bitmask #(WIDTH)`, masuk `word_i`, `mask_i`; keluar `masked_o = word_i & mask_i`, `nonzero_o = |masked_o`. Seed 1701; setiap pasangan word, mask, dan harapan ada di berkas vektor evidence. Ketidakcocokan pada RTL bersih: 0. Defect "mask 16 bit" gagal pertama di mask `00010000`, tepat satu bit di atas batas yang hilang. Seed, kata, mask, harapan notebook, hasil RTL, dan jumlah beda ada di [MP01_hasil.csv](../evidence/chapter01/MP01_hasil.csv).
