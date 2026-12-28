#!/bin/bash
set -e; s=$1; cd /home/claude/cut; node cut.js $s plan; node cut.js $s cover; python3 score.py $s; node cut.js $s go 0 1
ffmpeg -y -v error -i tmp/${s}_0.mp4 -i tmp/$s.wav -c:v libx264 -crf 22 -maxrate 6M -bufsize 12M -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/$s.mp4
echo "$s done $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 out/$s.mp4)"
