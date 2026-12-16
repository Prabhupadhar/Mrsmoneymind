#!/bin/sh
# mux6.sh <id>: ffmpeg 6 fallback for mux.sh: two-pass loudnorm to -14 LUFS / TP -1.5, AAC, CRF 24
set -e; cd "$1"
J=$(ffmpeg -hide_banner -i out/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
AF="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,alimiter=limit=0.84:level=false"
ffmpeg -v error -y -i render/video.mp4 -i out/mix.wav -map 0:v -map 1:a -af "$AF" -ar 48000 -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest -movflags +faststart "$1.mp4"
ffmpeg -hide_banner -i "$1.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' '
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$1.mp4"
