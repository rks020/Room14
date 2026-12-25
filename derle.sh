#!/bin/sh
# derle.sh : hata ayiklama surumu
cd "$(dirname "$0")"; scons platform=macos arch=arm64 target=template_debug api_version=4.8 -j7 2>&1 | grep -E 'error|warning: unused|done building' | head -${1:-30}
