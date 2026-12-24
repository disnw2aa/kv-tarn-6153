import numpy as np, shutil, sys
from PIL import Image
exec(open('/home/claude/char/cut.py').read().split("def pieces")[0])
U='/mnt/user-data/uploads/'
im=Image.open(U+'Gemini_Generated_Image_959unb959unb959u.png').convert('RGBA'); m=matte(im)
al=np.array(m)[:,:,3]>40
lab,n=ndi.label(ndi.binary_dilation(al,iterations=6))
legs=al[1100:1500].any(axis=0)
l2,n2=ndi.label(ndi.binary_dilation(legs,iterations=60))
cents=sorted(np.where(l2==i+1)[0].mean() for i in range(n2)); print(n2,cents)
names=['explain','idea','phone','arms','think']
objs=ndi.find_objects(lab); groups={i:[] for i in range(5)}
for k,s in enumerate(objs):
    mask=(lab[s]==k+1)&al[s]
    if mask.sum()<500: continue
    cx=np.where(mask)[1].mean()+s[1].start
    groups[int(np.argmin([abs(cx-c) for c in cents]))].append(k+1)
for i,nm in enumerate(names):
    full=np.isin(lab,groups[i])&al; ys,xs=np.where(full)
    arr=np.array(m); arr[:,:,3]=arr[:,:,3]*full
    Image.fromarray(arr).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)).save(f'poses2/{nm}.png')
for nm in ['present','point','count','shrug','thumbs']: shutil.copy(f'poses/{nm}.png',f'poses2/{nm}.png')
