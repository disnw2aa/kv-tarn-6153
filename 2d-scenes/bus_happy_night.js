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
const LINE={say:"he is so happy about the monthly amount that he cannot sleep",who:'the owner',does:'lies wide awake and grins while little buses jump over his bed',object:'bed and jumping buses',feels:'joy',
 ideas:['little sleeper buses jump over the bed like counted sheep','the bed lifts off like a balloon full of notes','the ceiling fan throws notes instead of air'],beats:[[.3,'eyes open, first bus jumps'],[1.4,'second bus'],[2.6,'number glows, he laughs'],[3.4,'third bus']]};
const DUR=3.98,SFX=[[.5,523,.25,.03,9],[1.5,587,.25,.03,9],[2.5,659,.25,.03,9]];
window.draw=t=>{const cam={x:key(t,[[0,880],[4,940]]),y:-10,z:key(t,[[0,1.02],[2.2,1.1],[4,1.2]])};c.fillStyle='#120e22';c.fillRect(0,0,W,H);
 layer(cam,1,()=>{room(1,{wall:'#7f8fd6',floor:'#8a5a44',win:1480});const by=GY-90;
  rr(410,by-260,44,400,10,'#6d3f26');rr(1290,by-110,40,250,10,'#6d3f26');rr(430,by+30,880,74,10,'#83502f');rr(430,by-34,870,76,26,'#e9edf8');rr(455,by-96,190,80,34,'#fff');
  person(HERO,1092,by-74+abs(sin(t*5))*-6,1.42,1,{t,rot:-PI/2,noshadow:1,look:.5,gy:-.8,e:emo(t,[[0,'happy'],[.6,'joy']]),feet:[[8,0],[-10,0]]});
  c.fillStyle=lg(0,by-140,0,by+60,'#3f8fd8','#23589c');c.beginPath();c.moveTo(800,by+50);c.quadraticCurveTo(780,by-110,850,by-130+sin(t*3)*4);c.quadraticCurveTo(1100,by-150,1280,by-70);c.quadraticCurveTo(1312,by,1296,by+50);c.fill();for(let i=0;i<4;i++)ln([[868+i*96,by-100+i*8],[856+i*96,by+44]],'rgba(255,255,255,.18)',9);
  // buses jump over the bed one after another
  for(let i=0;i<4;i++){const u=(t-.05-i*1.0)/1.5;if(u<=0||u>=1.05)continue;const x=lerp(120,1760,u),y=by+30-sin(cl(u)*PI)*470;c.save();c.translate(x,y);c.rotate((u-.5)*.9);sbus(0,0,.31,['#e5484d','#2fa36b','#f0a22e','#8d4fd0'][i],t,{roll:t*14});c.restore()}
 });grade(1,.4);
 const k=pop(t,.35);if(k>0){c.save();c.globalAlpha=.55+.15*sin(t*5);el(1530,450,330,170,'rgba(255,214,90,.25)');c.restore();plate(1530,430,k*(1+.03*sin(t*6)),'₹9 LAKH','#ffd34a',100);T('PER MONTH',1530,550,60,'#fff','center',10)}};
