#!/bin/sh
# usage: sh overlay.sh reel.mp4 intro.mov start_seconds out.mp4   -> lays the animation over the reel from start_seconds
ffmpeg -y -loglevel error -i "$1" -itsoffset "$3" -i "$2" -filter_complex "[1:v]format=yuva420p[o];[0:v][o]overlay=eof_action=pass:format=auto[v]" \
  -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 19 -c:a copy -movflags +faststart "$4"
