#!/bin/bash
# kare0..5 -> tek goruntu
U="$HOME/Library/Application Support/Godot/app_userdata/Kat 14"
ffmpeg -v error -y -i "$U/kare0.png" -i "$U/kare1.png" -i "$U/kare2.png" -i "$U/kare3.png" -i "$U/kare4.png" -i "$U/kare5.png" -filter_complex "[0]scale=960:-2[a];[1]scale=960:-2[b];[2]scale=960:-2[c];[3]scale=960:-2[d];[4]scale=960:-2[e];[5]scale=960:-2[f];[a][b]hstack[x];[c][d]hstack[y];[e][f]hstack[z];[x][y][z]vstack=3" "$1"
