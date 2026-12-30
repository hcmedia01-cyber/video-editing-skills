#!/bin/bash
# Kiểm tra đủ công cụ.
H="$HOME/.tour-ad-video"; ok=1
chk(){ if eval "$2" >/dev/null 2>&1; then echo "OK   $1"; else echo "LỖI $1"; ok=0; fi; }
chk "ffmpeg" "ffmpeg -version"
chk "node/npx" "npx --version"
chk "mlx-whisper (chép lời)" "$H/asr/bin/python -c 'import mlx_whisper'"
chk "Pillow (đo chữ)" "$H/asr/bin/python -c 'import PIL'"
chk "HyperFrames" "npx --yes hyperframes@0.9.18 --version"
[ $ok = 1 ] && echo "Đủ công cụ." || { echo "Chạy lại setup.sh cho các mục LỖI."; exit 1; }
