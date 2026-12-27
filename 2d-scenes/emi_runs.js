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
const LINE={say:"the business stops but the EMI keeps running",who:'the owner and a running EMI bill',does:'the EMI bill with legs runs laps while the bus is parked',object:'EMI bill with legs, parked bus',feels:'happy, calm, then worry',
 ideas:['an EMI bill with legs runs laps around the parked bus','a taxi meter keeps running on a bus without wheels','the bus sleeps and snores while the calendar eats notes'],beats:[[.9,'he holds the loan notes, smiles'],[3.0,'bus stands still, he sits down'],[4.5,'EMI bill runs past'],[6.2,'runs back, he wipes sweat']]};
const DUR=7.72,SFX=[[1.9,587,.3,.03,9],[4.5,700,.12,.03,20],[4.8,700,.12,.03,20],[5.1,700,.12,.03,20],[6.3,700,.12,.03,20],[6.6,700,.12,.03,20]];
function emi(x,y,s,d,t){c.save();c.translate(x,y);c.scale(s*d,s);el(0,4,90,12,'rgba(20,8,30,.3)');const p=t*15,b=abs(sin(p))*10;for(const q of[0,PI]){const a=sin(p+q);ln([[q?-14:14,-80-b],[(q?-14:14)+a*34,-42-b*.4-max(0,-cos(p+q))*16],[(q?-14:14)+a*60-10,-8-max(0,cos(p+q))*30]],q?'#a01828':'#d8323f',17);el((q?-14:14)+a*60+2,-4-max(0,cos(p+q))*30,22,10,'#1c1216')}
 c.translate(0,-80-b);c.rotate(.13);poly([[-84,8],[-84,-226],[84,-226],[84,8],[56,-8],[28,8],[0,-8],[-28,8],[-56,-8]],'#fff6df');ln([[-84,8],[-84,-226],[84,-226],[84,8]],'#d8323f',8);c.save();c.scale(d,1);T('EMI',0,-180,76,'#d8323f');c.restore();for(const q of[-26,30]){el(q,-112,16,19,'#fff');ln([[q-18,-140+(q<0?0:8)],[q+16,-134-(q<0?-8:8)]],'#1c1216',8);el(q+6,-110,8,9,'#1a1012')}c.strokeStyle='#5d1420';c.lineWidth=8;c.beginPath();c.arc(4,-84,26,.2,PI-.3);c.stroke();ln([[84,-110],[126,-90+sin(p)*24]],'#d8323f',14);ln([[-84,-110],[-120,-80-sin(p)*24]],'#d8323f',14);c.restore()}
window.draw=t=>{const k=key(t,[[0,.4],[2.6,.45],[7.7,.72]]),cam={x:key(t,[[0,620],[2.2,660],[3.1,980],[7.7,960]]),y:key(t,[[0,-60],[2.2,-60],[3.1,-10]]),z:key(t,[[0,1.38],[2.2,1.42],[3.1,1.02],[7.7,1.08]])};
 sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{palm(1840,GY-20,1.05,t,k);ground(k);
  const x1=key(t,[[4.35,-260],[5.75,2150]],x=>x),x2=key(t,[[5.75,2150],[7.7,-120]],x=>x);if(t>5.75)0;
  sbus(1240,GY+24,1.0,'#2fa36b',t,{lit:.1,sleep:0});for(let i=0;i<3;i++){const u=((t-3)*.5+i/3)%1;if(t>3){c.globalAlpha=(1-u)*.9;T('z',1500+u*90+i*16,GY-380-u*150,60+u*40,'#fff','center',10);c.globalAlpha=1}}
  const s=P(t,2.8,3.2);if(s>.3)stool(560,GY+56,1.35);person(HERO,560,GY+56,1.46,1,{t,sit:s,seat:92,look:.6,e:emo(t,[[0,'happy'],[1.6,'joy'],[3,'soft'],[4.6,'shock'],[6,'worry']]),hl:t<2.8?[74,-10,P(t,.2,.6)*(1-P(t,2.5,2.8))]:[lerp(40,30,P(t,6.2,6.5)),lerp(90,-52,P(t,6.2,6.5)),1],hold:t<2.7?notes:null,sweat:t>5.9?t:undefined});
  if(t<5.75)emi(x1,GY+130,1.12,1,t);else emi(x2,GY+130,1.12,-1,t);
 });grade(k,.35);const o=1-P(t,2.5,2.8);if(o>.02){c.save();c.globalAlpha=o;plate(1450,300,pop(t,.95),'LOAN IS FINE','#7dffb5',96);c.restore()}
 plate(650,330,pop(t,3.15),'BUS STOPS','#8fd6ff',84);plate(1270,330,pop(t,4.6),'EMI RUNS!','#ff7a86',92)};
