#!/bin/sh
# mod.sh silah|parca|hareket [sn] : sabit 60 fps goruntu testi
cd "$(dirname "$0")"; ./sinirla.sh ${2:-80} godot --path oyun --fixed-fps 60 --disable-vsync -- --$1 > blender/kontrol/$1.log 2>&1; echo "cikis=$?"; grep -E 'ERROR|SCRIPT|YOK|EKSIK|BITTI|YARA|KIRIK|KARIN|DONUS|BOMBA|DENGE|YENISILAH|KAYMA|ISABET|POMPA|KOPTU|PARCALANMA|HAREKET|BOS|error|at:' blender/kontrol/$1.log | cut -c1-200 | uniq -c | head -${3:-40}
