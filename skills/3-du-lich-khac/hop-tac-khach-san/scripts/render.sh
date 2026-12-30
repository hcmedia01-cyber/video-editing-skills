#!/bin/bash
# bash render.sh <job> draft|final [tên]   draft: 720p để duyệt; final: 1080p, chỉ chạy khi đã chốt
set -e
JOB="$(cd "$1" && pwd)"; MODE="${2:-draft}"; NAME="${3:-video}"; mkdir -p "$JOB/out"; cd "$JOB/hyperframes"
HF="npx --yes hyperframes@0.9.18 render --quiet"
if [ "$MODE" = final ]; then
  $HF --quality high --output "$JOB/out/$NAME-1080p.mp4"; echo "$JOB/out/$NAME-1080p.mp4"
else
  $HF --quality draft --output "$JOB/work/_nhap.mp4"
  ffmpeg -v error -y -i "$JOB/work/_nhap.mp4" -vf scale=720:1280 -c:v libx264 -crf 22 -preset fast -c:a aac -b:a 160k -movflags +faststart "$JOB/out/$NAME-nhap-720p.mp4"
  echo "$JOB/out/$NAME-nhap-720p.mp4"
fi
