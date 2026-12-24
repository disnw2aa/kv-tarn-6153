#!/usr/bin/env python3
"""Insert the 2 s disclaimer card into a finished video.
usage: add_disclaimer.py video.mp4 out.mp4 --lines lines.json   (picks the sentence start nearest 45 s)
       add_disclaimer.py video.mp4 out.mp4 --at SECONDS       (by hand; use a sentence start)
The card stays at about 45 s and is not tied to the welcome / subscribe line.
The voice pauses for the card; everything after it moves 2 s later."""
import argparse, json, os, subprocess
ap=argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('out'); g=ap.add_mutually_exclusive_group(required=True); g.add_argument('--at',type=float); g.add_argument('--lines')
a=ap.parse_args()
if a.lines: a.at=min((l['t0'] for l in json.load(open(a.lines))['lines'][1:]),key=lambda t:abs(t-45))
card=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','disclaimer','disclaimer.mp4')
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',a.video]))
t=round(a.at*24)/24
if not 0<t<dur: raise SystemExit('--at must be inside the video (0 to %.2f s)'%dur)
V='fps=24,scale=1920:1080,setsar=1,format=yuv420p'; A='aresample=48000,aformat=channel_layouts=stereo'
f=(f'[0:v]{V},split[v0][v2];[0:a]{A},asplit[a0][a2];'
   f'[v0]trim=0:{t},setpts=PTS-STARTPTS[x0];[a0]atrim=0:{t},asetpts=PTS-STARTPTS[y0];'
   f'[1:v]{V}[x1];[1:a]{A},atrim=0:2,apad=whole_dur=2[y1];'
   f'[v2]trim=start={t},setpts=PTS-STARTPTS[x2];[a2]atrim=start={t},asetpts=PTS-STARTPTS[y2];'
   '[x0][y0][x1][y1][x2][y2]concat=n=3:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',a.video,'-i',card,'-filter_complex',f,'-map','[v]','-map','[a]',
    '-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k','-movflags','+faststart',a.out],check=True)
print(a.out,'disclaimer at %.2f s; later timestamps move +2 s'%t)
