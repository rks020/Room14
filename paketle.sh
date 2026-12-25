#!/bin/sh
# paketle.sh : surum kitapligini derler, "Kat 14.app" uretir ve imzasini denetler
cd "$(dirname "$0")"; scons platform=macos arch=arm64 target=template_release api_version=4.8 -j7 2>&1 | grep -E 'error|done building'
./sinirla.sh 110 godot --headless --path oyun --export-release macOS "../Kat 14.app" > blender/kontrol/paket.log 2>&1; echo "paket=$?"; grep ERROR blender/kontrol/paket.log | head -5; R="Kat 14.app/Contents/Resources/Lisanslar"; mkdir -p "$R" && cp LISANSLAR.txt lisans/*.txt "$R/" && codesign --force --sign - --preserve-metadata=entitlements,flags,runtime,identifier "Kat 14.app" 2>&1 | grep -v replacing # lisans metinleri uygulamayla dagitilir
codesign --verify --deep --strict "Kat 14.app" && echo imza-tamam
