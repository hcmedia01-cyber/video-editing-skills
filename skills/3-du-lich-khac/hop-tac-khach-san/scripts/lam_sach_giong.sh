#!/bin/bash
# Lấy tiếng người nói, lọc ù và nhiễu, kéo đều âm lượng.  bash lam_sach_giong.sh <job> <video người nói trong source/>
set -e
[ $# -eq 2 ] || { echo "Dùng: $0 <job> <tên video trong source/>"; exit 1; }
mkdir -p "$1/work"
ffmpeg -v error -y -i "$1/source/$2" -vn -af "highpass=f=90,afftdn=nr=12:nf=-35,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=3,dynaudnorm=f=250:g=9:p=0.9:m=8,acompressor=threshold=0.1:ratio=3:attack=8:release=160,alimiter=limit=0.9,loudnorm=I=-14.5:TP=-1.5:LRA=7" -ac 1 -ar 48000 "$1/work/giong.wav"
echo "$1/work/giong.wav"
