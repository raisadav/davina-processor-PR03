#!/bin/bash
cd "$(dirname "$0")/.." && mkdir -p build
{ echo "TINJAUAN NILAI X, $(iverilog -V 2>/dev/null | head -1)"; echo
  iverilog -g2012 -s tinjauan_x -o build/tinjauan_x.vvp CH0[1-9]/rtl/*.sv CH10/rtl/*.sv tools/tinjauan_x.sv && vvp -n build/tinjauan_x.vvp | grep -v finish; } 2>&1 | grep -v ": sorry:\|vvp.tgt sorry" | tee evidence/TINJAUAN_X.log
grep -q "counter tanpa reset" evidence/TINJAUAN_X.log
