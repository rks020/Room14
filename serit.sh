#!/bin/sh
# serit.sh cikti.png sutun genislik kare... : kareleri izgaraya dizer
U="$HOME/Library/Application Support/Godot/app_userdata/Kat 14"; o=$1; s=$2; g=$3; shift 3; T=$(mktemp -d); i=0; for k in "$@"; do ln -s "$U/$k.png" "$T/$(printf %03d $i).png"; i=$((i+1)); done
ffmpeg -v error -y -framerate 1 -i "$T/%03d.png" -vf "scale=$g:-1,tile=${s}x$(((i+s-1)/s))" -frames:v 1 "$o"; rm -r "$T"
