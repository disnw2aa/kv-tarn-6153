#!/usr/bin/env python3
"""Rebuild assets/disclaimer/disclaimer.mp4 (1.5 s card with effects and its own sound). Edit the c(...) lines to change the text."""
import os, tempfile, subprocess, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','disclaimer','disclaimer.mp4')
os.chdir(tempfile.mkdtemp())
def font(s,b=True):
    return ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','DejaVu Sans:bold' if b else 'DejaVu Sans']).decode(),s)
from PIL import ImageFilter
W,H=1920,1080; N=36
bg=Image.new('RGB',(W,H),(10,14,34)); d=ImageDraw.Draw(bg)
d.ellipse((-200,-300,900,600),fill=(30,50,120)); d.ellipse((1200,600,2200,1400),fill=(80,30,100))
bg=bg.filter(ImageFilter.GaussianBlur(160))
card=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(card)
d.rounded_rectangle((160,130,1760,950),40,fill=(17,23,52,255),outline=(255,208,60,255),width=7)
def c(t,y,s,col,b=True): d.text((W/2,y),t,font=font(s,b),fill=col,anchor='mm')
c('DISCLAIMER',250,110,(255,208,60))
c('For EDUCATION purpose only',410,68,(255,255,255))
c('We do not target any company, brand or person',530,52,(120,225,255))
c('Copyright Act, 1957 (India) - Section 52',660,54,(255,208,60))
c('Fair dealing: criticism, review and reporting',740,44,(215,220,235),False)
c('Trademarks belong to their respective owners.',860,38,(160,170,200),False)
card.save('card_layer.png')
random.seed(4)
P=[(random.uniform(0,6.283),random.uniform(700,1900),random.randint(4,11)) for _ in range(90)]
p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p v.mp4'.split(),stdin=subprocess.PIPE)
for f in range(N):
    t=f/24
    k=min(t/0.17,1); s=1+0.5*(1-k)**3+0.015*t
    layer=card.resize((int(W*s),int(H*s)),Image.BILINEAR)
    im=bg.copy()
    sh=int(22*max(0,1-(t-0.17)/0.15)) if t>=0.17 else 0
    ox=(W-layer.width)//2+(random.randint(-sh,sh) if sh else 0); oy=(H-layer.height)//2+(random.randint(-sh,sh) if sh else 0)
    im.paste(layer,(ox,oy),layer)
    fx=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(fx)
    if t>=0.17:
        a=t-0.17; fade=max(0,1-a/0.6)
        for ang,v,r in P:
            x=960+max(-1,min(1,np.cos(ang)*1.42))*(835+v*a*0.2); y=540+max(-1,min(1,np.sin(ang)*1.42))*(435+v*a*0.2)
            d.ellipse((x-r,y-r,x+r,y+r),fill=(255,210,90,int(230*fade)))
        if 0.35<t<0.75:
            x=int(-300+(t-0.35)/0.4*2500)
            m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(x,130),(x+170,130),(x-30,950),(x-200,950)],fill=60)
            m=Image.fromarray((np.array(m)*(np.array(card)[:,:,3]>0)).astype(np.uint8))
            im=Image.composite(Image.new('RGB',(W,H),(255,255,255)),im,m)
    im=Image.alpha_composite(im.convert('RGBA'),fx).convert('RGB')
    fl=max(0,1-abs(t-0.17)/0.09)
    if fl>0: im=Image.blend(im,Image.new('RGB',(W,H),(255,255,255)),0.55*fl)
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
sr=48000; L=int(1.5*sr); t=np.arange(L)/sr; rng=np.random.default_rng(1)
a=np.zeros(L)
n=int(.17*sr); nz=np.convolve(rng.standard_normal(n),np.ones(12)/12,'same'); a[:n]+=nz*np.linspace(0,1,n)**2*0.9
q=t[n:]-t[n]
a[n:]+=0.8*np.sin(2*np.pi*(55*q+40*(1-np.exp(-q*18))/18))*np.exp(-q*9)
for i,hz in enumerate([1175,1760,2349]):
    st=n+int(i*.07*sr); u=np.arange(L-st)/sr
    a[st:]+=0.22*(np.sin(2*np.pi*hz*u)+0.3*np.sin(2*np.pi*hz*2.76*u))*np.exp(-u*6)
a*=np.minimum(1,(1.5-t)/0.2); a*=0.4/np.abs(a).max()
w=wave.open('s2.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v.mp4','-i','s2.wav','-c:v','copy','-c:a','aac','-shortest',OUT],check=True)
print(OUT)
