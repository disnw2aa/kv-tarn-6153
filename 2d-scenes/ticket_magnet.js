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
const LINE={say:"people pay more for the better choice",who:'the owner',does:'is dragged over the road by a magnet on the bus',object:'giant magnet on a sleeper bus',feels:'curious, then joy',
 ideas:['a giant magnet on the sleeper bus pulls coins and then him','a berth ticket grows tall over a seat ticket and tips over on him','he fishes and the bus catches him instead'],beats:[[.8,'berth ticket appears'],[2.4,'berth ticket grows above the seat ticket'],[4.0,'coins fly to the magnet'],[5.4,'he slides towards the bus'],[7.0,'he hugs the bus']]};
const DUR=7.76,SFX=[[2.4,523,.3,.03,9],[4.0,880,.25,.025,9],[4.4,988,.25,.025,9],[5.4,180,.6,.05,4]];
window.draw=t=>{const k=.86,hx=key(t,[[0,330],[4.6,350],[5.3,390],[7.0,905],[7.8,915]]),pull=P(t,4.4,5.4),cam={x:key(t,[[0,930],[4,960],[7.7,1060]]),y:-6,z:key(t,[[0,1],[4,1.04],[7.7,1.14]])};
 sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{palm(120,GY-20,1,t,k);ground(k);lamp(700,k,t);sbus(1600,GY+30,1.02,'#2f7fd1',t,{vib:1});
  // magnet on the bus front (it faces left)
  const mx=1010,my=GY-215;c.save();c.translate(mx,my);c.rotate(sin(t*9)*.012*pull);rr(20,-20,70,44,8,'#59607a');c.lineCap='butt';c.strokeStyle='#e5283c';c.lineWidth=52;c.beginPath();c.arc(0,0,78,-PI/2,PI/2);c.stroke();for(const q of[-1,1]){rr(-66,q*78-26,68,52,0,'#e5283c');rr(-108,q*78-26,46,52,4,'#eef2fb')}c.restore();
  if(t>3.8)for(let i=0;i<4;i++){const u=(t*1.1+i/4)%1;c.globalAlpha=.55*(1-abs(u-.5)*2);c.strokeStyle='#ffe27a';c.lineWidth=8;c.beginPath();c.arc(mx-60,my,120+u*300,PI*.86,PI*1.14);c.stroke();c.globalAlpha=1}
  if(t>3.9)for(let i=0;i<14;i++){const u=((t-3.9)*.75+i/14)%1;if(t-3.9<i/14*1.2)continue;coin(lerp(340+i*22,mx-90,u*u),lerp(GY-20-(i*67%180),my+(i%2?70:-70),u)-sin(u*PI)*60,24)}
  const hug=P(t,6.7,7.1);person(HERO,hx,GY+48,1.46,1,{t,look:.8,lean:-.2*pull*(1-hug)+.12*hug,tilt:.1*pull*(1-hug),feet:[[34,0],[-14+18*pull,0]],e:emo(t,[[0,'calm'],[2.4,'happy'],[4.4,'shock'],[6.3,'joy']]),hl:[lerp(34,96,pull),lerp(100,16,pull),P(t,3.9,4.6)],hr:[lerp(20,92,pull),lerp(100,34,pull),P(t,3.9,4.6)],lag:pull*.8});
  if(t>5.1&&t<6.9)for(let i=0;i<5;i++){const q=(t*1.6+i/5)%1;el(hx-30-q*110,GY+44-q*26,14+q*22,9+q*12,`rgba(210,180,140,${.6*(1-q)})`)}
 });grade(k,.4);
 // two tickets, the berth one grows on the spoken word
 const out=1-P(t,3.9,4.2),tk=(x,h,a,col,kk,n)=>{if(kk<=.02||out<=.02)return;c.save();c.translate(x,640);c.scale(kk,kk);c.globalAlpha=out;rr(-150,-h,300,h,18,'#fff6df',col,9);for(let i=0;i<h/44-1;i++){el(-150,-h+34+i*44,10,10,col);el(150,-h+34+i*44,10,10,col)}T('TICKET',0,-h+56,52,'#6b4a2a');T(a,0,-h+130,76,col);T('₹'.repeat(n),0,-h+208,n>1?96:52,'#c22338');c.restore()};
 tk(640,250,'SEAT','#2d6fb8',pop(t,.5),1);tk(990,250+190*P(t,2.2,2.8),'BERTH','#d8323f',pop(t,.9),t>2.3?3:1);if(t>2.5&&out>.5)plate(1500,330,pop(t,2.6),'COSTS MORE','#ffd34a',70)};
