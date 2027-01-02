#!/usr/bin/env python3
"""Last step of every video, all in ONE compression: disclaimer card, fixed 15 s ending, same volume in every video.
   python tools/finish.py clean.mp4 out.mp4 --lines engine/lines.json              a video made in one go
   python tools/finish.py clean.mp4 out.mp4 --no-disclaimer                       section 1 (the first 2 minutes: the card comes later, at 2:30 to 2:40)
   python tools/finish.py clean.mp4 final.mp4 --lines engine/lines.json --ending --channel "Name"   full video
   --at SECONDS = place the disclaimer by hand (a sentence start)    --no-disclaimer = section 1, or if the user asks
   --channel "Name" = the channel picked for this video, written on the ending (needed with --ending)
The input is always the CLEAN render (never a file that already went through this tool). The disclaimer (1.5 s) goes just before
the welcome line, between 2:30 and 2:40 (user rule 2027-01-02); everything after it moves 1.5 s later. One fixed gain brings the video to -14 LUFS, so the balance of voice, music and effects does not change."""
import argparse, json, os, subprocess, tempfile
CARD, FROM, TO = 1.5, 150.0, 160.0                     # length of the card; the seconds between which card and welcome line start
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
TARGET, ENDING_LEVEL = -14.0, -16.0


def name_png(text, path):
    # the channel name as a 1920x1080 transparent layer, under the music bars
    from PIL import Image, ImageDraw, ImageFont
    tamil = any('\u0b80' <= ch <= '\u0bff' for ch in text)
    font = subprocess.run(['fc-match', '-f', '%{file}', 'Noto Sans Tamil:bold' if tamil else 'Poppins:bold'], capture_output=True, text=True, check=True).stdout
    size = 72
    while size > 30 and ImageFont.truetype(font, size).getlength(text.upper()) > 1600: size -= 4
    im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((960, 975), text.upper(), font=ImageFont.truetype(font, size), fill=(255, 255, 255, 255), anchor='mm')
    im.save(path)


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
    j = r.stderr
    if r.returncode or '{' not in j: raise SystemExit('the sound of ' + path + ' could not be measured')
    v = float(json.loads(j[j.rindex('{'):j.rindex('}') + 1])['input_i'])
    if v < -60: raise SystemExit(path + ' is silent: check the audio before finishing')
    return v


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('video'); ap.add_argument('out'); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--lines'); g.add_argument('--at', type=float); g.add_argument('--no-disclaimer', action='store_true')
    ap.add_argument('--ending', action='store_true'); ap.add_argument('--channel', default='')
    a = ap.parse_args()
    if a.ending and not a.channel.strip(): raise SystemExit('add --channel "Name": the channel picked for this video')
    if os.path.abspath(a.video) == os.path.abspath(a.out): raise SystemExit('give the output another name: the clean render must stay')
    info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:format_tags=comment', '-of', 'json', a.video]))['format']
    if 'finished' in info.get('tags', {}).get('comment', ''): raise SystemExit(a.video + ' is already finished: use the clean render')
    dur = float(info['duration']); at = a.at
    if a.lines:
        L = json.load(open(a.lines, encoding='utf-8'))['lines'][1:]
        hello = [l['t0'] for l in L if 'வணக்கம்' in str(l.get('text', '')) and l['t0'] > 10]
        at = hello[0] if hello else min((l['t0'] for l in L), key=lambda t: abs(t - (FROM + 5)))
    if at is not None and not FROM <= at <= TO - CARD: print(f'WARNING: the disclaimer would stand at {int(at // 60)}:{at % 60:04.1f}, the rule is 2:30 to 2:40 (card and welcome line): tell him')
    before = lufs(a.video); gain = TARGET - before
    V = 'fps=24,scale=1920:1080,setsar=1,format=yuv420p'; S = 'aresample=48000,aformat=channel_layouts=stereo'
    inp = ['-i', a.video]; f = [f'[0:v]{V}[mv]', f'[0:a]{S}[ma]']; parts = []; n = 1; tmp = tempfile.TemporaryDirectory()
    if at is not None:
        t = round(at * 24) / 24
        if not 0 < t < dur: raise SystemExit('the disclaimer time must be inside the video (0 to %.2f s)' % dur)
        inp += ['-i', os.path.join(A, 'disclaimer', 'disclaimer.mp4')]
        f += ['[mv]split[v0][v2]', '[ma]asplit[a0][a2]', f'[v0]trim=0:{t},setpts=PTS-STARTPTS[x0]', f'[a0]atrim=0:{t},asetpts=PTS-STARTPTS[y0]',
              f'[{n}:v]{V}[x1]', f'[{n}:a]{S},atrim=0:{CARD},apad=whole_dur={CARD}[y1]', f'[v2]trim=start={t},setpts=PTS-STARTPTS[x2]', f'[a2]atrim=start={t},asetpts=PTS-STARTPTS[y2]']
        parts += ['[x0][y0]', '[x1][y1]', '[x2][y2]']; n += 1
    else: parts.append('[mv][ma]')
    f.append(''.join(parts) + f'concat=n={len(parts)}:v=1:a=1[bv][ba0]')
    f.append(f'[ba0]volume={gain:.2f}dB[ba]')
    if a.ending:
        end = os.path.join(A, 'ending', 'thanks_for_watching.mp4'); inp += ['-i', end]; e = n; n += 1
        if a.channel:
            name_png(a.channel, tmp.name + '/name.png'); inp += ['-loop', '1', '-t', '15', '-i', tmp.name + '/name.png']
            f.append(f'[{n}:v]format=rgba,fade=t=in:st=1:d=1:alpha=1[nm];[{e}:v]{V}[ev0];[ev0][nm]overlay=eof_action=pass,format=yuv420p[ev]')
        else: f.append(f'[{e}:v]{V}[ev]')
        f.append(f'[{e}:a]{S},volume={ENDING_LEVEL - lufs(end):.2f}dB[ea]'); f.append('[bv][ba][ev][ea]concat=n=2:v=1:a=1[v][ac]')
    else: f.append('[bv]null[v];[ba]anull[ac]')
    f.append('[ac]alimiter=limit=0.89:attack=3:release=60:level=false[a]')
    part = a.out + '.part.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', ';'.join(f), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                    '-c:a', 'aac', '-b:a', '192k', '-metadata', 'comment=finished', '-movflags', '+faststart', part], check=True)
    os.replace(part, a.out)
    print(f'{a.out}: ' + (f'disclaimer at {t:.2f} s (later times +{CARD} s), ' if at is not None else 'no disclaimer, ') + ('15 s ending, ' if a.ending else 'no ending, ') + f'volume {before:.1f} -> {lufs(a.out):.1f} LUFS')


if __name__ == '__main__': main()
