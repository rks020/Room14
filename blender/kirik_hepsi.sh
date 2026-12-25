#!/bin/zsh
# tum kirilabilir esyalar (4'erli kosut)
cd "$(dirname $0)/.."; B=(/Applications/Blender*.app/Contents/MacOS/Blender(N)); G=objaverse/glb; P=polyhaven/model
f(){ "$B[1]" -b --python blender/kirik.py -- "$@" 2>&1 | grep -E '^(NESNE|BOYUT|PARCA|Error|.*Error:)' | cut -c1-330 }
T=("${(@f)$(cat <<L
vazo1 $P/ceramic_vase_01/ceramic_vase_01.gltf 0 26 6000 .62,.55,.47,.9
vazo2 $P/ceramic_vase_02/ceramic_vase_02.gltf 0 26 6000 .60,.52,.44,.9
vazo3 $P/ceramic_vase_03/ceramic_vase_03.gltf 0 24 6000 .60,.52,.44,.9
vazo4 $P/antique_ceramic_vase_01/antique_ceramic_vase_01.gltf 0 26 6000 .66,.60,.52,.9
bust $P/marble_bust_01/marble_bust_01.gltf 0 22 7000 .78,.76,.73,.8
saat $P/mantel_clock_01/mantel_clock_01.gltf 0 14 6000 .30,.18,.09,.8
duvarsaati $P/wall_clock/wall_clock.gltf 0 14 5000 .30,.30,.30,.7
masalambasi $P/desk_lamp_arm_01/desk_lamp_arm_01.gltf 0 8 5000 .20,.20,.20,.6
tablo $P/hanging_picture_frame_01/hanging_picture_frame_01.gltf 0 14 3000 .45,.33,.2,.9
tv $P/television_02/television_02.gltf 0 18 6000 .05,.05,.055,.7
cop $P/metal_trash_can/metal_trash_can.gltf .46 1 4000 .3,.3,.3,.6 haric=rust
sise0 $P/wine_bottles_01/wine_bottles_01.gltf 0 13 3000 .05,.09,.05,.1 sadece=bordeaux
sise1 $P/wine_bottles_01/wine_bottles_01.gltf 0 13 3000 .05,.09,.05,.1 sadece=burgundy
sise2 $P/wine_bottles_01/wine_bottles_01.gltf 0 13 3000 .05,.09,.05,.1 sadece=champagne
kitap0 $P/book_encyclopedia_set_01/book_encyclopedia_set_01.gltf 0 1 700 .8,.78,.7,.9 sadece=book01
kitap1 $P/book_encyclopedia_set_01/book_encyclopedia_set_01.gltf 0 1 700 .8,.78,.7,.9 sadece=book02
kitap2 $P/book_encyclopedia_set_01/book_encyclopedia_set_01.gltf 0 1 700 .8,.78,.7,.9 sadece=book03
kitap3 $P/book_encyclopedia_set_01/book_encyclopedia_set_01.gltf 0 1 700 .8,.78,.7,.9 sadece=book04
monitor $G/d8075575.glb .56 16 5000 .03,.03,.035,.7
pc $G/075ae00e.glb .40 12 6000 .10,.10,.11,.6
klavye $G/dd09a9f3.glb .44 7 5000 .03,.03,.03,.8
kupa $G/5f5ccee1.glb .125 11 2500 .80,.79,.76,.8
telefon $G/4176a01b.glb .24 8 4000 .55,.54,.5,.7
sebil $G/4b88c4c4.glb 1.25 14 5000 .08,.08,.09,.6
yazici $G/d55f6fca.glb 1.15 16 8000 .5,.5,.5,.6
L
)}")
n=0; for s in $T; do [[ -n $1 && $s != $1* ]] && continue; f ${=s} & (( ++n % 4 == 0 )) && wait; done; wait
