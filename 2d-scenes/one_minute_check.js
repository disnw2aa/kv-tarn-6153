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
const LINE={say:"look for the exit and the hammer before you sleep",who:'a passenger inside the bus',does:'looks for the exit and the hammer, then sleeps in peace',object:'emergency exit and hammer',feels:'careful, then peace',ideas:['her eyes and a torch find exit and hammer, then she sleeps','a treasure map leads to the exit','a checklist jumps out of the ticket'],beats:[[.6,'walks in'],[2.5,'clock shows 1 minute'],[4.6,'exit lights up'],[5.4,'hammer lights up'],[7.1,'lies down'],[8.7,'more than the ticket']]};
const DUR=10.66,SFX=[[2.5,900,.1,.03,18],[4.7,880,.3,.035,8],[5.4,988,.3,.035,8],[8.7,659,.5,.03,5]];
const SIS=make(LADY,{shirt:'#17a17a',wrap:'#e8a33b',border:'#a81526'});
window.draw=t=>{const lie=t>6.9,cam={x:key(t,[[0,900],[4.4,1000],[7,900],[10.6,860]]),y:key(t,[[0,-6],[7,10]]),z:key(t,[[0,1.02],[4.4,1.08],[7,1.04],[10.6,1.14]])};c.fillStyle='#120e22';c.fillRect(0,0,W,H);layer(cam,1,()=>{c.fillStyle=lg(0,0,0,GY,'#3a4a80','#24305c');c.fillRect(-600,-300,3400,GY+400);c.fillStyle='#1a2145';c.fillRect(-600,GY,3400,500);rr(-600,150,3400,26,0,'#ffe9b0');
 // window exit and hammer
 const ex=P(t,4.55,4.8),hm=P(t,5.35,5.6);c.save();c.translate(0,56);rr(1080,250,470,340,30,'#0f1530',mix('#59607a','#2fc46b',ex),16);rr(1104,274,422,292,18,lg(0,274,0,566,'#1b2a5c','#4a5a9a'));for(let i=0;i<3;i++)el(1130+((i*170-t*220)%420+420)%420,480,10,10,'#ffd98a');rr(1180,190,270,66,10,mix('#1f5a3a','#1f9d5a',ex));T('EXIT',1315,225,56,'#fff');if(ex>0){c.globalAlpha=ex*(.35+.25*sin(t*7));c.strokeStyle='#7dffb5';c.lineWidth=30;c.strokeRect(1066,236,498,368);c.globalAlpha=1}
 rr(1640,300,130,250,16,'#e9edf8',hm>0?'#ffd34a':'#8d99c4',10);rr(1696,350,20,170,8,'#d8323f');rr(1662,334,88,40,8,'#a81526');if(hm>0)fade(hm*(.6+.4*sin(t*7)),()=>{c.strokeStyle='#ffd34a';c.lineWidth=18;c.strokeRect(1622,282,166,286)});c.restore();
 // berth
 const by=GY-120;rr(80,by,900,60,14,'#59607a');rr(90,by-46,880,60,22,'#e9edf8');rr(110,by-104,180,76,30,'#fff');for(const x of[90,960])rr(x,150,14,by-100,0,'#8d99c4');
 if(!lie){const M=walk([[0,-120],[3.2,840],[6.6,860]],1.42);person(SIS,M.x(t),GY+54,1.42,1,{t,...M.gait(t),look:.8,gy:-.5*P(t,3.6,4.2),e:emo(t,[[0,'calm'],[4.6,'happy']]),hr:[92,-30,P(t,4.4,4.8)]})}
 else{person(SIS,740,by-64,1.32,1,{t,rot:-PI/2,noshadow:1,look:.2,e:emo(t,[[6.9,'happy'],[7.8,'sleep']]),feet:[[8,0],[-10,0]]});c.fillStyle=lg(0,by-120,0,by+30,'#d8565f','#a83348');c.beginPath();c.moveTo(500,by+30);c.quadraticCurveTo(490,by-120,580,by-126);c.quadraticCurveTo(820,by-150,950,by-60);c.lineTo(960,by+30);c.fill();for(let i=0;i<3;i++){const q=((t-7.8)*.45+i/3)%1;if(t>7.8){c.globalAlpha=1-q;T('z',330+q*80,by-170-q*170,60+q*40,'#fff');c.globalAlpha=1}}}});grade(1,.3);
 fade(1-P(t,4.3,4.5),()=>plate(560,290,pop(t,2.4),'ONE MINUTE','#ffd34a',110));plate(560,300,pop(t,8.6),'WORTH MORE','#7dffb5',84)};
