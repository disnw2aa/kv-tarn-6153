import numpy as np
from PIL import Image, ImageFilter
D='/mnt/user-data/attachments/efacaefa-a2b3-532a-a052-17b4a7beb76d/'
SETS={'g':'f8c8b8b2','f':'45dfb7a3','e':'d9911d9d','d':'c9d49e27','c':'049d5c3c','b':'f3e0589b','m':'4a1efe0a','l':'3cbd6a69','k':'f092c8ed','j':'93837b5a','i':'de7bffd3','h':'c77d4f9d'}
def runs(white,axis):
    p=white.mean(axis=axis)>0.9; r=[];s=None
    for i,v in enumerate(p):
        if not v and s is None:s=i
        if v and s is not None:
            if i-s>50:r.append((s,i))
            s=None
    if s is not None and len(p)-s>50:r.append((s,len(p)))
    return r
for k,h in SETS.items():
    im=Image.open(D+h+'-image.png').convert('RGB'); a=np.array(im).astype(int); white=a.min(axis=2)>235
    cols=runs(white,0); rows=runs(white,1); n=1
    if len(cols)!=5 or len(rows)!=2: print('SET',k,'GRID PROBLEM',len(cols),len(rows)); continue
    for (y0,y1) in rows:
        for (x0,x1) in cols:
            t=im.crop((x0+3,y0+3,x1-3,y1-3)); w,hh=t.size; sc=min(480/w,650/hh)
            t.resize((int(w*sc*1.25),int(hh*sc*1.25)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.0,75,2)).save(f'tiles2/{k}{n:02d}_master.png'); n+=1
    print(k,n-1)
