#!/bin/sh
# hepsi.sh kat... : katlari sirayla bota oynatir, ozet basar (pencereli testler ayni anda calistirilmaz)
cd "$(dirname "$0")"; for k in "$@"; do ./kat.sh $k 270 > blender/kontrol/ozet_$k.txt; awk '/^SEFER sn/{for(i=1;i<=NF;i++) if($i=="fps"&&$(i+1)!="inf"){f=$(i+1);n++;t+=f;if(n>1&&(m==""||f<m))m=f} son=$0} END{printf "fps ort %.0f en az %.0f\n",t/n,m}' blender/kontrol/ozet_$k.txt; grep -E "BITTI|TAKILDI|dusman |AKIS|KOPUK|signal|SCRIPT" blender/kontrol/ozet_$k.txt | head -6; done
