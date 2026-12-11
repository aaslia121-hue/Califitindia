#!/usr/bin/env bash
# Installs everything the Califit reel tools need. Safe to run more than once.
# Run from the folder that contains this kit (it uses ./fonts).
set -e
KIT="$(cd "$(dirname "$0")" && pwd)"
if ! command -v ffmpeg >/dev/null; then
  (apt-get update -y && apt-get install -y ffmpeg fontconfig) || brew install ffmpeg
fi
python3 -m pip install --quiet faster-whisper pillow numpy requests
mkdir -p ~/.fonts
cp "$KIT"/fonts/* ~/.fonts/
fc-cache -f >/dev/null 2>&1 || true
echo "Califit reel kit ready. Tools: $KIT/tools"
