cd /foss/designs
for i in CH00-AND RTL01-001 RTL01-002 LIB02 RTL02-002 RTL02-003 MP02-ROUTER NP3-GAMBAR31 RTL3-002 RTL3-003 RTL3-004 RTL3-005 RTL3-006 MP03-SEQUENCER RTL4-003 RTL4-005 RTL5-004 RTL5-005 RTL6-001 RTL6-002 RTL6-003 RTL6-004 RTL6-005 RTL7-001 RTL7-005 RTL8-004 MP09-PROGRAM MP10-PROGRAM; do
 l=$(ls evidence/chapter*/$i.log); c=$(grep -m1 -E '^\$ vvp -n build/.*/bersih.vvp' $l | sed 's/^\$ //')
 mkdir -p /tmp/gw/jaga; sed 's/ +csv=[^ ]*//' <<< "$c" > /tmp/gw/c; c=$(cat /tmp/gw/c)
 (eval "$c +vcd=/tmp/gw/$i.vcd" > /tmp/gw/$i.out 2>&1; true)
 echo "## $i $(grep -m1 PASS /tmp/gw/$i.out) $(stat -c%s /tmp/gw/$i.vcd 2>/dev/null)"
 awk '/\$scope/{d++} /\$upscope/{d--} /\$var/ && d==1 {printf "%s%s ", $5, ($6=="$end"?"":$6)} /enddefinitions/{exit}' /tmp/gw/$i.vcd; echo; done
