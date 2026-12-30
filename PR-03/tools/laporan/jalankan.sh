#!/usr/bin/env bash
# Membuat ulang final/LAPORAN_HARI1.docx. Jalankan di container dari akar PR-03, setelah tools/uji_semua.sh.
# Daftar isi dan PDF diperbarui di Windows dengan tools/laporan/word.ps1 (butuh Microsoft Word).
set -e
bash tools/laporan/vcd.sh > build/lap_vcd.log
python3 tools/laporan/coverage.py > build/lap_coverage.log
python3 tools/laporan/gtkwave.py | tee build/lap_gtkwave.log
! grep -qE "TIDAK STABIL|GALAT" build/lap_gtkwave.log
python3 tools/laporan/buat.py
