#!/usr/bin/env bash
# Membuat ulang final/LAPORAN_HARI1.docx, HARI2 dengan argumen 2, atau HARI3 dengan argumen 3. Jalankan di container dari akar PR-03, setelah tools/uji_semua.sh.
# Daftar isi dan PDF diperbarui di Windows dengan tools/laporan/word.ps1 (butuh Microsoft Word).
set -e; hari=${1:-1}
[ $hari = 3 ] || bash tools/laporan/vcd.sh > build/lap_vcd.log
[ $hari != 1 ] || python3 tools/laporan/coverage.py > build/lap_coverage.log
python3 tools/laporan/gtkwave.py $([ $hari = 2 ] && echo 07_reset 07_pc 08_datapath 09_program 09_deferred 10_program 10_misaligned; [ $hari = 3 ] && echo 11_program 11_berhenti 13_fase 13_store 14_golden 14_store) | tee build/lap_gtkwave.log
! grep -qE "TIDAK STABIL|GALAT" build/lap_gtkwave.log
python3 tools/laporan/buat.py $hari
