import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
import sys
D='/mnt/user-data/attachments/efacaefa-a2b3-532a-a052-17b4a7beb76d/'
CHARS={'f1':{'A':('c1641c32',4),'B':('02f99ab2',4),'1':('7ca4a6a3',2),'2':('6be00aeb',2),'3':('2c206780',2)},
       'm2':{'A':('81fb3e5c',4),'B':('617f6fa7',4),'1':('ad5e2af0',2),'2':('6b2ce665',2),'3':('3242d70d',2)}}
OUT=sys.argv[1] if len(sys.argv)>1 else 'f1'
SH=CHARS[OUT]
import os; os.makedirs(OUT,exist_ok=True)
def cut(img, nrows, k):
    a=np.array(Image.open(img).convert('RGB')); H,W=a.shape[:2]
    out=[]
    ch,cw=H/nrows,W/5
    for r in range(nrows):
        for c in range(5):
            x0,x1=int(c*cw),int((c+1)*cw); y0,y1=int(r*ch),int((r+1)*ch)
            cell=a[y0:y1,x0:x1]
            nonw=(cell.min(axis=2)<236)
            lab,n=ndi.label(ndi.binary_dilation(nonw,iterations=3))
            if n==0: out.append(None); continue
            sizes=ndi.sum(nonw,lab,range(1,n+1)); keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>0.04*sizes.max()])
            ys,xs=np.where(keep); bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
            pad=6; bx0=max(0,bx0-pad);by0=max(0,by0-pad);bx1=min(cell.shape[1],bx1+pad);by1=min(cell.shape[0],by1+pad)
            sub=cell[by0:by1,bx0:bx1].astype(np.int32)
            # background = near-white connected to the crop border
            nw=(sub.min(axis=2)>=238)
            lb,m=ndi.label(nw); border=set(lb[0,:])|set(lb[-1,:])|set(lb[:,0])|set(lb[:,-1]); border.discard(0)
            bg=np.isin(lb,list(border))
            alpha=np.where(bg,0,255).astype(np.uint8)
            # trapped background pockets (between ponytail/neck etc.): big near-white blobs
            nw2=(sub.min(axis=2)>=244)&(~bg); lb2,m2=ndi.label(nw2); Hh,Ww=nw2.shape
            for i in range(1,m2+1):
                ys,xs=np.where(lb2==i); ar=len(ys); cy=ys.mean()/Hh; cx=xs.mean()/Ww; teeth=(0.30<cx<0.64 and 0.40<cy<0.80 and k in 'AB')
                if ar<8: continue
                comp=(lb2==i); ring=ndi.binary_dilation(comp,iterations=3)&(~comp)
                hair=(sub.max(axis=2)<125)&(sub[...,0]>=sub[...,1])&(sub[...,0]>=sub[...,2])&(alpha>0)
                nh=(ring&hair).sum()
                if teeth: continue
                if (k in 'AB' and ar>400) or (nh>=0.25*ring.sum() and cy<0.34 and ar>=8):
                    alpha[comp]=0
            # white fringe: near-white pixels touching transparency
            zone=np.zeros(alpha.shape,bool); zone[:int(alpha.shape[0]*(1.0 if k in 'AB' else 0.30))]=True
            for _ in range(3):
                tr=ndi.binary_dilation(alpha==0,iterations=1)
                fr=tr&(sub.min(axis=2)>=205)&(alpha>0)&zone; alpha[fr]=0
            alpha=cv2.GaussianBlur(alpha,(3,3),0)
            rgba=np.dstack([sub.astype(np.uint8),alpha])
            out.append((Image.fromarray(rgba,'RGBA'),(x0+bx0,y0+by0)))
    return out
import json
meta={}
for k,(h,nr) in SH.items():
    res=cut(D+h+'-image.png',nr,k)
    for i,r in enumerate(res):
        if r is None: continue
        im,off=r; nm=f'{k}{i+1:02d}'; im.save(f'{OUT}/{nm}.png'); meta[nm]=dict(size=im.size,cell_off=[int(off[0]),int(off[1])])
json.dump(meta,open(f'{OUT}/meta.json','w'))
print(len(meta),'sprites')
