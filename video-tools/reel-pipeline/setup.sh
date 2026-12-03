#!/bin/sh
# One-time setup in a fresh session. Run: sh video-tools/reel-pipeline/setup.sh
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/.fonts && cp "$HERE"/fonts/*.otf ~/.fonts/ && fc-cache -f >/dev/null 2>&1
python3 -c "import faster_whisper" 2>/dev/null || pip install -q --break-system-packages faster-whisper
python3 -c "import PIL, numpy" 2>/dev/null || pip install -q --break-system-packages pillow numpy
which ffmpeg >/dev/null || echo "ffmpeg missing: apt-get install -y ffmpeg"
echo "reel-pipeline ready: $HERE"
