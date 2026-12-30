#!/bin/bash
# Cài một lần trên Mac chip Apple. Chạy lại không sao.
set -e
H="$HOME/.tour-ad-video"
command -v brew >/dev/null || { echo "Cài Homebrew trước: https://brew.sh"; exit 1; }
for p in ffmpeg node python@3.10; do brew list $p >/dev/null 2>&1 || brew install $p; done
[ -x "$H/asr/bin/python" ] || "$(brew --prefix python@3.10)/bin/python3.10" -m venv "$H/asr"
"$H/asr/bin/pip" install -q "mlx-whisper==0.4.3" soundfile numpy pillow
npx --yes hyperframes@0.9.18 --version >/dev/null
echo "Xong. Kiểm tra: bash $(dirname "$0")/doctor.sh"
