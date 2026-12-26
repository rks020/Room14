#!/bin/zsh
# hepsi.sh [k1 k2 ...]: dekor modellerini maskeleriyle yeniden uretir
cd "$(dirname "$0")"; export PISIR=1; for q in ${@:-k1 k2 k3 k4 k4_o k5 k6 k10 k12 k13 k14 k15}; do /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P yap.py -- ${=q} 2>&1 | grep -E "^MOB|Error|Trace|File"; done; echo TAMAM
