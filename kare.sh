#!/bin/sh
# kare.sh cikti.png kare1 kare2 ... : 2 sutunlu kare birlesimi (6 kareye kadar)
U="$HOME/Library/Application Support/Godot/app_userdata/Kat 14"; o=$1; shift; n=$#; g=""; f=""; i=0; l=""
for k in "$@"; do set -- "$@"; g="$g|$U/$k.png"; f="$f[$i]scale=900:-1[s$i];"; l="$l[s$i]"; i=$((i+1)); done
IFS='|'; set --; for x in $g; do [ -n "$x" ] && set -- "$@" -i "$x"; done
p=""; j=0; while [ $j -lt $i ]; do y=0; r=$((j/2)); [ $r = 1 ] && y=h0; [ $r = 2 ] && y=h0+h0; c=0; [ $((j%2)) = 1 ] && c=w0; p="$p${p:+|}${c}_$y"; j=$((j+1)); done
ffmpeg -v error -y "$@" -filter_complex "$f${l}xstack=inputs=$i:layout=$p" "$o"
