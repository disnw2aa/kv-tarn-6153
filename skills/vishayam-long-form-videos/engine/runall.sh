#!/bin/bash
cd /home/claude/work
for i in $(seq 0 5); do
  a=$((i*120)); b=$(((i+1)*120)); [ $b -gt 715 ] && b=715
  python3 plan.py seg $a $b seg2/s$i.mp4 && echo done $i >> seg2/log.txt
done
echo ALL >> seg2/log.txt
