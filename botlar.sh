#!/bin/zsh
# botlar.sh kat... : bot katlari penceresiz oynar (4'erli kosut, sabit 60 kare)
cd "$(dirname "$0")"; n=0; for k in "$@"; do ./sinirla.sh 130 godot --headless --path oyun --fixed-fps 60 -- --kat $k --hizli > blender/kontrol/bot$k.log 2>&1 & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait
for k in "$@"; do echo "== $k $(grep -cE 'signal|SCRIPT ERROR' blender/kontrol/bot$k.log) cokme; $(grep -E '^SEFER' blender/kontrol/bot$k.log | tail -1 | sed -E 's/\.([0-9])[0-9]+/.\1/g' | cut -c1-190)"; done
