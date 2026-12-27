// Story kit for fresh 2D scenes (primitives only: never a ready-made scene). Used by tools/story2d_render.py
window.boxes=[];
const c=document.getElementById('c').getContext('2d'),W=1920,H=1080;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,out=k=>1-Math.pow(1-k,3),
back=k=>1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2),P=(t,a,b,e=io)=>e(cl((t-a)/(b-a))),L=(a,b,k)=>a+(b-a)*k;
function key(t,ks){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const k=io((t-ks[i-1][0])/(ks[i][0]-ks[i-1][0]));return ks[i-1][1].map((v,j)=>L(v,ks[i][1][j],k));}return ks[ks.length-1][1];}
const rr=(x,y,w,h,r,f,s,lw=5)=>{c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.stroke()}};
const el=(x,y,rx,ry,f,a=0)=>{c.beginPath();c.ellipse(x,y,rx,ry,a,0,7);c.fillStyle=f;c.fill()};
const poly=(pts,f)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath();c.fillStyle=f;c.fill()};
const ln=(pts,col,w)=>{c.beginPath();c.moveTo(...pts[0]);if(pts.length==3)c.quadraticCurveTo(...pts[1],...pts[2]);else pts.slice(1).forEach(p=>c.lineTo(...p));c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.stroke()};
const rs=n=>'₹'+Math.round(n).toLocaleString('en-IN');
let cam=[960,540,1];
function layer(d,fn){const z=1+(cam[2]-1)*d;c.save();c.translate(960,540);c.scale(z,z);c.translate(-960-(cam[0]-960)*d,-540-(cam[1]-540)*d);fn();c.restore()}
function txt(s,x,y,size,col,k=1,stroke='#241407'){if(k<=0)return;if(window.mixText)[s,size,y]=mixText(s,size,y);c.save();c.translate(x,y);const sc=L(.3,1,back(cl(k)));c.scale(sc,sc);
if(k>=1){if(window.mixLook)mixLook(c,s,size,0,false);c.font=`${size}px ${window.mixFont||''}An, "DejaVu Sans"`;const w=c.measureText(s).width/2,m=c.getTransform(),p=m.transformPoint({x:-w,y:-size*.45}),q=m.transformPoint({x:w,y:size*.45});window.boxes.push([s,p.x,p.y,q.x,q.y])}c.globalAlpha=cl(k*3);c.font=`${size}px ${window.mixFont||''}An, "DejaVu Sans"`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=size*.16;c.strokeStyle=stroke;c.strokeText(s,0,0);c.fillStyle=col;c.fillText(s,0,0);c.restore()}
function glass(x,y,s,full=1){c.save();c.translate(x,y);c.scale(s,s);poly([[-20,-58],[20,-58],[15,0],[-15,0]],'rgba(225,240,255,.45)');poly([[-18,-58+18*(1-full)],[18,-58+18*(1-full)],[14,-4],[-14,-4]],'#b9692a');rr(-18,-60,36,10,4,'#f3d9b0');ln([[-20,-60],[-15,0],[15,0],[20,-60]],'#fff',3);c.restore()}
function steam(x,y,t,n=3,s=1){for(let i=0;i<n;i++){const k=(t*.55+i/n)%1,xx=x+Math.sin(k*7+i*2)*18*s;c.strokeStyle=`rgba(255,255,255,${.55*Math.sin(k*Math.PI)})`;c.lineWidth=9*s*(.5+k);c.lineCap='round';c.beginPath();c.moveTo(xx,y-k*120*s);c.quadraticCurveTo(xx+22*s,y-k*120*s-22*s,xx,y-k*120*s-44*s);c.stroke()}}
// face: mood 1 happy, -1 shocked, 0 flat
function face(x,y,r,skin,t,mood=1,must=false,hair='#1d130f'){el(x-r*.95,y+4,r*.18,r*.24,skin);el(x+r*.95,y+4,r*.18,r*.24,skin);el(x,y,r,r*1.08,skin);
c.beginPath();c.ellipse(x,y-r*.2,r*1.05,r*.98,0,Math.PI*1.02,Math.PI*1.98);c.quadraticCurveTo(x+r*.2,y-r*.55,x-r,y-r*.25);c.fillStyle=hair;c.fill();
const bl=(t*1.0+x*.01)%3<.1?.15:1;for(const d of[-1,1]){el(x+d*r*.36,y-r*.05,r*.17,r*.2*bl,'#fff');el(x+d*r*.36,y-r*.03,r*.085,r*.11*bl,'#221');ln([[x+d*r*.58,y-r*(mood<0?.5:.36)],[x+d*r*.36,y-r*(mood<0?.56:.44)],[x+d*r*.14,y-r*(mood<0?.42:.36)]],hair,r*.09)}
el(x,y+r*.2,r*.11,r*.14,'rgba(120,60,30,.35)');
if(must){ln([[x-r*.45,y+r*.52],[x-r*.2,y+r*.34],[x,y+r*.42]],hair,r*.16);ln([[x+r*.45,y+r*.52],[x+r*.2,y+r*.34],[x,y+r*.42]],hair,r*.16)}
if(mood>0){c.beginPath();c.arc(x,y+r*.5,r*.3,.15,Math.PI-.15);c.fillStyle='#6b1f1f';c.fill();rr(x-r*.2,y+r*.53,r*.4,r*.08,3,'#fff')}else if(mood<0){el(x,y+r*.66,r*.17,r*.22,'#6b1f1f')}else ln([[x-r*.2,y+r*.66],[x+r*.2,y+r*.66]],'#6b1f1f',r*.09)}
// walking person, feet at (x,y)
function person(x,y,s,o){const t=o.t,w=o.walk||0,ph=t*9+(o.ph||0),sw=Math.sin(ph)*w,bob=w?Math.abs(Math.cos(ph))*8:Math.sin(t*2+x)*3;c.save();c.translate(x,y);el(0,4,80*s,14*s,'rgba(0,0,0,.25)');c.scale(s,s);c.translate(0,-bob);
for(const d of[-1,1]){const fx=d*26+d*sw*34,lift=Math.max(0,d*Math.cos(ph))*16*w;ln([[d*22,-130],[fx,-12-lift]],o.pants,34);el(fx+8,-8-lift,27,12,'#2a1a14')}
rr(-58,-272,116,160,44,o.shirt);if(o.apron)rr(-40,-215,80,120,16,o.apron);
for(const d of[-1,1]){const h=o.hands?o.hands[d<0?0:1]:[d*84-d*sw*30,-132];const sh=[d*50,-240],mid=[(sh[0]+h[0])/2+d*30,(sh[1]+h[1])/2+18];ln([sh,mid,h],o.shirt,30);el(h[0],h[1],16,16,o.skin)}
rr(-17,-292,34,32,10,o.skin);face(0,-340,62,o.skin,t,o.mood??1,o.must,o.hair);c.restore()}
function coin(x,y,r,spin=0){const k=Math.abs(Math.cos(spin))*.85+.15;el(x,y,r*k,r,'#c98a12');el(x,y-2,r*k*.82,r*.82,'#ffd34a');if(k>.55){c.save();c.translate(x,y);c.scale(k,1);c.fillStyle='#a86d08';c.font=`bold ${r*1.1}px "DejaVu Sans"`;c.textAlign='center';c.textBaseline='middle';c.fillText('₹',0,0);c.restore()}}
function palm(x,y,s,t){const sw=Math.sin(t*1.3+x)*10;ln([[x,y],[x-25*s,y-180*s],[x+sw,y-330*s]],'#5a3b2a',26*s);for(let i=0;i<7;i++){const a=-Math.PI*(.02+i/6*.96),ex=x+sw+Math.cos(a)*170*s,ey=y-330*s+Math.sin(a)*90*s+70*s;ln([[x+sw,y-330*s],[x+sw+Math.cos(a)*120*s,y-330*s+Math.sin(a)*150*s],[ex,ey]],i%2?'#2f6b3c':'#3d8449',24*s)}el(x+sw-14,y-318*s,18*s,20*s,'#6b4a1f');el(x+sw+18,y-314*s,18*s,20*s,'#7d5a27')}
const rsName=n=>{const f=v=>String(+v.toFixed(2));return Math.abs(n)>=1e7?'₹'+f(n/1e7)+' CRORE':Math.abs(n)>=1e5?'₹'+f(n/1e5)+' LAKH':rs(n)};
