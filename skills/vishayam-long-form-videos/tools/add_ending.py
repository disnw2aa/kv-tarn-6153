#!/usr/bin/env python3
"""Append the fixed 15 s "Thanks for watching" ending (with its own music) after the finished video.
   python tools/add_ending.py video.mp4 out.mp4
   python tools/add_ending.py video.mp4 out.mp4 --channel "New Name"    (new channel: name shown on the ending, no picture)
Always the last step, after music and mux. Plays even when the user said no background music."""
import os, sys, subprocess, tempfile
end = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'ending', 'thanks_for_watching.mp4')
channel = ''
if len(sys.argv) == 5 and sys.argv[3] == '--channel': channel = sys.argv[4].strip()
elif len(sys.argv) != 3: raise SystemExit(__doc__)


def name_png(text, path):
    # the channel name as a 1920x1080 transparent layer, under the music bars
    from PIL import Image, ImageDraw, ImageFont
    tamil = any('\u0b80' <= ch <= '\u0bff' for ch in text)
    pat = 'Noto Sans Tamil:bold' if tamil else 'Poppins:bold'
    font = subprocess.run(['fc-match', '-f', '%{file}', pat], capture_output=True, text=True, check=True).stdout
    size = 72
    while size > 30 and ImageFont.truetype(font, size).getlength(text.upper()) > 1600: size -= 4
    im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((960, 975), text.upper(), font=ImageFont.truetype(font, size), fill=(255, 255, 255, 255), anchor='mm')
    im.save(path)


v = 'scale=1920:1080,fps=24,format=yuv420p,setsar=1'
a = 'aresample=44100,aformat=channel_layouts=stereo'
extra, mix = [], f'[1:v]{v}[v1];'
tmp = tempfile.TemporaryDirectory()
if channel:
    name_png(channel, tmp.name + '/name.png')
    extra = ['-loop', '1', '-t', '15', '-i', tmp.name + '/name.png']
    mix = f'[2:v]format=rgba,fade=t=in:st=1:d=1:alpha=1[n];[1:v]{v}[e];[e][n]overlay=eof_action=pass,format=yuv420p[v1];'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-i', end, *extra, '-filter_complex',
                f'[0:v]{v}[v0];{mix}[0:a]{a}[a0];[1:a]{a}[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '192k', sys.argv[2]], check=True)
print('ending added:', sys.argv[2])
