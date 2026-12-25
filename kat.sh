#!/bin/sh
# kat.sh <1-14|sinema|final> [sn] : seferi test oyuncusuyla oynar ya da sinematigi kaydeder
cd "$(dirname "$0")"; case $1 in sinema|final) A="--$1";; *) A="--kat $1";; esac; L=blender/kontrol/kat_$1.log; ./sinirla.sh ${2:-240} godot --path oyun -- $A $3 > $L 2>&1; echo "== $1 cikis=$?"; grep -E 'ERROR|YOK|crash|signal' $L | cut -c1-220 | sort | uniq -c | sort -rn | head -10; grep -E '^SURE_|NAV |SIPER A' $L | tr '\n' ' ' | cut -c1-400; echo; grep -E '^SEFER|^AKIS|^SINEMA|dusman ' $L | sed -E 's/\.([0-9])[0-9]+/.\1/g' | cut -c1-260
