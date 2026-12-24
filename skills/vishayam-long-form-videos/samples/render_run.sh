#!/bin/bash
cd /home/claude/sx
export CHAR=M2
python3 plan.py info >/dev/null
python3 sfx.py > sfx.log 2>&1
python3 plan.py seg 0 61 seg/s0.mp4 &
python3 plan.py seg 61 121.4 seg/s1.mp4 &
wait
printf "file 'seg/s0.mp4'\nfile 'seg/s1.mp4'\n" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i final_audio.wav -t 121.4 -c:v copy -c:a aac -b:a 160k spacex_first_2min_m2.mp4
echo finished > done.flag
