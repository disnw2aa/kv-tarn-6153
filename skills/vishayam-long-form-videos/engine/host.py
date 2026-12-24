import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
POSES=['present','point','count','shrug','thumbs','explain','idea','phone','arms','think']
GC=(320,230)        # glasses-centre-x / glasses-bottom-y inside the 640x540 face canvases
FGW=249.0           # glasses width in the face canvases

def glasses_box(im, region_h_frac):
    a=np.array(im.convert('RGBA')).astype(int)
    h=int(a.shape[0]*region_h_frac); sub=a[:h]
    dark=(sub[:,:,:3].max(axis=2)<75)&((sub[:,:,:3].max(axis=2)-sub[:,:,:3].min(axis=2))<22)&(sub[:,:,3]>200)
    y=np.argmax(dark.sum(axis=1))
    cols=np.where(dark[max(0,y-40):y+40].sum(axis=0)>3)[0]
    x0,x1=cols.min(),cols.max()
    ys=np.where(dark[:,x0:x1+1].sum(axis=1)>2)[0]; ys=ys[(ys>y-70)&(ys<y+70)]
    return int(x0),int(ys.min()),int(x1),int(ys.max())

_cache={}
def dark_mask(im):
    a=np.array(im.convert('RGBA')).astype(int)
    return ((a[:,:,:3].max(axis=2)<80)&((a[:,:,:3].max(axis=2)-a[:,:,:3].min(axis=2))<26)&(a[:,:,3]>200)).astype(np.float32)

def match_glasses(im, tmpl, gwid=178.0):
    from scipy.signal import fftconvolve
    sub=dark_mask(im.crop((0,0,im.width,int(im.height*0.25))))
    # tmpl: dark mask of glasses crop (face canvas scale), rescale to pose scale
    sc=gwid/FGW
    t=Image.fromarray((tmpl*255).astype(np.uint8)); t=t.resize((int(t.width*sc),int(t.height*sc)),Image.BILINEAR)
    t=np.array(t).astype(np.float32)/255
    score=fftconvolve(sub,t[::-1,::-1],mode='valid')-0.6*fftconvolve(1-sub,t[::-1,::-1],mode='valid')
    y,x=np.unravel_index(np.argmax(score),score.shape)
    return (int(x),int(y),int(x+t.shape[1]),int(y+t.shape[0]))

def load():
    if _cache: return _cache
    e1=Image.open('faces2/e01.png').convert('RGBA')
    dm=dark_mask(e1); GT=(320-128,230-98,320+128,230+2)           # glasses crop box in the face canvas
    tmpl=dm[GT[1]:GT[3],GT[0]:GT[2]]
    P={}
    for p in POSES:
        im=Image.open(f'poses2/{p}.png').convert('RGBA'); mb=match_glasses(im,tmpl)
        sc=178.0/FGW
        # convert crop box -> glasses box (cx, bottom) in pose coords
        cx=mb[0]+(320-GT[0])*sc; by=mb[1]+(230-GT[1])*sc
        P[p]=(im,(int(cx-89),int(by-30),int(cx+89),int(by)))
    E={i:Image.open(f'faces2/e{i:02d}.png').convert('RGBA') for i in range(1,13)}
    M={i:Image.open(f'faces2/m{i:02d}.png').convert('RGBA') for i in range(1,13)}
    _cache.update(P=P,E=E,M=M); return _cache

def prep(): c=load(); return c['P'],c['E'],c['M']

SHORT={'think':(0.31,0.27),'shrug':(0.22,0.24)}      # (face ellipse bottom, mouth ellipse bottom) in glasses-widths, for poses with a hand near the chin
def compose(pose,eye,mouth):
    c=load(); base,gb=c['P'][pose]
    gw=float(gb[2]-gb[0]); s=gw/FGW*1.017
    gcx=(gb[0]+gb[2])/2; gby=gb[3]
    def put(face,mask_fn):
        nf=face.resize((int(face.width*s),int(face.height*s)),Image.LANCZOS)
        ox=int(round(gcx-GC[0]*s)); oy=int(round(gby-GC[1]*s))
        m=Image.new('L',nf.size,0); d=ImageDraw.Draw(m); mask_fn(d,GC[0]*s,GC[1]*s,gw)
        er=nf.split()[3].filter(ImageFilter.MinFilter(2*int(gw*0.035)+1))      # stay inside the face outline so only one outline (the pose's) is visible
        m=ImageChops.multiply(m,er).filter(ImageFilter.GaussianBlur(float(gw*0.012)))
        nf.putalpha(Image.composite(nf.split()[3],Image.new('L',nf.size,0),m))
        lay=Image.new('RGBA',base.size,(0,0,0,0)); lay.paste(nf,(ox,oy)); return lay
    fb,mb=SHORT.get(pose,(0.40,0.36))
    face_mask=lambda d,cx,cy,w: d.ellipse((cx-w*0.53,cy-w*0.30,cx+w*0.53,cy+w*fb),fill=255)
    mouth_mask=lambda d,cx,cy,w: d.ellipse((cx-w*0.30,cy+w*0.05,cx+w*0.30,cy+w*mb),fill=255)
    out=Image.alpha_composite(base,put(c['E'][eye],face_mask))
    out=Image.alpha_composite(out,put(c['M'][mouth],mouth_mask))
    return out,(gcx,gby-gw*0.11,gw)
if __name__=='__main__':
    c=load()
    for p in POSES: print(p,c['P'][p][1],c['P'][p][1][2]-c['P'][p][1][0])
    ts=[compose(p,1,1)[0] for p in ['explain','idea','phone','arms','think']]+[compose(p,1,4)[0] for p in ['present','point','count','shrug','thumbs']]
    h=620; ims=[t.resize((int(t.width*h/t.height),h)) for t in ts]
    s=Image.new('RGB',(sum(i.width for i in ims)+20*11,h+20),(20,30,60)); x=20
    for i in ims: s.paste(i,(x,10),i); x+=i.width+20
    s.save('host_test.png'); s.crop((0,0,s.width,230)).save('host_test_head.png'); print(s.size)
