// kit: people
const HERO=make(MAN,{shirt:'#8fb8ea',pants:'#39415f',skin:'#b9744a'});
// a long sleeper bus seen from the side, wheels on y; o: sleepers, lights 0..1, roll
function sbus(x,y,s,col,t,o={}){c.save();c.translate(x,y);c.scale(s*(o.d||1),s);el(0,6,560,20,'rgba(10,6,30,.4)');const b=o.vib?sin(t*30)*1.5:0;c.translate(0,b);
 rr(-540,-372,1080,336,38,lg(0,-372,0,-36,lt(col,.35),col,dk(col,.3)));rr(-540,-372,1080,30,26,dk(col,.35));rr(-540,-118,1080,16,0,'#ffcf33');rr(-540,-96,1080,8,0,'rgba(255,255,255,.7)');
 const lit=o.lit??1;for(let d=0;d<2;d++)for(let i=0;i<7;i++){const X=-506+i*124,Y=-326+d*102;rr(X,Y,110,84,10,mix('#33415f','#ffd98a',lit),dk(col,.5),5);if(o.sleep!==0){rr(X+6,Y+52,98,26,8,i%2?'#4f7fd6':'#d8565f');el(X+26,Y+46,15,16,['#b9744a','#c98556','#a4633d'][(i+d)%3]);el(X+22,Y+38,16,11,'#1c1216')}}
 rr(376,-326,140,236,14,mix('#33415f','#bfe8ff',.75),dk(col,.5),6);el(520,-78,12,17,'#fff6c8');rr(-548,-66,20,34,5,'#ff465a');
 for(const q of[-360,-250,330]){el(q,-40,58,58,'#14151f');el(q,-40,34,34,'#cdd3e2');for(let i=0;i<5;i++)el(q+cos((o.roll||0)+i*1.257)*21,-40+sin((o.roll||0)+i*1.257)*21,6,6,'#59607a')}c.restore()}
const plate=(x,y,k,s,col,z=84,w=0,f='rgba(16,12,36,.94)')=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);c.font=`${z}px Ta,An`;const W1=w||c.measureText(s).width*1.05+80;rr(-W1/2,-z*.78,W1,z*1.56,24,f,col,7);T(s,0,z*.05,z,col,'center',0,W1-50);c.restore()};
const HELP=make(YOUTH,{shirt:'#a8a24a',pants:'#4d4a2c'}),DRV2=make(MAN,{shirt:'#d0ab58',pants:'#6d5a35',skin:'#a4633d'}),OFFC=make(MAN,{shirt:'#c2a269',pants:'#5d4c2c',skin:'#a4633d',belly:8}),PAX=make(YOUTH,{shirt:'#e5604d',pants:'#2f3f66'}),STR=make(MAN,{shirt:'#3b3947',pants:'#23222c',skin:'#a4633d',must:0});
const fade=(a,fn)=>{if(a<=.02)return;c.save();c.globalAlpha=a;fn();c.restore()};
const cap=(x,y,s,d=1)=>{c.save();c.translate(x,y);c.scale(s*d,s);rr(-46,-30,92,34,14,'#5d4c2c');poly([[20,-2],[78,6],[74,16],[18,8]],'#3b3020');rr(-46,-6,92,10,3,'#2b2218');el(4,-14,9,9,'#ffcf33');c.restore()};
const dust=(x,y,t,n=5,d=-1)=>{for(let i=0;i<n;i++){const q=(t*1.5+i/n)%1;el(x+d*q*150,y-q*34,14+q*26,10+q*15,`rgba(215,190,150,${.6*(1-q)})`)}};
const box3=(x,y,w,h)=>{rr(x-w/2,y-h,w,h,6,lg(0,y-h,0,y,'#d29a5a','#a86c34'));rr(x-w*.09,y-h,w*.18,h,0,'#e6c08a');rr(x-w/2,y-h,w,10,4,'#e0ac6c')};
const pile=(x,y,n,r=24)=>{for(let i=0;i<n;i++){const q=i%5,l=floor(i/5);coin(x+(q-2)*r*1.5+(l%2)*8,y-l*r*.8,r)}};
const scr=(x,y,w,h,k,fn)=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);rr(-w/2-20,-h/2-20,w+40,h+40,46,'#0d0f1c','#3d4468',7);c.beginPath();c.roundRect(-w/2,-h/2,w,h,30);c.clip();fn();c.restore()};
const star=(x,y,r,f)=>{const p=[];for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,q=i%2?r*.45:r;p.push([x+cos(a)*q,y+sin(a)*q])}poly(p,f)};
const LINE={say:"a big total is small when divided",who:'the owner with a giant balloon',does:'watches the giant fine balloon lose all its air',object:'a balloon with X lakh on it',feels:'shock, then doubt',ideas:['the giant X lakh balloon farts around and shrinks to X','an elephant turns into a mouse','a mountain is shared into spoons'],beats:[[.4,'big balloon'],[1.8,'the knot opens'],[3.7,'tiny X'],[5.1,'one and a half tickets']]};
const DUR=6.34,SFX=[[1.8,300,1.2,.035,2],[3.7,880,.25,.035,9],[5.1,587,.3,.03,8]];
window.draw=t=>{const k=.4,cam={x:960,y:-6,z:1.02+t*.012},u=cl((t-1.8)/1.8);sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{palm(1780,GY-20,1.05,t,k);ground(k);const r=lerp(300,62,io(u)),bx=u<=0?1080+sin(t*1.5)*10:u<1?1080+sin(u*17)*420*(1-u*.7):1010,by=u<=0?520:u<1?500+sin(u*13)*170*(1-u):GY-150;
 person(HERO,420,GY+54,1.46,1,{t,look:.8,gx:cl((bx-1000)/400,-1,1),gy:cl((by-600)/250,-1,1),e:emo(t,[[0,'shock'],[2,'worry'],[3.8,'soft']]),hl:t>3.9?[40,-20,P(t,3.9,4.3)]:null});
 c.save();c.translate(bx,by);c.rotate(u>0&&u<1?sin(u*30)*.7:sin(t*1.5)*.04);el(0,0,r,r*1.08,lg(-r,-r,r,r,'#ff8a94','#d8323f','#8d1424'));el(-r*.35,-r*.42,r*.16,r*.26,'rgba(255,255,255,.55)',.5);poly([[-r*.08,r*1.06],[r*.08,r*1.06],[r*.14,r*1.2],[-r*.14,r*1.2]],'#a81526');if(u<.12)T('₹10 LAKH',0,6,116,'#fff','center',12);c.restore();if(u>0&&u<1)for(let i=0;i<6;i++)el(bx+sin(i*2+t*20)*50,by+r+30+i*22,16-i*2,12-i,'rgba(255,255,255,.7)')});grade(k,.35);
 plate(1200,440,pop(t,3.6),'₹800 PER BUS','#ffd34a',92);const q=pop(t,5.0);if(q>0)for(let i=0;i<2;i++){c.save();c.translate(1420+i*230,810);c.scale(q,q);c.beginPath();c.rect(-110,-90,i?110:220,180);c.clip();rr(-104,-78,208,156,16,'#fff6df','#d8323f',8);T('TICKET',0,-32,52,'#6b4a2a');T('₹800',0,36,58,'#c22338');c.restore()}};
