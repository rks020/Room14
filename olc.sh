#!/bin/sh
# olc.sh sahne|test [saniye] : oyunu test modunda calistirir, ozet basar
cd "$(dirname "$0")"; L=blender/kontrol
./sinirla.sh ${2:-60} godot --path oyun -- --$1 $3 $4 > $L/$1.log 2>&1; echo "cikis=$?"
grep -E 'ERROR|YOK|EKSIK|SURE' $L/$1.log | cut -c1-200 | sort | uniq -c | sort -rn | head -12; grep -E '^TEST|TAKILDI|SIPER|BITTI' $L/$1.log | sed -E 's/\.([0-9]{1})[0-9]+/.\1/g'
