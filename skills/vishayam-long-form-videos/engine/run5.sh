#!/bin/bash
cd /home/claude/work
python3 plan.py seg 0 100 seg2/s0.mp4; python3 plan.py seg 100 200 seg2/s1.mp4; python3 plan.py seg 200 300 seg2/s2.mp4
cd seg2; printf "file s0.mp4\nfile s1.mp4\nfile s2.mp4\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i ../final_audio.wav -map 0:v -map 1:a -t 300 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 160k ../vishayam_first_5min_v2.mp4
echo FIN > fin.txt
