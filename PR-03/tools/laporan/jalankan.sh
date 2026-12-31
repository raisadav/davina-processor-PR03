#!/usr/bin/env bash
# Membuat ulang final/LAPORAN_HARI1.docx, atau HARI2 dengan argumen 2. Jalankan di container dari akar PR-03, setelah tools/uji_semua.sh.
# Daftar isi dan PDF diperbarui di Windows dengan tools/laporan/word.ps1 (butuh Microsoft Word).
set -e; hari=${1:-1}
bash tools/laporan/vcd.sh > build/lap_vcd.log
[ $hari = 2 ] || python3 tools/laporan/coverage.py > build/lap_coverage.log
python3 tools/laporan/gtkwave.py $([ $hari = 2 ] && echo 07_reset 07_pc 08_datapath 09_program 09_deferred 10_program 10_misaligned) | tee build/lap_gtkwave.log
! grep -qE "TIDAK STABIL|GALAT" build/lap_gtkwave.log
python3 tools/laporan/buat.py $hari
