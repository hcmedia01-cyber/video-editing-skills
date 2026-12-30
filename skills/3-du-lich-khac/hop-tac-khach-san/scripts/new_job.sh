#!/bin/bash
# Tạo job mới.  bash new_job.sh <job>
set -e
JOB="$1"; [ -n "$JOB" ] || { echo "Dùng: new_job.sh <job>"; exit 1; }
SK="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$JOB"/{source,music,work,out,hyperframes}
cp -Rn "$SK/assets/hyperframes/." "$JOB/hyperframes/" || true
[ -f "$JOB/kich-ban.json" ] || cp "$SK/examples/mau/kich-ban.json" "$JOB/"
echo "Job: $JOB. Chép video vào source/, nhạc vào music/bgm.mp3, logo đối tác vào hyperframes/assets/."
