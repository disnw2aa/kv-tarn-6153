#!/usr/bin/env python3
"""Background music for Vishayam Enna videos (user-approved rules, 2026-12-21).

  python tools/music.py mix plan.json voice_in.wav out.wav VIDEO_NAME   add music under the voice
  python tools/music.py list                                             show the library
  python tools/music.py check                                            is the music library there? (exit code 1 = no)
  python tools/music.py save                                             upload new tracks and the record of use to GitHub
  python tools/music.py make MOOD SECONDS out.wav [variant]    compose one track

plan.json = [[start_sec, end_sec, "mood"], ...]  (optional 4th item = pace: "slow", "medium" or "fast")
Rules enforced: nothing before 10 s, each block at least 15 s, total at most 30% of the video (only at key moments),
music level 20% of the voice (RMS). The 15 s ending is separate (tools/add_ending.py).
Moods (16): opening_punchy tense_danger curious_mystery calm_explain money_playful sad_emotional success_bright big_reveal suspense_countdown epic_inspiring village_nature tech_future history_royal action_chase comedy_funny festive_celebration
NO REPEATS (user rule): inside one video no track and no tune is used twice, and tracks of the previous video are
skipped. The library (music/tracks/ in the GitHub repo, see github_repo.py) is checked first for the same mood and pace; only when nothing fits
is a new track composed, and it is added to the library. A new TUNE comes from a composer file in music/composers/.
`mix` works on a copy: PROJECT/vishayam-music (or $MUSIC_DIR). Run it from the project
folder or its engine folder, so both sections of a video share one copy.
VIDEO_NAME: one short name per video, with #1 for the first 2 minutes and #2 for the rest (solar#1, solar#2).
Needs fluidsynth + fluid-soundfont-gm to compose new tracks."""
import sys, os, glob, json, random, subprocess, tempfile, shutil
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
SR = 44100
LEVEL, MIN_LEN, MAX_SHARE, NO_MUSIC_BEFORE = 0.20, 15.0, 0.30, 10.0


SWAPS = {0: 4, 24: 25, 25: 24, 45: 12, 12: 11, 73: 68, 48: 49, 49: 48, 32: 33, 33: 32, 60: 61, 11: 9}


def song(path, L, bpm, progs, fn, rv, variant=0):
    """compose with sampled instruments; variant changes key and tempo so a mood never sounds identical twice"""
    import mido
    random.seed(7 + variant)
    key = (0, 2, -2, 3, -3, 1, -1)[variant % 7]
    if variant % 2:   # another instrument palette
        progs = {ch: (p if ch == 9 else SWAPS.get(p, p), vol, pan) for ch, (p, vol, pan) in progs.items()}
    bpm = bpm * (1, 1.05, .95)[variant % 3]
    ev = []; b = 60 / bpm
    def N(ch, n, beat, dur, v):
        t = beat * b + random.uniform(-.008, .008)
        if t >= L - 2.2: return
        if ch != 9: n += key
        v = max(1, min(127, v + random.randint(-5, 5)))
        ev.append((max(0, t), 1, 'note_on', ch, n, v)); ev.append((min(t + dur * b, L - .8), 0, 'note_off', ch, n, 0))
    def C(ch, beat, val, cc=11): ev.append((max(0, beat * b), 0, 'control_change', ch, cc, max(0, min(127, int(val)))))
    for ch, (p, vol, pan) in progs.items():
        ev.append((0, -1, 'program_change', ch, p, 0))
        for cc, x in ((7, vol), (10, pan), (91, 60)): ev.append((0, -1, 'control_change', ch, cc, x))
    end = fn(N, C, (L - 2.2) / b)
    for ch, n, v in end:
        if ch != 9: n += key
        ev.append((L - 2.2, 1, 'note_on', ch, n, v)); ev.append((L - .5, 0, 'note_off', ch, n, 0))
    ev.sort(key=lambda e: (e[0], e[1]))
    m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=500000)); last = 0
    for t, _, typ, ch, a, v in ev:
        tick = int(t * 960); d = tick - last; last = tick
        if typ == 'program_change': tr.append(mido.Message(typ, channel=ch, program=a, time=d))
        elif typ == 'control_change': tr.append(mido.Message(typ, channel=ch, control=a, value=v, time=d))
        else: tr.append(mido.Message(typ, channel=ch, note=a, velocity=v, time=d))
    tr.append(mido.MetaMessage('end_of_track', time=960))
    with tempfile.TemporaryDirectory() as td:
        m.save(td + '/x.mid')
        subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.6', '-r', str(SR), '-o', f'synth.reverb.room-size={rv}', '-o', 'synth.reverb.level=0.6',
                        '-o', 'synth.reverb.damp=0.3', '-F', td + '/x.wav', SF, td + '/x.mid'], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', td + '/x.wav', '-t', str(L), '-af',
                        f'highpass=f=35,afade=t=out:st={L - 1.2}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), path], check=True)


def chords(total,prog,per=4):
    for i in range(int(total//per)+1): yield i,i*per,prog[i%len(prog)]
def swell(C,ch,s,per,lo,hi):
    for k in range(17): C(ch,s+per*k/16,lo+(hi-lo)*(1-abs(k/16-.6)/.6))
def strings(N,C,ch,s,ns,per,v,lo=60,hi=110):
    swell(C,ch,s,per,lo,hi)
    for n in ns: N(ch,n,s,per,v)
def mel(N,ch,notes,off=0,v=80):
    for beat,n,d in notes: N(ch,n,beat+off,d,v+(10 if beat%4==0 else 0))
Am,F,Cc,G=[57,60,64],[53,57,60],[55,60,64],[55,59,62]
def punchy(N,C,T):
    for i,s,c in chords(T,[Am,F,Cc,G]):
        for k in range(8): N(1,c[0]+(12 if k%2 else 0),s+k/2,.3,100 if k%2==0 else 70)
        N(2,c[0]-24,s,1.4,110);N(2,c[0]-24,s+1.5,.5,95);N(2,c[0]-24,s+2,1.8,105)
        strings(N,C,3,s,[n+12 for n in c],4,70,80,127)
        for k in range(4): N(9,36,s+k,.2,115)
        N(9,38,s+1,.2,105);N(9,38,s+3,.2,110)
        for k in range(8): N(9,42,s+k/2,.1,60)
        if i%2==0: N(9,49,s,2,80)
        for x in (0,.75,1.5): N(4,c[2]+12,s+x,.5,100)
    return [(3,57,100),(3,69,95),(2,33,115),(9,36,120),(9,49,100)]
def tense(N,C,T):
    for i,s,c in chords(T,[[45,52,60],[45,53,60],[44,52,59],[45,52,60]]):
        strings(N,C,0,s,c,4,60,45,120)
        for k in range(8): N(1,c[0]-12 if k%4 else c[0],s+k/2,.3,50+i*8)
        N(2,33,s,.5,85+i*5);N(2,33,s+.75,.5,60)
        N(3,[76,77,75,76][i%4],s+2,2,55)
    return [(0,45,80),(0,57,70),(2,33,110)]
def curious(N,C,T):
    for i,s,c in chords(T,[[50,53,57],[48,52,55],[46,50,53],[49,52,57]]):
        for x,k in ((0,0),(.5,2),(1,1),(2,0),(2.5,2),(3,1)): N(0,c[k]+12,s+x,.3,78)
        N(1,c[0]-12,s,1,70);N(1,c[2]-24,s+2,1,62)
        if i>0: mel(N,2,[(0,c[2]+12,.75),(.75,c[1]+24,.75),(1.5,c[0]+24,1.5)],s,62)
        for k in range(4): N(9,70,s+k+.5,.1,45)
    return [(0,62,75),(0,69,70),(2,86,60),(1,38,70)]
def calm(N,C,T):
    for i,s,c in chords(T,[[48,55,64,67],[45,52,60,64],[41,48,57,64],[43,50,59,62]]):
        for k,j in enumerate((0,1,2,3,2,1,2,1)): N(0,c[j]+(12 if j else 0),s+k/2,1,62 if k else 76)
        strings(N,C,1,s,c[1:],4,45,50,90)
        N(2,c[0]-12,s,3.5,62)
        mel(N,3,[[(0,76,2),(2,79,2)],[(0,76,1),(1,74,1),(2,72,2)],[(0,69,2),(2,72,2)],[(0,74,3)]][i%4],s,55)
    return [(0,48,65),(0,64,60),(0,72,62),(1,60,55),(2,36,65)]
def money(N,C,T):
    for i,s,c in chords(T,[Cc,F,Am,G]):
        for x in (.5,1.5,2.5,3.5):
            for n in c: N(0,n+12,s+x,.25,66)
        for x,n in ((0,c[0]-24),(1,c[0]-17),(2,c[0]-24),(3,c[0]-17)): N(1,n,s+x,.6,92)
        for x,j,o in ((0,0,12),(.67,1,12),(1,2,12),(2,0,24),(2.67,2,12),(3,1,12)): N(2,c[j]+o,s+x,.3,82)
        N(9,36,s,.2,90);N(9,36,s+2,.2,90);N(9,37,s+1,.2,80);N(9,37,s+3,.2,80)
        for k in range(8): N(9,70,s+k/2,.1,38 if k%2 else 55)
    return [(0,72,85),(0,76,80),(1,36,95),(2,84,90)]
def sad(N,C,T):
    for i,s,c in chords(T,[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]]):
        for k,j in enumerate((0,1,2,3)): N(0,c[j],s+k,2.5,48+(8 if k==0 else 0))
        strings(N,C,1,s,c[1:],4,42,35,105)
        N(2,c[0],s,4,52);C(2,s,70);C(2,s+2,110)
        mel(N,3,[[(0,76,1.5),(1.5,74,.5),(2,72,2)],[(0,72,1.5),(1.5,74,.5),(2,69,2)],[(0,79,2),(2,76,1),(3,74,1)],[(0,74,2),(2,71,2)]][i%4],s,58)
    return [(0,45,55),(0,57,45),(0,72,55),(1,64,50),(2,45,55)]
def bright(N,C,T):
    for i,s,c in chords(T,[Cc,G,Am,F]):
        for k,v in enumerate((90,60,75,60,85,60,75,65)):
            for n in c: N(0,n,s+k/2,.45,v-15)
        strings(N,C,1,s,[n+12 for n in c],4,58+i*6,75,125)
        for k in range(8): N(2,c[0]-24,s+k/2,.4,85)
        mel(N,3,[[(0,76,1),(1,79,1),(2,84,2)],[(0,83,1.5),(1.5,81,.5),(2,79,2)],[(0,81,1),(1,84,1),(2,88,2)],[(0,86,1.5),(1.5,84,.5),(2,81,2)]][i%4],s,72)
        for k in range(4): N(9,36,s+k,.2,95)
        N(9,39,s+1,.2,80);N(9,39,s+3,.2,85)
        for k in range(4): N(9,42,s+k+.5,.1,60)
    return [(0,60,90),(0,64,85),(0,67,85),(1,72,100),(1,76,95),(3,84,100),(9,49,100),(2,36,100)]
def reveal(N,C,T):
    drop=T*.55
    for i,s,c in chords(T,[[45,57,60],[41,57,60],[43,59,62],[44,59,64],[48,60,64,67],[41,60,65,69],[43,62,67,71]]):
        up=s>=drop-2
        strings(N,C,0,s,c[1:],4,55+i*9,55,127)
        N(1,c[0]-12,s,4,70+i*8)
        step=.5 if i<2 else .25
        if not up:
            for k in range(int(4/step)): N(2,c[0]+(12 if k%2 else 0),s+k*step,step*.8,45+i*12+k)
        else:
            for n in c[1:]: N(3,n+12,s,3.8,100)
            mel(N,4,[(0,c[1]+24,2),(2,c[2]+24,2)],s,90)
            for k in (0,1.5,2): N(9,36,s+k,.3,115)
            N(9,49,s,3,100)
        if i==int(drop//4):
            for k in range(16): N(5,36,s+k/4,.25,30+k*5)
    return [(0,60,110),(0,72,110),(1,36,115),(3,64,110),(3,67,110),(4,84,105),(5,36,120),(9,49,115),(9,36,120)]
def countdown(N,C,T):
    for i,s,c in chords(T,[[50,53,57],[50,54,57],[51,55,58],[49,52,57]]):
        for k in range(8): N(9,76 if k%2==0 else 77,s+k/2,.1,70+i*8)
        for k in range(4): N(0,38+i,s+k,.4,70+i*9);N(1,c[k%3]+12+i,s+k+.5,.25,60+i*7)
        strings(N,C,2,s,[c[2]+12+i],4,48,30,120)
    return [(3,50,90),(3,38,100),(9,49,90)]
def epic(N,C,T):
    for i,s,c in chords(T,[[50,57,62,65],[46,53,58,62],[53,57,60,65],[48,55,60,64]]):
        for k in range(8): N(0,c[0] if k%2==0 else c[1],s+k/2,.3,55+i*9)
        strings(N,C,1,s,c[1:],4,58+i*8,60,127)
        for n in c[1:]: N(2,n+12,s,4,35+i*10)
        mel(N,3,[[(0,74,2),(2,77,2)],[(0,77,1.5),(1.5,74,.5),(2,82,2)],[(0,81,3),(3,84,1)],[(0,79,2),(2,76,2)]][i%4],s,60+i*8)
        for x in (0,1.5,2,3,3.5): N(4,38,s+x,.4,60+i*12)
        N(5,c[0]-24,s,4,80)
    return [(1,62,100),(1,69,100),(2,74,100),(3,86,110),(4,38,120),(9,49,110),(9,36,120)]
def village(N,C,T):
    for i,s,c in chords(T,[[55,59,62],[55,59,62],[48,52,55],[50,54,57]]):
        for k,j in enumerate((0,2,1,2,0,2,1,2)): N(0,c[j],s+k/2,.6,70 if k%4==0 else 52)
        mel(N,1,[[(0,74,.5),(.5,76,.5),(1,79,1),(2,76,.5),(2.5,74,1.5)],[(0,71,.5),(.5,74,.5),(1,76,1),(2,74,2)],
                 [(0,76,.5),(.5,79,.5),(1,81,1),(2,79,.5),(2.5,76,1.5)],[(0,74,1),(1,71,1),(2,69,2)]][i%4],s,74)
        N(2,c[0]-12,s,1.8,66);N(2,c[0]-5,s+2,1.8,60)
        for k in (0,1.5,2,3): N(9,64 if k%2==0 else 63,s+k,.2,52)
        if i%2: N(3,86,s+2,.3,45);N(3,88,s+2.4,.3,40)
    return [(0,55,70),(0,67,65),(1,79,75),(2,43,70)]
def tech(N,C,T):
    for i,s,c in chords(T,[[57,60,64,71],[53,57,60,67],[60,64,67,74],[55,59,62,69]]):
        for k in range(16): N(0,c[(0,1,2,3)[k%4]]+(12 if k%8>=4 else 0),s+k/4,.2,75 if k%4==0 else 50)
        strings(N,C,1,s,c[:3],4,45,50,105)
        for k in range(8): N(2,c[0]-24,s+k/2,.3,92 if k%2 else 60)
        for k in range(4): N(9,36,s+k,.2,85)
        for k in range(16): N(9,42,s+k/4,.1,45 if k%4==2 else 25)
        if i>0: mel(N,3,[(0,c[3]+12,1.5),(1.5,c[2]+12,.5),(2,c[1]+12,2)],s,66)
    return [(0,81,70),(1,57,70),(1,64,70),(2,33,95),(9,49,70)]
def history(N,C,T):
    for i,s,c in chords(T,[[50,57,62,65],[48,55,60,64],[46,53,58,62],[45,52,57,61]]):
        for n in c[:3]: N(0,n,s,3.9,52)
        for k,j in enumerate((0,1,2,3)): N(1,c[j]+12,s+k*.25,1.5,62)
        mel(N,2,[[(0,74,1.5),(1.5,76,.5),(2,77,1),(3,74,1)],[(0,72,2),(2,76,2)],[(0,70,1.5),(1.5,72,.5),(2,74,2)],[(0,73,3),(3,76,1)]][i%4],s,68)
        N(3,c[0]-12,s,4,58);N(9,41,s,1,65);N(9,41,s+3.5,.5,45)
        if i%2==0: N(4,c[2]+12,s,4,50)
    return [(0,50,60),(0,57,55),(2,74,65),(3,38,65),(4,62,60)]
def chase(N,C,T):
    for i,s,c in chords(T,[[52,55,59],[52,55,59],[48,52,55],[47,51,54]]):
        for k in range(16): N(0,c[0]-12+(0,0,12,0,0,7,0,12)[k%8],s+k/4,.2,105 if k%4==0 else 68)
        strings(N,C,1,s,[c[0]+12],4,45,80,120)
        for k in range(16): N(2,c[(0,1,2,1)[k%4]]+12,s+k/4,.15,55+i*5)
        for x in (0,.75,2,2.5): N(9,36,s+x,.2,112)
        N(9,38,s+1,.2,105);N(9,38,s+3,.2,110);N(9,45,s+3.5,.2,95);N(9,43,s+3.75,.2,100)
        for k in range(8): N(9,42,s+k/2,.1,62)
        for x in (1.5,3.5): 
            for n in c: N(3,n+12,s+x,.3,95)
    return [(0,40,120),(3,64,110),(3,71,105),(9,36,120),(9,49,115)]
def comedy(N,C,T):
    for i,s,c in chords(T,[[48,52,55],[55,59,62],[55,59,65],[48,52,55]]):
        for k in range(4):
            N(0,c[0]-12 if k%2==0 else c[2]-24,s+k,.3,92)
            for n in c: N(1,n+12,s+k+.5,.18,58)
        mel(N,2,[[(0,72,.25),(.5,73,.25),(1,74,.25),(1.5,76,.5),(2.5,79,.25),(3,76,.5)],[(0,74,.25),(.5,71,.25),(1,67,1),(2.5,68,.25),(3,69,.5)],
                 [(0,71,.25),(.5,74,.25),(1,77,.5),(2,76,.25),(2.5,75,.25),(3,74,.5)],[(0,72,.5),(1,67,.25),(1.5,67,.25),(2,72,1)]][i%4],s,82)
        N(9,76,s+1.5,.1,70);N(9,77,s+3.5,.1,70)
        if i%2: N(3,c[0]+31,s+3.25,.2,75)
    return [(0,36,100),(1,60,75),(1,64,75),(2,84,95),(3,79,80)]
def festive(N,C,T):
    for i,s,c in chords(T,[[50,57,62],[50,57,62],[55,59,62],[57,61,64]]):
        N(0,38,s,4,55);N(0,45,s,4,50)
        mel(N,1,[[(0,74,.5),(.5,76,.5),(1,78,.5),(1.5,81,1),(2.5,78,.5),(3,76,1)],[(0,81,.75),(.75,83,.75),(1.5,81,.5),(2,78,1),(3,74,1)],
                 [(0,79,.5),(.5,81,.5),(1,83,1),(2,81,.5),(2.5,79,.5),(3,78,1)],[(0,76,.5),(.5,78,.5),(1,81,1),(2,76,1),(3,73,1)]][i%4],s,88)
        for k,n in enumerate((0,2,1,2,0,2,1,2)): N(2,c[n]+12,s+k/2,.6,55)
        for x,n,v in ((0,41,110),(.75,45,70),(1,47,80),(1.5,45,90),(2,41,105),(2.5,47,75),(3,45,95),(3.5,47,80)): N(3,n,s+x,.3,v)
        for k in range(8): N(9,70,s+k/2,.1,55)
        N(9,39,s+1,.2,70);N(9,39,s+3,.2,75);N(9,56,s,.2,40);N(9,56,s+2,.2,40)
    return [(1,74,95),(2,62,80),(2,69,80),(3,41,120),(9,49,100)]


TRACKS = {
    'opening_punchy': (116, {1:(45,115,54),2:(33,110,64),3:(48,100,70),4:(61,85,60),9:(0,100,64)}, punchy, .5),
    'tense_danger': (92, {0:(49,110,64),1:(42,105,50),2:(47,115,64),3:(0,90,80)}, tense, .85),
    'curious_mystery': (100, {0:(45,110,50),1:(32,100,64),2:(11,90,80),9:(0,70,64)}, curious, .6),
    'calm_explain': (80, {0:(0,105,60),1:(49,70,64),2:(32,75,64),3:(73,70,75)}, calm, .7),
    'money_playful': (108, {0:(24,100,45),1:(32,110,64),2:(12,105,80),9:(0,85,64)}, money, .4),
    'sad_emotional': (66, {0:(0,110,58),1:(49,80,64),2:(42,85,45),3:(40,85,75)}, sad, .9),
    'success_bright': (112, {0:(25,85,45),1:(48,95,64),2:(33,100,64),3:(0,115,70),9:(0,85,64)}, bright, .65),
    'big_reveal': (96, {0:(48,115,64),1:(43,100,64),2:(45,105,50),3:(61,100,70),4:(40,95,60),5:(47,120,64),9:(0,100,64)}, reveal, .85),
    'suspense_countdown': (100, {0:(47,115,64),1:(45,110,45),2:(49,85,75),3:(14,100,64),9:(0,95,64)}, countdown, .75),
    'epic_inspiring': (88, {0:(48,95,50),1:(49,90,64),2:(52,85,70),3:(60,105,60),4:(116,110,64),5:(43,95,64),9:(0,95,64)}, epic, .9),
    'village_nature': (96, {0:(24,100,50),1:(73,105,70),2:(32,85,64),3:(75,75,90),9:(0,80,64)}, village, .6),
    'tech_future': (112, {0:(81,62,50),1:(89,80,64),2:(38,90,64),3:(5,95,75),9:(0,80,64)}, tech, .55),
    'history_royal': (72, {0:(19,70,64),1:(46,100,45),2:(68,95,70),3:(43,90,64),4:(52,70,64),9:(0,90,64)}, history, .95),
    'action_chase': (138, {0:(34,105,64),1:(48,80,64),2:(45,90,45),3:(61,100,75),9:(0,100,64)}, chase, .45),
    'comedy_funny': (116, {0:(58,100,64),1:(45,100,50),2:(71,110,70),3:(9,85,80),9:(0,80,64)}, comedy, .45),
    'festive_celebration': (104, {0:(104,60,64),1:(111,85,64),2:(104,105,45),3:(116,100,70),9:(0,90,64)}, festive, .55),
}


def decode(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float)


def find_library():
    """the music folder of the GitHub repo, up to date"""
    sys.path.insert(0, HERE)
    import github_repo
    d = os.path.join(github_repo.get(), 'music')
    if not os.path.exists(os.path.join(d, 'tracks', 'library.json')): raise SystemExit('no music in ' + d)
    return d


def music_dir(copy=False):
    """the project's working copy if there is one, else the GitHub copy; copy=True makes the working copy first"""
    here = os.path.abspath(os.environ.get('PROJECT_DIR') or os.getcwd())
    if os.path.exists(os.path.join(here, 'plan.py')): here = os.path.dirname(here)
    work = os.environ.get('MUSIC_DIR') or os.path.join(here, 'vishayam-music')
    if os.path.exists(os.path.join(work, 'tracks', 'library.json')): return work
    lib = find_library()
    if not copy: return lib
    shutil.copytree(lib, work, ignore=shutil.ignore_patterns('__pycache__'))
    return work


def save_to_github():
    """add this project's new tracks, composers and record of use to the GitHub library; nothing there is ever removed"""
    work = music_dir()
    repo = find_library()
    if os.path.abspath(work) != repo:
        mine, lib = (json.load(open(os.path.join(d, 'tracks', 'library.json'))) for d in (work, repo))
        have = {e['file'] for e in lib['tracks']}
        for e in mine['tracks']:
            if e['file'] not in have:
                shutil.copy(os.path.join(work, 'tracks', e['file']), os.path.join(repo, 'tracks', e['file'])); lib['tracks'].append(e); print('new track:', e['file'])
            elif not os.path.exists(os.path.join(repo, 'tracks', e['file'])) or open(os.path.join(work, 'tracks', e['file']), 'rb').read() != open(os.path.join(repo, 'tracks', e['file']), 'rb').read():
                raise SystemExit(f'{e["file"]} on GitHub is a different track with the same name: rename the new one (file and library.json entry), then save again')
        for v in mine['videos']:
            if lib['used'].get(v) != mine['used'].get(v):
                lib['videos'] = [x for x in lib['videos'] if x != v] + [v]; lib['used'][v] = mine['used'][v]; print('record saved:', v)
        json.dump(lib, open(os.path.join(repo, 'tracks', 'library.json'), 'w'), indent=1)
        for f in os.listdir(os.path.join(work, 'composers')):
            dst = os.path.join(repo, 'composers', f)
            if f.endswith('.py') and not os.path.exists(dst): shutil.copy(os.path.join(work, 'composers', f), dst); print('new tune:', f)
    import github_repo
    print('uploaded to GitHub' if github_repo.push(['music'], 'Update music library') else 'nothing new to upload')


LIB = COMPOSERS = ''


def use(copy=False):
    global LIB, COMPOSERS
    d = music_dir(copy); LIB, COMPOSERS = os.path.join(d, 'tracks'), os.path.join(d, 'composers')
    return d


def pace_of(bpm):
    return 'slow' if bpm < 85 else 'fast' if bpm > 110 else 'medium'


def load_library():
    p = os.path.join(LIB, 'library.json')
    if os.path.exists(p):
        lib = json.load(open(p))
        missing = [e['file'] for e in lib['tracks'] if not os.path.exists(os.path.join(LIB, e['file']))]
        if missing:
            raise SystemExit(f'{len(missing)} music files are missing: restore them in tracks/ from the GitHub repo')
        return lib
    if not os.path.isdir(LIB):
        raise SystemExit('no tracks folder in the music library')
    tr = []
    for f in sorted(os.listdir(LIB)):
        mood = os.path.splitext(f)[0].split('_', 1)[-1]
        if f.endswith('.mp3') and mood in TRACKS:
            tr.append(dict(file=f, mood=mood, bpm=TRACKS[mood][0], tune='base:' + mood, variant=0))
    return dict(tracks=tr, videos=[], used={})


def save_library(lib):
    json.dump(lib, open(os.path.join(LIB, 'library.json'), 'w'), indent=1)


def new_composers(mood):
    """composer files composers/*.py for this mood: each defines MOOD, BPM, PROGS, RV and compose(N, C, T)"""
    out = []
    d = COMPOSERS
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith('.py') and not f.startswith('_'):
            ns = dict(globals()); exec(open(os.path.join(d, f)).read(), ns)
            if ns['MOOD'] == mood: out.append(('new:' + f[:-3], ns['BPM'], ns['PROGS'], ns['compose'], ns['RV']))
    return out


def compose(mood, secs, variant, comp):
    tune, bpm, progs, fn, rv = comp
    if not (shutil.which('fluidsynth') and os.path.exists(SF)):
        raise SystemExit('a new track is needed: install fluidsynth and fluid-soundfont-gm first (tracks are never repeated)')
    with tempfile.TemporaryDirectory() as td:
        song(td + '/t.wav', secs, bpm, progs, fn, rv, variant)
        return decode(td + '/t.wav')


def stretch(x, n):
    """cut to n samples; a shorter saved track is carried on from its own middle with a 1.5 s crossfade"""
    f = int(1.5 * SR); ramp = np.linspace(0, 1, f)[:, None]
    body = x[:-int(2.5 * SR)] if len(x) < n else x      # drop the ending chord before looping
    out = body.copy()
    while len(out) < n:
        nxt = x[int(2 * SR):].copy()
        out[-f:] = out[-f:] * (1 - ramp) + nxt[:f] * ramp
        out = np.concatenate([out, nxt[f:]])
    return out[:n].copy()


def pick(lib, mood, secs, pace, files, tunes, previous):
    """(samples, entry, 'library' or 'new'). files / tunes = already used in this video, previous = last video's files"""
    ok = [e for e in lib['tracks'] if e['mood'] == mood and (not pace or pace_of(e['bpm']) == pace)
          and e['file'] not in files and e['file'] not in previous and e['tune'] not in tunes]
    used_count = lambda e: sum(e['file'] in v for v in lib['used'].values())
    for e in sorted(ok, key=used_count):
        x = decode(os.path.join(LIB, e['file']))
        if len(x) >= MIN_LEN * SR:
            x = stretch(x, int(secs * SR)); f = min(SR, len(x) // 2)
            x[-f:] *= np.linspace(1, 0, f)[:, None]
            return x, e, 'library'
    if mood not in TRACKS: raise SystemExit(f'unknown mood {mood}; use one of {", ".join(TRACKS)}')
    bpm0, progs, fn, rv = TRACKS[mood]
    made = {e['tune'] for e in lib['tracks']}
    comps = new_composers(mood) + [('base:' + mood, bpm0, progs, fn, rv)]
    free = [c for c in comps if c[0] not in made and (not pace or pace_of(c[1]) == pace)]
    if not free:
        raise SystemExit(f'no unused tune for {mood} (pace {pace or "any"}): write a new composer file in ' + COMPOSERS + ' '
                         '(copy _template.py, new melody and chords), then run again')
    comp = free[0]
    variant = max([e['variant'] for e in lib['tracks'] if e['tune'] == comp[0]], default=-1) + 1
    x = compose(mood, secs, variant, comp)
    name = f'{mood}_{comp[0].split(":")[1]}_v{variant}.mp3'
    tempo = comp[1] * (1, 1.05, .95)[variant % 3]
    return x, dict(file=name, mood=mood, bpm=round(tempo), tune=comp[0], variant=variant), 'new'


def write_audio(x, path, extra=()):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', *extra, path],
                   input=x.astype(np.float32).tobytes(), check=True)


def check(plan, total):
    bad = []
    prev = 0
    for p in sorted(plan):
        a, b, mood = p[:3]
        if a < NO_MUSIC_BEFORE: bad.append(f'{a:.1f}s: no music in the first {NO_MUSIC_BEFORE:.0f} s')
        if b - a < MIN_LEN - 0.01: bad.append(f'{a:.1f}-{b:.1f}s: shorter than {MIN_LEN:.0f} s')
        if b > total + 0.05: bad.append(f'{a:.1f}-{b:.1f}s: runs past the video end')
        if a < prev - 0.01: bad.append(f'{a:.1f}s: overlaps the previous block')
        if mood not in TRACKS: bad.append(f'unknown mood {mood}')
        prev = b
    used = sum(p[1] - p[0] for p in plan)
    if used > MAX_SHARE * total + 0.05: bad.append(f'music is {used / total * 100:.0f}% of the video; maximum {MAX_SHARE * 100:.0f}%')
    return bad, used


def mix(plan_file, voice_file, out_file, video):
    work = use(copy=True)
    plan = json.load(open(plan_file)); v = decode(voice_file); total = len(v) / SR
    bad, used = check(plan, total)
    if bad: raise SystemExit('MUSIC PLAN REJECTED:\n  ' + '\n  '.join(bad))
    env = np.sqrt(np.convolve(v[:, 0] ** 2, np.ones(2205) / 2205, 'same'))
    if not (env > .02).any(): raise SystemExit('voice file is silent')
    vr = np.sqrt((v[env > .02] ** 2).mean())
    lib = load_library()
    base = lambda n: n.split('#')[0]
    others = [n for n in lib['videos'] if n != video]
    same = [n for n in others if base(n) == base(video)]            # the other section of this video
    before = [n for n in others if base(n) != base(video)]
    last = [n for n in before if base(n) == base(before[-1])] if before else []
    previous = {f for n in same + last for f in lib['used'].get(n, [])}
    mine = {f for n in same for f in lib['used'].get(n, [])}
    out = v.copy(); files, tunes, added = [], [e['tune'] for e in lib['tracks'] if e['file'] in mine], []
    for p in sorted(plan):
        a, b, mood = p[:3]
        pace = p[3] if len(p) > 3 else None
        m, e, src = pick(lib, mood, b - a, pace, files, tunes, previous)
        files.append(e['file']); tunes.append(e['tune'])
        if src == 'new': lib['tracks'].append(e); added.append((e, m))
        print(f'{a:7.1f} - {b:6.1f} s  {mood:19s} {src:7s} {e["file"]}')
        m = m / (np.sqrt((m ** 2).mean()) + 1e-9)
        i = int(a * SR); k = min(len(m), len(out) - i); f = min(SR, k // 2)
        g = np.ones(k); g[:f] = np.linspace(0, 1, f); g[-f:] = np.minimum(g[-f:], np.linspace(1, 0, f))
        out[i:i + k] += m[:k] * g[:, None] * vr * LEVEL
    out *= min(1, .97 / np.abs(out).max())
    write_audio(out, out_file)
    # only after the mix worked: keep the new tracks in the library and remember what this video used
    for e, m in added: write_audio(m, os.path.join(LIB, e['file']), ('-b:a', '160k'))
    lib['videos'] = others + [video]; lib['used'][video] = files
    save_library(lib)
    print(f'music {used:.0f} s of {total:.0f} s = {used / total * 100:.0f}% (max {MAX_SHARE * 100:.0f}%), level 20% of voice')
    print(f'new tracks: {len(added)}. Record saved in {work}. Before delivering: music.py save')


if __name__ == '__main__':
    if len(sys.argv) >= 6 and sys.argv[1] == 'mix': mix(*sys.argv[2:6])
    elif sys.argv[1:] == ['check']: print('music library ready:', use())
    elif sys.argv[1:] == ['save']: save_to_github()
    elif sys.argv[1:] == ['list']:
        use()
        for e in load_library()['tracks']: print(f'{e["mood"]:19s} {pace_of(e["bpm"]):6s} {e["bpm"]:4d} bpm  {e["file"]}')
    elif len(sys.argv) >= 5 and sys.argv[1] == 'make':
        mood = sys.argv[2]; bpm, progs, fn, rv = TRACKS[mood]
        write_audio(compose(mood, float(sys.argv[3]), int(sys.argv[5]) if len(sys.argv) > 5 else 0, ('base:' + mood, bpm, progs, fn, rv)), sys.argv[4])
    else: print(__doc__)
