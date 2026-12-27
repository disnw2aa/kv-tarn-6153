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
const LINE={say:"officers let the right ones pass and fine the others",who:'a transport officer',does:'lets the right buses pass and stops the others with his paddle',object:'STOP paddle, fine slips, buses',feels:'calm, strict',ideas:['the officer lets green buses pass and stops others while slips pile up','a claw machine picks buses','a referee shows a red card'],beats:[[.6,'buses pass with a tick'],[4.4,'STOP'],[6.4,'1500'],[8.8,'fine slips'],[10.8,'X lakh']]};
const DUR=11.96,SFX=[[.9,784,.2,.025,10],[2.4,784,.2,.025,10],[4.5,196,.5,.05,5],[6.6,523,.4,.03,6],[10.8,110,.6,.05,5]];
window.draw=t=>{const k=1,cam={x:960,y:-6,z:1.01+t*.004};sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{ground(k);lamp(1750,k,t);
 const pass=(a,col,ok)=>{const u=t-a;if(u<0||u>4)return;const x=-700+u*980;sbus(x,GY-30,.82,col,t,{roll:x/50});if(ok&&x>300){const q=pop(t,a+1.1);c.save();c.translate(x,GY-440);c.scale(q,q);el(0,0,62,62,'#2fc46b');ln([[-28,2],[-8,24],[30,-22]],'#fff',15);c.restore()}};pass(0,'#2f7fd1',1);pass(1.5,'#2fa36b',1);
 if(t>3.6){const x=key(t,[[3.6,-700],[4.9,560],[12,570]],q=>1-(1-q)**3);sbus(x,GY-30,.95,'#d8323f',t,{roll:x/50})}
 const st=P(t,4.2,4.5);person(OFFC,1330,GY+60,1.5,-1,{t,look:.8,e:emo(t,[[0,'happy'],[4.2,'angry'],[8.8,'calm']]),hr:[lerp(60,96,st),lerp(80,-10,st),1],hl:t>7.6?[60,40+sin(t*9)*5,1]:null});cap(1322,GY+60-1.5*404,1.5,-1);
 if(st>.1){const x=1330-96*1.5-12,y=GY+60-1.5*(315-0)+10;ln([[x,y+60],[x,y-70]],'#e8e8f0',14);c.save();c.translate(x,y-150);c.scale(st,st);const p=[];for(let i=0;i<8;i++)p.push([cos(i*PI/4+PI/8)*100,sin(i*PI/4+PI/8)*100]);poly(p,'#fff');poly(p.map(q=>[q[0]*.9,q[1]*.9]),'#d8323f');T('STOP',0,4,74,'#fff');c.restore()}
 if(t>7.6)for(let i=0;i<min(16,floor((t-7.6)*6));i++){const u=cl((t-7.6-i/6)/.4);c.save();c.translate(lerp(1290,1560+(i%2)*10,u),lerp(GY-260,GY+30-i*14,u*u));c.rotate(.05*(i%3-1));rr(-72,-14,144,26,4,'#fffbe8','#c9b98a',3);rr(-60,-6,60,8,2,'#d8323f');c.restore()}});grade(k,.35);
 fade(1-P(t,4,4.2),()=>plate(700,272,pop(t,2.4),'FAIR PRICE','#7dffb5',92));const n=floor(1500*io(cl((t-5.4)/1.4)));fade(1-P(t,10.3,10.5),()=>{if(t>5.4)plate(620,276,pop(t,5.4),n.toLocaleString('en-IN')+' BUS','#ffd34a',96)});plate(560,276,pop(t,10.7),'FINE ₹10 LAKH','#ff8a94',96)};
