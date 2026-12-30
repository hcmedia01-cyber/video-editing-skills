#!/bin/bash
# Cài một lần: ffmpeg, Node, HyperFrames.
set -e
command -v ffmpeg >/dev/null && command -v npx >/dev/null || {
  command -v brew >/dev/null || { echo "Cài Homebrew (https://brew.sh), hoặc tự cài ffmpeg và Node.js 20+"; exit 1; }
  brew install ffmpeg node; }
npx --yes hyperframes@0.9.18 --version >/dev/null
echo "Xong. Kiểm tra: bash $(dirname "$0")/doctor.sh"
