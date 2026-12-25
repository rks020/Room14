#!/bin/sh
# silah.sh : silah kareleri testi (sabit 60 fps), sonra kare birlesimleri
cd "$(dirname "$0")"; ./sinirla.sh ${1:-80} godot --path oyun --fixed-fps 60 --disable-vsync -- --silah > blender/kontrol/silah.log 2>&1; echo "cikis=$?"
grep -E 'ERROR|YOK|EKSIK|BITTI|EL MODEL|error' blender/kontrol/silah.log | cut -c1-220 | sort | uniq -c | sort -rn | head -14
