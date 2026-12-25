#!/bin/sh
# kur.sh : hata ayiklama surumunu derler, silah karelerini uretir ve birlestirir
cd "$(dirname "$0")"; scons platform=macos arch=arm64 target=template_debug api_version=4.8 -j7 2>&1 | grep -E 'error' && exit 1; ./silah.sh 75
Y=blender/kontrol/yeni; ./kare.sh $Y/v1.png sil_tf_kalca sil_tf_ates1 sil_tf_ates3 sil_tf_duman sil_tf_nisan sil_tf_nates1 & ./kare.sh $Y/v2.png sil_tb_kalca sil_tb_ates1 sil_tb_nisan sil_tb_dol2 sil_tb_dol3 sil_tf_dip2 & ./kare.sh $Y/v3.png sil_tf_dol1 sil_tf_dol2 sil_tf_dol4 sil_tf_bos2 sil_tf_bos3 sil_tf_cek & wait
