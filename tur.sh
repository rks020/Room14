#!/bin/sh
# tur.sh kat... : odalarin goruntusu (her odadan iki bakis)
cd "$(dirname "$0")"; for k in "$@"; do ./sinirla.sh 60 godot --path oyun --fixed-fps 60 --disable-vsync -- --kat $k --tur > blender/kontrol/tur$k.log 2>&1; grep -hE "TUR BITTI|ESYA YOK|MALZEME YOK|signal" blender/kontrol/tur$k.log | sort | uniq -c; done
