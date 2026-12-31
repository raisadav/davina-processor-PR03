#!/bin/bash
# Regresi penuh. "cepat" melewati uji temporal Verilator (bagian terlama).
cd "$(dirname "$0")/.." || exit 1
gagal=0
langkah() { echo; echo "== $1"; shift; "$@" || { gagal=1; echo "** GAGAL: $*"; }; }
langkah "Silang assembler GNU" bash -c 'python3 CH06/model/silang_gnu.py | tail -1; exit ${PIPESTATUS[0]}'
langkah "Silang GNU dan Spike, Hari 2" python3 tools/isa_hari2.py
langkah "RTL, mutan, lint, sintesis" python3 tools/regresi.py
[ "$1" = cepat ] || langkah "Assertion temporal (Verilator)" python3 tools/regresi.py --sva
langkah "Waveform RTL yang benar" bash tools/gelombang_benar.sh
langkah "Model acuan Bab 0" python3 CH00/model/gate_model.py
langkah "Diagram logika" python3 tools/diagram.py
langkah "Tinjauan nilai X" bash tools/tinjauan_x.sh
langkah "Notebook" python3 tools/periksa_notebook.py
langkah "Ringkasan" python3 tools/ringkas.py
langkah "Matriks tugas asli" python3 tools/matriks.py
echo; [ $gagal = 0 ] && echo "HASIL: SEMUA LULUS" || echo "HASIL: ADA YANG GAGAL"
exit $gagal
