#!/usr/bin/env bash
# Cek kesiapan lingkungan PR-03 (Davina) untuk WBS Hari 1-4.
# Rangkaian uji di sini sengaja half adder, bukan AND gate, supaya latihan Bab 0 tetap dikerjakan sendiri.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$ROOT/evidence/00_lingkungan.txt"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
cd "$W" || exit 1
gagal=0
cek() { # cek "nama" perintah...
  local nama="$1"; shift
  if timeout 60 bash -c '"$@"' _ "$@" >"$W/out.log" 2>&1 </dev/null; then printf '[ OK  ] %s\n' "$nama"
  else printf '[GAGAL] %s\n' "$nama"; tail -n 8 "$W/out.log" | sed 's/^/          /'; gagal=$((gagal+1)); fi
}

cat > ha.sv <<'S'
module ha (input logic a_i, input logic b_i, output logic s_o, output logic c_o);
  assign s_o = a_i ^ b_i;
  assign c_o = a_i & b_i;
endmodule
S
sed 's/a_i ^ b_i/a_i | b_i/' ha.sv > ha_rusak.sv
cat > ha_tb.sv <<'S'
module ha_tb;
  logic a, b, s, c;
  ha dut (.a_i(a), .b_i(b), .s_o(s), .c_o(c));
  initial begin
    $dumpfile("ha.vcd"); $dumpvars(0, ha_tb);
    for (int i = 0; i < 4; i++) begin
      {a, b} = i[1:0]; #1;
      if ({c, s} !== 2'(a) + 2'(b)) $fatal(1, "FAIL a=%0b b=%0b c=%0b s=%0b", a, b, c, s);
    end
    $display("PASS"); $finish;
  end
endmodule
S
cat > isa_first.S <<'S'
  .text
  .globl _start
_start:
  addi x5, x0, 3
  addi x6, x0, 4
  add  x7, x5, x6
S
cat > test_model.py <<'S'
def as_signed(p, w):
    return p - (1 << w) if p >> (w - 1) & 1 else p
def test_signed():
    assert [as_signed(p, 4) for p in (0, 7, 8, 15)] == [0, 7, -8, -1]
S
cat > ha.sby <<'S'
[options]
mode bmc
depth 2
[engines]
smtbmc
[script]
read -formal ha_f.sv
prep -top ha_f
[files]
ha_f.sv
S
{ cat ha.sv; cat <<'S'
module ha_f (input logic a, input logic b);
  logic s, c;
  ha u (.a_i(a), .b_i(b), .s_o(s), .c_o(c));
  always_comb assert (!(s && c));
endmodule
S
} > ha_f.sv

sim()   { iverilog -g2012 -Wall -o "$1.out" "$1.sv" ha_tb.sv && vvp "$1.out" > "$1.log" 2>&1 && grep -qx PASS "$1.log"; }
rusak() { iverilog -g2012 -o r.out ha_rusak.sv ha_tb.sv || return 1; ! vvp r.out > r.log 2>&1 && grep -q 'FAIL a=1 b=1' r.log; }
isa()   { riscv64-unknown-elf-as -march=rv32i -mabi=ilp32 -o isa.o isa_first.S &&
          riscv64-unknown-elf-objdump -d -M no-aliases isa.o | tee isa.dis &&
          grep -q 00300293 isa.dis && grep -q 00400313 isa.dis && grep -q 006283b3 isa.dis; }
elf()   { riscv64-unknown-elf-gcc -march=rv32i -mabi=ilp32 -nostdlib -Wl,-N -Ttext=0x80000000 -o isa.elf isa_first.S; }
spk()   { elf && spike --isa=rv32i -l --instructions=12 isa.elf 2>&1 | tee spike.log | grep -E 'add +(t2|x7)'; }
fpga()  { yosys -q -p 'read_verilog -sv ha.sv; synth_ecp5 -top ha -json ha.json' &&
          nextpnr-ecp5 --25k --package CABGA256 --json ha.json --textcfg ha.cfg && ecppack ha.cfg ha.bit && test -s ha.bit; }

export -f sim rusak isa elf spk fpga
{
echo "== Lingkungan PR-03 / Davina | $(TZ=Asia/Jakarta date '+%Y-%m-%d %H:%M WIB')"
echo "-- Versi tool"
git --version; python3 --version; python3 -m pytest --version 2>&1 | head -1
iverilog -V 2>/dev/null | head -1; vvp -V 2>&1 | head -1
verilator --version; yosys -V; riscv64-unknown-elf-gcc --version | head -1
echo "jupyter-lab $(jupyter-lab --version 2>/dev/null)"
echo "-- Hari 1-4: dipakai sejak Bab 0"
cek "Python + pytest (model/oracle)"                 python3 -m pytest -q test_model.py
cek "Jupyter tersedia"                               jupyter-lab --version
cek "Icarus: desain benar menghasilkan PASS"         sim ha
cek "Icarus: desain rusak terdeteksi FAIL di a=1 b=1" rusak
cek "Waveform VCD terbentuk"                         test -s ha.vcd
cek "GTKWave tersedia"                               command -v gtkwave
cek "Verilator: lint bersih"                         verilator --lint-only -Wall ha.sv
cek "Yosys: sintesis"                                yosys -q -p 'read_verilog -sv ha.sv; synth -top ha; check -assert'
echo "-- Hari 1-3: ISA (Bab 6 dan seterusnya)"
cek "GNU RISC-V: 3 machine word sesuai harapan"      isa
cek "Spike: program RV32I berjalan sampai add x7"    spk
echo "-- Hari 3-4: formal dan FPGA"
cek "SymbiYosys: properti terbukti"                  sby -f ha.sby
cek "FPGA (contoh ECP5): sintesis sampai bitstream"  fpga
echo
if [ "$gagal" -eq 0 ]; then echo "HASIL: SIAP - semua cek lulus"; else echo "HASIL: BELUM SIAP - $gagal cek gagal"; fi
exit "$gagal"
} 2>&1 | tee "$LOG"
exit "${PIPESTATUS[0]}"
