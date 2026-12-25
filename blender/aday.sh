#!/bin/sh
cd "$(dirname "$0")/.."; U="62977bb4 55e18a28 a8cdd6c2 b7c78c53 30d1b612 16a51fb9"
for u in $U; do echo $u; done | xargs -P 3 -I{} sh -c './sinirla.sh 110 blender -b --factory-startup -P blender/aday.py -- {} > blender/kontrol/yeni/{}.log 2>&1'
grep -hE '^(AKS|M )|Error' blender/kontrol/yeni/*.log; cd blender/kontrol/yeni; g=""; f=""; l=""; k=0
for u in $U; do for i in 0 1 2 3; do g="$g -i ${u}_$i.png"; f="$f[$k]scale=480:300[s$k];"; l="$l[s$k]"; k=$((k+1)); done; done
ffmpeg -v error -y $g -filter_complex "$f${l}xstack=inputs=24:grid=4x6" aday.png && echo ok
