import numpy as np, json, wave
SR=24000
def load(p):
    w=wave.open(p); n=w.getnframes(); x=np.frombuffer(w.readframes(n),np.int16).astype(np.float32)/32768; return x
v=load('/home/claude/sx/full.wav'); N=len(v)
rng=np.random.default_rng(3)
def env(n,a=0.005,d=0.2):
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def whoosh(dur=0.45,fl=0.0):
    n=int(SR*dur); x=rng.standard_normal(n)
    # sweep via moving-average cascade: lowpass whose cutoff rises
    out=np.zeros(n); y=0
    t=np.arange(n)/n
    for i in range(n):
        a=0.04+0.5*np.sin(np.pi*t[i])**2
        y+= a*(x[i]-y); out[i]=y
    return out*np.sin(np.pi*t)**1.5*1.6
def pop():
    n=int(SR*0.12); t=np.arange(n)/SR; f=700*np.exp(-t*18)+150
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.04)
def tick():
    n=int(SR*0.08); t=np.arange(n)/SR
    return (np.sin(2*np.pi*1800*t)+0.5*np.sin(2*np.pi*2700*t))*env(n,0.001,0.02)
def hit():
    n=int(SR*0.5); t=np.arange(n)/SR
    return (np.sin(2*np.pi*(70+60*np.exp(-t*12))*t)*1.0+rng.standard_normal(n)*0.25*np.exp(-t*25))*env(n,0.002,0.14)
def chime():
    n=int(SR*1.1); t=np.arange(n)/SR
    return (np.sin(2*np.pi*880*t)+0.6*np.sin(2*np.pi*1320*t)+0.3*np.sin(2*np.pi*1760*t))*env(n,0.004,0.35)
def rise():
    n=int(SR*1.3); t=np.arange(n)/SR; f=300+900*(t/1.3)**2
    return np.sin(2*np.pi*np.cumsum(f)/SR)*(t/1.3)**1.5*np.exp(-((t/1.3)-1)**2*2)*0.8
K={'whoosh':(whoosh,0.16),'whoosh2':(lambda:whoosh(0.35),0.10),'pop':(pop,0.20),'tick':(tick,0.18),'hit':(hit,0.35),'chime':(chime,0.12),'rise':(rise,0.12)}
cache={k:f() for k,(f,g) in K.items()}

# ---- music beds: synthesized ambient pads (no copyrighted tracks - generated, so there's nothing to clear) ----
# each mood is a few detuned sine layers with a slow volume LFO, looped and cross-faded to fill any length.
MOODS={
    'tension': ([55,55*1.5,55*2.01],.6),   # low drone, slightly dissonant
    'uplift':  ([220,220*1.25,220*1.5],1.1),  # major-ish, brighter, gently moving
    'curious': ([164.8,164.8*1.2,164.8*1.78],.9),
    'warm':    ([110,110*1.26,110*1.5],.7),
}
def music_bed(mood,dur):
    freqs,lforate=MOODS.get(mood,MOODS['warm']); n=int(SR*dur); t=np.arange(n)/SR
    out=np.zeros(n)
    for i,f in enumerate(freqs):
        out+=np.sin(2*np.pi*f*t+rng.standard_normal()*0.3)*(0.5 if i==0 else 0.22)
    lfo=0.6+0.4*np.sin(2*np.pi*lforate*t/8+rng.standard_normal())  # slow swell so it isn't a flat drone
    return out*lfo/len(freqs)
def music_segment(mood,dur,fade=1.0):
    """one continuous bed for `dur` seconds with a fade-in/out so it never snaps on or off under the voice"""
    s=music_bed(mood,dur); n=len(s); f=min(int(SR*fade),n//2)
    if f>0:
        s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    return s
mix=np.zeros(N+SR*3,np.float32)
ev=sorted(json.load(open('/home/claude/sx/sfx.json')))
keep=[];wc=0
for t,k in ev:
    if k=='whoosh2': k='pop'
    if k=='whoosh':
        wc+=1
        if wc%5: continue
    keep.append((t,k))
print(len(ev),'->',len(keep))
for t,k in keep:
    s=cache[k]*K[k][1]; i=int(max(0,(t-(0.12 if k.startswith('whoosh') else 0)))*SR)
    mix[i:i+len(s)]+=s[:len(mix)-i]
mix=mix[:N]*0.6

# music: only under the specific ranges plan.py marked (MUSIC dict), never the whole video
mmix=np.zeros(N,np.float32)
try:
    mranges=json.load(open('/home/claude/sx/music.json'))
except FileNotFoundError:
    mranges=[]
for t0,t1,mood,lvl in mranges:
    i0=int(t0*SR); dur=max(0.1,t1-t0)
    seg=music_segment(mood,dur)*float(lvl)
    i1=min(N,i0+len(seg))
    if i1>i0: mmix[i0:i1]+=seg[:i1-i0]
print(len(mranges),'music range(s)')

out=np.clip(v*0.95+mix+mmix,-1,1)
w=wave.open('/home/claude/sx/final_audio.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print('ok',N/SR,'sfx peak',np.abs(mix).max(),'voice peak',np.abs(v).max())
