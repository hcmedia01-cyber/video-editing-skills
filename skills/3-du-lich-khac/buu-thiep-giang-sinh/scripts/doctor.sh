#!/bin/bash
# Kiểm tra đủ công cụ.
ok=1
chk(){ if eval "$2" >/dev/null 2>&1; then echo "OK   $1"; else echo "LỖI $1"; ok=0; fi; }
chk "ffmpeg" "ffmpeg -version"
chk "python3" "python3 --version"
chk "node/npx" "npx --version"
chk "HyperFrames" "npx --yes hyperframes@0.9.18 --version"
[ $ok = 1 ] && echo "Đủ công cụ." || { echo "Chạy lại setup.sh cho các mục LỖI."; exit 1; }
