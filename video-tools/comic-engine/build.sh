#!/bin/sh
# inside <reel>/animation: build.sh <voice file> <end seconds> <frames folder>. Makes ../final.mp4 and ../cover.jpg
E=$(cd "$(dirname "$0")" && pwd); F=$3
node $E/render.js cover ../cover.jpg && node $E/render.js cues $F.cues.json $2 && python3 $E/mix.py $1 $2 $F.cues.json $F.m4a && node $E/render.js video $F 0 $2 &&
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg -i $F.m4a -c:v libx264 -preset medium -crf 20 -maxrate 7000k -bufsize 14000k -pix_fmt yuv420p -c:a copy -movflags +faststart ../final.mp4 && ls -la ../final.mp4 && ffprobe -v error -show_entries stream=width,height,duration,codec_name -of csv=p=0 ../final.mp4
