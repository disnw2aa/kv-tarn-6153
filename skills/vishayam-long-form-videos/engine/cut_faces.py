import numpy as np, sys
from PIL import Image
sys.path.insert(0,'/home/claude/work')
exec(open('/home/claude/char/cut.py').read().split("def pieces")[0])
from host import glasses_box
U='/mnt/user-data/uploads/'
def frames(path):
    im=Image.open(path).convert('RGBA'); m=matte(im); a=np.array(m)[:,:,3]>40
    lab,n=ndi.label(a); sizes=ndi.sum(a,lab,range(1,n+1)); idx=np.argsort(sizes)[::-1][:12]
    objs=ndi.find_objects(lab); bl=[]
    for i in idx:
        s=objs[i]; bl.append((s[1].start,s[0].start,s[1].stop,s[0].stop,i+1))
    bl.sort(key=lambda b:(round((b[1]+b[3])/2/510),b[0])); res=[]
    for (x0,y0,x1,y1,l) in bl:
        sub=m.crop((x0,y0,x1,y1)); mask=(lab[y0:y1,x0:x1]==l)
        arr=np.array(sub); arr[:,:,3]=arr[:,:,3]*mask; res.append(Image.fromarray(arr))
    return res
for path,p in ((U+'Gemini_Generated_Image_pn6h3lpn6h3lpn6h.png','e'),(U+'Gemini_Generated_Image_nipbyfnipbyfnipb.png','m')):
    fr=frames(path)
    for i,f in enumerate(fr):
        b=glasses_box(f,0.6); cx=(b[0]+b[2])/2; by=b[3]
        c=Image.new('RGBA',(640,540),(0,0,0,0)); c.alpha_composite(f,(int(round(320-cx)),int(round(230-by))))
        c.save(f'faces2/{p}{i+1:02d}.png')
    print(p,len(fr))
