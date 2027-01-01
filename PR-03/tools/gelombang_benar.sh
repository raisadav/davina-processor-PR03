#!/bin/bash
# Waveform mentah (VCD) dari RTL yang BENAR untuk setiap latihan. Jalankan di container dari akar PR-03.
# Perintah simulasinya diambil dari log latihan itu sendiri, jadi berkas dan seed-nya sama.
# VCD di atas 200 kB disimpan sebagai .vcd.gz (gzip -n supaya hash-nya tetap).
cd "$(dirname "$0")/.." || exit 1
kerja=$(mktemp -d); gagal=0
satu() {
  log=$1; id=$(basename "$log" .log); bab=$(dirname "$log"); mkdir -p "$kerja/$id"
  k=$(grep -m1 -E '^\$ iverilog .*/bersih\.vvp ' "$log" | sed "s/^\\$ //; s#-o [^ ]*#-o $kerja/$id/b.vvp#")
  j=$(grep -m1 -E '^\$ vvp -n .*/bersih\.vvp' "$log" | sed "s/^\\$ //; s#-n [^ ]*#-n $kerja/$id/b.vvp#; s# +csv=[^ ]*##")
  eval "$k" > "$kerja/$id/k.txt" 2>&1; eval "$j +vcd=$kerja/$id/b.vcd" > "$kerja/$id/j.txt" 2>&1
  h=$(grep -m1 "^PASS" "$kerja/$id/j.txt") || { echo "GAGAL $id: $(tail -1 "$kerja/$id/j.txt")"; return 1; }
  sed -i '/^\$date/,/^\$end/d' "$kerja/$id/b.vcd"          # buang tanggal supaya hash bisa diulang
  rm -f "$bab/${id}_benar.vcd" "$bab/${id}_benar.vcd.gz"
  if [ "$(stat -c%s "$kerja/$id/b.vcd")" -gt 200000 ]; then gzip -9nc "$kerja/$id/b.vcd" > "$bab/${id}_benar.vcd.gz"; else cp "$kerja/$id/b.vcd" "$bab/${id}_benar.vcd"; fi
  echo "$h | $(stat -c%s "$kerja/$id/b.vcd") byte | $(cd "$bab"; ls ${id}_benar.*)"; rm -rf "$kerja/$id"
}
export -f satu; export kerja
ls ${POLA:-evidence/chapter*/*.log} | xargs grep -lE '^\$ iverilog .*/bersih\.vvp ' | xargs grep -lE '^\$ vvp -n .*/bersih\.vvp' | xargs -P 2 -I{} bash -c 'satu {}' | sort; [ "${PIPESTATUS[3]}" = 0 ] || gagal=1
exit $gagal
