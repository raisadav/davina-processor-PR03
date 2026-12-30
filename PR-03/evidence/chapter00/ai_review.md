# Catatan ai_review

**Alat:** Claude (Anthropic), lewat Claude Code. **Lingkup:** Bab 0 sampai 6.

**Yang dibuat AI.** RTL, testbench, model Python, SVA, notebook, runner, dan dokumen di paket ini ditulis AI berdasarkan WBS dan buku. Davina belum menulis ulang atau menyetujuinya. Ini perlu disampaikan apa adanya saat pengumpulan.

| Risiko | Mitigasi | Sisa risiko |
|---|---|---|
| Model dan RTL ditulis pihak yang sama, jadi bisa salah paham bersama | bentuk model sengaja berbeda; encoding dicek GNU untuk 914 instruksi; uji unit ALU ditulis dari nilai tangan | salah tafsir kontrak buku tidak terdeteksi oleh model |
| Uji tampak lulus tanpa memeriksa | setiap latihan RTL punya mutan yang wajib gagal; jumlah pemeriksaan minimum dipaksa | defect yang tidak terpikirkan |
| Kode tampak rapi tetapi salah | lint, sintesis, dua simulator | timing dan fisik belum diperiksa |
| Prediksi tidak independen | LEMBAR_PREDIKSI kosong untuk Davina | nilai independen baru ada setelah Davina mengisi |

**Kesalahan AI yang ditemukan dan diperbaiki selama pengerjaan**

1. Injeksi kode ilegal di testbench menimpa transisi sah; ditemukan Verilator, bukan Icarus.
2. `operand_b_is_imm_o` semula 0 untuk OP-IMM ilegal; kontrak buku menetapkan 1.
3. Satu kolom di notebook Bab 6 membandingkan nilai dengan dirinya sendiri, jadi selalu PASS; kolom dihapus.
4. Nomor requirement SUB ke ADD semula ditulis 012; yang benar 011.

**Keputusan manusia yang masih diperlukan:** persetujuan ADR, prediksi, confidence check, dan commit.
