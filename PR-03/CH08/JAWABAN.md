# Jawaban Bab 8: datapath satu siklus (PR-D2.08)

| Item | Status | Bukti |
|---|---|---|
| NB8-001 sampai 004 | DONE | [notebook](notebook/NB_CH08.ipynb), CSV di [evidence/chapter08](../evidence/chapter08/) |
| RTL8-001 sampai 005 | DONE | log per ID di [evidence/chapter08](../evidence/chapter08/) |
| ISA8-001 sampai 005 | DONE | [ISA8_GNU.log](../evidence/chapter08/ISA8_GNU.log), [ISA8_SPIKE.log](../evidence/chapter08/ISA8_SPIKE.log), notebook |
| Mini-project Controlled One-Cycle Execution Slice | DONE | [RTL8-004.log](../evidence/chapter08/RTL8-004.log), [coverage](../evidence/chapter08/RTL8-005_coverage.csv) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

## Tujuh kolom wajib per latihan

| ID | Concept | Exercise | Tool | Input | Procedure | Expected Signature | Evidence |
|---|---|---|---|---|---|---|---|
| NB8-001 | kode selector adalah kontrak proyek | tabel rute | Python, HDS | nilai sumber yang mudah dibedakan | daftar semua kode | satu kode sah satu sumber | nb8_001_route_table.csv |
| NB8-002 | oracle independen | 10.000 transaksi | Python, seed 8002 | operand dan rute acak | bandingkan arti instruksi dengan rute | 0 beda; harapan salah gagal | notebook |
| NB8-003 | nilai lama dibaca, nilai baru sesudah tepi | register alias | Python | x5 = 7, x12 = 11; rd = x5, x12, x0 | catat sebelum dan sesudah | 18, 18, 0; selector ilegal menahan | NB8-003_alias.csv |
| NB8-004 | periode ditentukan jalur terpanjang | anggaran delay hipotetis | Python | enam delay contoh, ±25% | rumus per rute, sensitivitas | OP terpanjang; ALU paling berpengaruh | NB8-004_sensitivitas.csv |
| RTL8-001 | sumber ALU-A | mux rs1 atau PC | Icarus, Verilator, Yosys | habis kode, acak | bandingkan | kode 2 dan 3 nol serta ilegal | RTL8-001.log |
| RTL8-002 | sumber ALU-B | mux rs2 atau immediate | Icarus, Verilator, Yosys | dua kode, acak | bandingkan | hanya sumber terpilih yang lewat | RTL8-002.log |
| RTL8-003 | sumber writeback | mux ALU, PC+4, immediate | Icarus, Verilator, Yosys | habis kode, acak | bandingkan | kode 3 nol serta ilegal | RTL8-003.log |
| RTL8-004 | blok beku disambung | datapath terintegrasi | Icarus, Verilator, Python | rute wajib dan alias | jejak dan commit | delapan langkah Tabel 8.9 | RTL8-004.log |
| RTL8-005 | state scoreboard | aliran acak | Icarus, Verilator, Python | rute acak, ilegal, alias | bandingkan nilai antara dan state | sepuluh mutan tertangkap | RTL8-005.log |
| ISA8-001 | operasi sama, sumber B berbeda | ADD dan ADDI | GNU, Spike | x5 = 7, x12 = 11, imm = 12 | bandingkan field dan rute | 18 dan 19 | ISA8_rute.csv |
| ISA8-002 | immediate U punya dua rute | LUI dan AUIPC | GNU, Spike | imm 0x12345, PC 0x100 | hitung keduanya | 12345000 dan 12345100 | ISA8_rute.csv |
| ISA8-003 | target dan link terpisah | JAL | GNU, Spike | PC 0x200, +64 | pisahkan dua hasil | 240 dan 204 | ISA8_rute.csv |
| ISA8-004 | branch tidak punya rd | BEQ | GNU, Spike | diambil dan tidak | periksa bit [11:7] | tidak ada tulis register | ISA8_rute.csv |
| ISA8-005 | alamat bisa dihitung, memori belum ada | LW dan SW | GNU | `lw x10, 12(x5)`, `sw x12, 16(x5)` | daftar rute yang kurang | celah tercatat untuk Bab 10 | notebook |

Perintah: `python3 tools/regresi.py --id <ID>` dan `python3 tools/isa_hari2.py`.

## Tabel rute

| Kelas | ALU-A | ALU-B | Operasi | Writeback | Tulis rd |
|---|---|---|---|---|---|
| OP | rs1 (0) | rs2 (0) | dari decode | ALU (0) | ya |
| OP-IMM | rs1 (0) | immediate (1) | dari decode | ALU (0) | ya |
| AUIPC | PC (1) | immediate (1) | ADD | ALU (0) | ya |
| LUI | tidak dipakai | tidak dipakai | tidak dipakai | immediate (2) | ya |
| JAL, JALR | tidak dipakai | tidak dipakai | tidak dipakai | PC+4 (1) | ya |
| BRANCH | tidak dipakai | tidak dipakai | tidak dipakai | - | tidak |

ISA menentukan hasilnya, proyek menentukan nomor selectornya.

## Pemilik sinyal

| Sinyal | Dihasilkan oleh | Dipakai oleh |
|---|---|---|
| rs1_data, rs2_data | register file Bab 5 | selector A dan B, pembanding cabang |
| imm | immediate generator Bab 6 | selector B dan writeback |
| pc | register PC Bab 7 | selector A, PC+4 |
| alu_a, alu_b | selector Bab 8 | ALU Bab 4 |
| alu_result | ALU | selector writeback |
| wb_data | selector writeback | port tulis register file |
| a_sel, b_sel, wb_sel, rf_we | testbench di Bab 8, unit kontrol di Bab 9 | selector dan register file |
| illegal | selector dan ALU | penahan tulis (ADR-DP-001) |

## Jejak satu siklus: `add x5, x5, x12`

| Waktu | x5 | Yang terjadi |
|---|---|---|
| sebelum tepi naik | 7 | rs1 = 7, rs2 = 11, ALU 18, wb_data 18 |
| tepi naik | 7 menjadi 18 | register file menangkap wb_data |
| sesudah tepi naik | 18 | port baca menampilkan 18; siklus berikutnya memakai nilai baru |

## Prediksi 8.1.2: satu ALU, beberapa sumber

ADD memakai rs1 dan rs2. ADDI memakai rs1 dan immediate. AUIPC memakai PC dan immediate. Karena satu masukan ALU punya lebih dari satu calon sumber, dibutuhkan mux di kedua sisi.

## Catatan akar masalah: hasil ADDI ikut berubah saat rs2 berubah

- **Tanda:** operand B sama dengan isi rs2, bukan immediate (RTL8-005 M2).
- **Yang tetap benar:** ADD, LUI, dan link.
- **Divergensi pertama:** `alu_b_o`, sebelum ALU.
- **Akar masalah:** selector ALU-B diabaikan.
- **Requirement yang dilanggar:** HDS-DP-004.
- **Perbaikan:** kembalikan mux ALU-B.
- **Regresi:** RTL8-002, 004, 005; RTL asli lulus lagi.

## Catatan selector satu bit

Selector ALU-B hanya satu bit, jadi tidak punya kode ilegal. Yang bisa salah adalah nilai x; assertion menolaknya lewat injeksi di Icarus.

## Batasan

- Selector masih diberikan testbench.
- Tidak ada memori data. NB8-004 memakai angka hipotetis dan bukan hasil STA.
