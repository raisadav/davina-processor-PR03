# Jawaban Bab 3: logika sekuensial (PR-D1.03)

| Item | Status | Bukti |
|---|---|---|
| NB3-001 sampai 006 | DONE | [notebook](notebook/NB_CH03.ipynb), CSV di [evidence/chapter03](../evidence/chapter03/) |
| RTL3-001 sampai 006 | DONE | log, `_sva.log`, dan waveform beranotasi per ID di [evidence/chapter03](../evidence/chapter03/) |
| ISA3-001 sampai 004 | DONE | notebook |
| Mini-project Verified Control Sequencer | DONE | [log](../evidence/chapter03/MP03-SEQUENCER.log), [SVA](../evidence/chapter03/MP03-SEQUENCER_sva.log) |
| Confidence check | OPEN | [diisi Davina](CONFIDENCE_CHECK.md) |

Semua reset aktif tinggi dan sinkron, kecuali RTL3-001 yang memang tanpa reset. Prioritas: reset, enable, lalu arah.

## Interface dan state

| ID | Port | State | Aturan pembaruan |
|---|---|---|---|
| 001 `edurv32_dff` | clk, d, q | q (1) | q mengambil d di tepi naik |
| 002 `edurv32_reg_en` | clk, reset, enable, d, q | q (WIDTH) | reset ke 0; enable mengambil d; selain itu tahan |
| 003 `edurv32_counter` | clk, reset, enable, count | count (WIDTH) | naik modulo 2^WIDTH |
| 004 `edurv32_updown` | clk, reset, enable, up, count | count (WIDTH) | naik atau turun, wrap dua arah |
| 005 `edurv32_fsm3` | clk, reset, start, complete, ack, busy, done, state | state (2) | IDLE, WORK, DONE; kode 3 kembali ke IDLE |
| 006 `edurv32_sync2` | clk, reset, async, sync | meta, sync | async terlihat setelah dua tepi |

**Yang tidak dibuktikan RTL3-006.** Simulasi hanya menunjukkan latensi dua tepi. Metastabilitas, MTBF, dan jarak penempatan dua flip-flop tidak terlihat di RTL.

## Mini-project: sequencer

```mermaid
stateDiagram-v2
  [*] --> IDLE: reset
  IDLE --> LOAD: start_i
  LOAD --> EXECUTE: load_complete_i
  EXECUTE --> DONE: execute_complete_i
  DONE --> IDLE: selalu
  ILEGAL --> IDLE: kode 4 sampai 7
```

| State | load_enable_o | execute_enable_o | done_o |
|---|---|---|---|
| IDLE (0) | 0 | 0 | 0 |
| LOAD (1) | 1 | 0 | 0 |
| EXECUTE (2) | 0 | 1 | 0 |
| DONE (3) | 0 | 0 | 1 |
| 4 sampai 7 | 0 | 0 | 0 |

**Mengapa Moore.** Keluaran hanya bergantung pada state, jadi tidak ada jalur dari masukan ke keluaran dan tidak ada glitch akibat masukan yang berubah di tengah siklus. Biayanya satu siklus lebih lambat bereaksi, dan itu dapat diterima untuk kontrol.

**Mutan:** transisi LOAD ke EXECUTE dihapus, satu keluaran dibalik, pemulihan ilegal dihapus, tepi turun, dan reset diabaikan. Kelimanya tertangkap. Sepuluh urutan cakupan terisi (tabel di notebook).

**Refleksi.** Prosesor multi-siklus memakai pola yang sama: fetch, decode, execute, memory, writeback menjadi state, dan sinyal "selesai" menahan state sampai memori siap. Pengendali bus menahan permintaan dengan cara yang sama sampai ada balasan. Yang harus ditambah: batas waktu tunggu, karena sequencer ini menunggu selamanya bila `load_complete_i` tidak pernah datang.

## Catatan akar masalah: kegagalan palsu di Verilator

- **Tanda:** RTL3-005 dan MP03 lulus di Icarus tetapi gagal di Verilator, `SVA a_mulai` dan `a_pulih`.
- **Divergensi pertama:** siklus injeksi kode ilegal, bukan siklus fungsional.
- **Akar masalah:** testbench melakukan `force` tepat setelah transisi sah diminta, sehingga state ditimpa sebelum SVA menilainya. RTL tidak salah.
- **Perbaikan:** satu siklus diam sebelum injeksi, di testbench.
- **Regresi:** Icarus, Verilator bersih, dan mutan SVA diulang; semuanya sesuai harapan.

## NB3 dan ISA3 singkat

- **NB3-001.** Data dicuplik 0, 1, 1, 1, 0; pulsa rendah di antara dua tepi tidak pernah terlihat.
- **NB3-005.** 120 + 1800 + 90 + 150 = 2160 ps, sekitar 463 MHz. *Aritmetika belajar, bukan kemampuan silikon.*
- **NB3-006.** Frekuensi tujuan atau laju data dua kali: risiko dua kali. Tambahan satu tau waktu resolusi: risiko dibagi e. MTBF nyata butuh data karakterisasi teknologi.
- **ISA3-001.** PC: 0, 4, 8, 0x20. **ISA3-002.** x5 bertahan 7 sampai ditulis 9. **ISA3-003.** Pencacah naik hanya saat instruksi selesai. **ISA3-004.** Lihat tabel inventaris di notebook.

## Prediksi awal 3.1.1, dan kekeliruan Gambar 3.1

| Tepi naik ke- | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| d saat tepi | 1 | 1 | 0 | 1 |
| **q sesudah tepi, menurut aturan** | **1** | **1** | **0** | **1** |
| q yang digambar di buku | 1 | 0 | 1 | 1 |

Teks buku menyatakan q hanya mengambil d di tepi naik. Dengan aturan itu, q di Gambar 3.1 (halaman 86) keliru pada tepi ke-2 dan ke-3. Gelombang clk dan d dari gambar itu dijalankan ke `edurv32_dff`, dan hasilnya 1, 1, 0, 1: [NP3-GAMBAR31.log](../evidence/chapter03/NP3-GAMBAR31.log). Sebaiknya dilaporkan ke pembimbing.

## Temuan: simulasi bisa menyembunyikan reset yang hilang

Tanpa reset, state di simulasi mulai dari X, lalu `default: state_d = IDLE` membuatnya tampak pulih sendiri. Di perangkat keras state awalnya bisa LOAD atau EXECUTE. Karena itu reset diuji dari setiap state aktif, dan mutan "reset diabaikan" (M5) memang tertangkap di sana. Rinciannya di [AI_REVIEW_BAB1-6](../evidence/AI_REVIEW_BAB1-6.md).
