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
const LINE={say:"he goes down from the costly one to the one he can pay for",who:'the owner',does:'walks down big steps from the costly bus to the cheaper one',object:'two buses with price boards on steps',feels:'sad, then happy',
 ideas:['he walks down giant steps, the price falls with every step','a lift with a rupee meter instead of floor numbers','he trades a golden crown for a cap'],beats:[[.5,'looks back at the costly bus'],[1.8,'starts down the steps'],[3.7,'36 berths lights up'],[6.2,'72 lakh board drops']]};
const DUR=7.5,SFX=[[2.0,392,.25,.03,9],[2.6,349,.25,.03,9],[3.2,330,.25,.03,9],[6.3,660,.4,.04,7]];
window.draw=t=>{const k=.35,cam={x:key(t,[[0,760],[1.6,800],[4.4,1080],[7.5,1140]]),y:key(t,[[0,-30],[4.4,-6]]),z:key(t,[[0,1.06],[1.6,1.06],[4.6,1.0],[7.5,1.05]])};
 sky(k,cam,t);layer(cam,.35,()=>far(k,-500,24));layer(cam,1,()=>{ground(k);const S=[[-500,1180,650],[680,140,710],[820,140,770],[960,140,835]];S.forEach(([x,w,y],i)=>{rr(x,y,w,GY+60-y,0,lg(0,y,0,GY,['#e8b04a','#d99a5a','#c98a6a','#b57a72'][i],'#7a4a4a'));rr(x,y,w+10,20,6,'#fff0c8')});
  sbus(200,650,.72,'#c9ced9',t,{});sbus(1610,GY+34,.92,'#2fa36b',t,{});
  const pts=[[1.7,560],[2.1,720],[2.6,860],[3.1,1000],[3.7,1130],[7.5,1140]],x=key(t,[[0,690],...pts.map((p,i)=>[p[0],[600+90,730,870,1010,1110,1118][i]])],q=>q),ys=key(t,[[1.7,650],[2.0,710],[2.35,710],[2.55,770],[2.9,770],[3.1,835],[3.35,835],[3.65,GY+44]]);
  const w=P(t,1.6,1.8)*(1-P(t,3.7,3.95));person(HERO,x,ys,1.18,t<1.4?-1:1,{t,walk:w*.8,ph:x/210,look:.7,e:emo(t,[[0,'sad'],[1.7,'soft'],[3.8,'happy'],[6.3,'joy']]),hl:t>4.2?[78,10,P(t,4.2,4.6)]:null,lag:w*.6});
 });grade(k,.35);
 const f=1-P(t,3.0,3.4);if(f>.02){c.save();c.globalAlpha=f;plate(400,290,pop(t,.25),'₹1 CRORE','#ff7a86',96);c.restore()}
 plate(1500,290,pop(t,3.75),'SAME 40 BERTHS','#7dffb5',80);plate(1500,450,pop(t,6.15),'₹60 LAKH','#ffd34a',116)};
