import sys; sys.argv=['x','none']
import plan as P, engine as E
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math
W,H=1920,1080
def grad(c0,c1,diag=False):
    ys=np.linspace(0,1,H)[:,None]; xs=np.linspace(0,1,W)[None,:]
    k=(ys*0.7+xs*0.3) if diag else ys+0*xs
    a=np.stack([c0[i]*(1-k)+c1[i]*k for i in range(3)],axis=2).astype(np.uint8)
    return Image.fromarray(a).convert('RGBA')
def spot(im,x,y,col,s=1.6,a=1.0):
    E.place(im,P.glow(col),x,y,scale=s,alpha=a)
def sA(t,th,sc): return P.draw_bg3(t,th,sc)
def sB(t,th,sc): 
    cv=E.draw_bg(t); cv.alpha_composite(P.tint(th)); return cv
def sC(t,th,sc):
    s2=dict(sc); s2['bgtile']=sc['pics'][0]['tile'] if sc['pics'] else 'a01'; return P.draw_bg2.__wrapped__(t,th,s2) if hasattr(P.draw_bg2,'__wrapped__') else ORIG(t,th,s2)
def sD(t,th,sc):
    cv=grad((12,22,52),(4,8,22)); d=ImageDraw.Draw(cv)
    for x in range(0,W,60):
        for y in range(0,H,60): d.ellipse((x-1.5,y-1.5,x+1.5,y+1.5),fill=(120,160,255,60))
    spot(cv,960,500,(40,90,220),2.0,0.6); return cv
def sE(t,th,sc):
    cv=grad((8,8,12),(2,2,4)); o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    for i in range(6):
        x=((t*70+i*420)%(W+900))-450; d.polygon([(x,0),(x+170,0),(x-250,H),(x-420,H)],fill=(255,255,255,18))
    cv.alpha_composite(o); spot(cv,1400,300,(255,170,40),1.4,0.5); return cv
def sF(t,th,sc):
    cv=grad((10,10,16),(3,3,8)); o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    for i in range(5):
        r=((t*110+i*170)%800)+40; d.ellipse((960-r,540-r,960+r,540+r),outline=(0,200,255,int(70*(1-r/850))),width=4)
    cv.alpha_composite(o); return cv
def sG(t,th,sc):
    cv=grad((40,10,70),(8,4,24),True); spot(cv,300,300,(255,60,170),1.8,0.55); spot(cv,1650,800,(0,170,255),1.8,0.55); return cv
def sH(t,th,sc):
    cv=grad((6,60,70),(4,16,30),True); spot(cv,1500,250,(40,230,180),1.8,0.5); 
    d=ImageDraw.Draw(cv)
    for y in range(0,H,90): d.line((0,y,W,y),fill=(255,255,255,10),width=2)
    return cv
ORIG=P.draw_bg2
S=[('A  Black + scene colour glow',sA),('B  Neon grid (old)',sB),('C  Blurred scene picture',sC),('D  Navy + dot grid',sD),('E  Black + light sweep',sE),('F  Black + cyan rings',sF),('G  Purple + pink/blue glow',sG),('H  Deep teal + lines',sH)]
sc=next(s for s in P.SC if s['t0']>95 and s['lay']=='L2' and s['pics'])
t=sc['t0']+1.6; fr=int(t*24)
sheet=Image.new('RGB',(1920,4*(540+40)),(20,20,20)); dr=ImageDraw.Draw(sheet)
for i,(nm,fn) in enumerate(S):
    P.draw_bg2=lambda tt,th,s=None,fn=fn: fn(tt,th,sc)
    im=P.render_frame(fr).resize((960,540))
    x=(i%2)*960; y=(i//2)*580+40
    sheet.paste(im,(x,y)); dr.text((x+10,y-32),nm,font=E.fnt(28),fill=(255,255,255))
sheet.save('/mnt/user-data/outputs/background_styles.png'); sheet.save('bgstyles.png'); print('ok')
