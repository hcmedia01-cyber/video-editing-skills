#!/bin/bash
# Tạo job mới.  bash new_job.sh <job>
set -e
JOB="$1"; [ -n "$JOB" ] || { echo "Dùng: new_job.sh <job>"; exit 1; }
SK="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$JOB"/{source/khach-gui,source/raw,source/screen,voice/takes,work,out,hyperframes}
cp -Rn "$SK/assets/hyperframes/." "$JOB/hyperframes/" || true
[ -f "$JOB/plan.json" ] || cp "$SK/examples/mau/plan.json" "$JOB/"
[ -f "$JOB/voice/script.json" ] || cp "$SK/examples/mau/script.json" "$JOB/voice/"
echo "Job: $JOB. Chép cảnh khách gửi vào source/khach-gui/, nhạc vào hyperframes/assets/music.wav."
