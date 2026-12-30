# contact sheet with 28 frames, sound levels. bash check30.sh preview.mp4 sheet.jpg
ffmpeg -v error -y -i $1 -vf "fps=1/1.12,scale=640:-1,tile=4x7:padding=4" -frames:v 1 $2
ffmpeg -hide_banner -i $1 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E 'I:|Peak:'
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of compact $1
