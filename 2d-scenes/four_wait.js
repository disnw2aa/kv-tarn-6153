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
const LINE={say:"the money left has to feed four who wait in a line",who:'the owner and four who wait',does:'he holds the last notes while four line up with open hands',object:'the last bundle of notes',feels:'soft smile, then worry',
 ideas:['four line up with open hands, the last one is a phone with legs','a cake with 19 candles and four people with knives','four taps open in his money tank'],beats:[[1.0,'he counts what is left'],[3.0,'driver steps in'],[3.7,'toll'],[4.2,'tax'],[4.8,'the app phone walks in'],[5.7,'all stretch out hands']]};
const DUR=6.66,SFX=[[1.0,587,.3,.03,9],[3.1,392,.25,.035,9],[3.7,370,.25,.035,9],[4.2,349,.25,.035,9],[4.75,330,.25,.035,9]];
const DRV=make(YOUTH,{shirt:'#b99a5a',pants:'#6d5a35',must:1}),TOL=make(MAN,{shirt:'#f0a22e',pants:'#2b3350',skin:'#a4633d',L:84}),TAX=make(OFFICE,{must:1,shirt:'#e9edf8'});
window.draw=t=>{const k=.95,cam={x:key(t,[[0,560],[2.4,620],[3.3,960],[6.7,985]]),y:key(t,[[0,-70],[2.4,-70],[3.3,-6]]),z:key(t,[[0,1.42],[2.4,1.36],[3.3,1.0],[6.7,1.06]])};
 sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{ground(k);sbus(330,GY-6,.86,'#2fa36b',t,{});lamp(1050,k,t);
  const Q=[[DRV,3.05,860],[TOL,3.65,1120],[TAX,4.15,1380]],ask=P(t,5.5,5.8);
  Q.forEach(([B,a,x],i)=>{const M=walk([[a-.9,2300],[a+.15,x]],1.4);if(t>a-.9)person(B,M.x(t),GY+50,1.4,-1,{t:t+i,...M.gait(t),look:.8,e:emo(t,[[0,'calm'],[5.4,'happy']]),hr:[92,30+sin(t*5+i)*8,ask]})});
  {const a=4.7,x=key(t,[[a-.7,2300],[a+.25,1650]],q=>q),w=t<a+.25?1:0,p=x/38;if(t>a-.7){el(x,GY+54,80,12,'rgba(20,8,30,.3)');for(const q of[0,PI]){const u=sin(p+q)*w;ln([[x+(q?16:-16),GY-60],[x+(q?16:-16)+u*36,GY+40-max(0,cos(p+q))*w*24]],'#11131f',17);el(x+(q?16:-16)+u*36-8,GY+46-max(0,cos(p+q))*w*24,22,10,'#d8323f')}const b=w*abs(sin(p))*8+sin(t*3)*3;rr(x-88,GY-350-b,176,296,26,'#11131f');rr(x-76,GY-334-b,152,264,14,'#e5484d');for(const q of[-30,30]){el(x+q-6,GY-250-b,18,21,'#fff');el(x+q-12,GY-248-b,9,10,'#1a1012')}c.strokeStyle='#fff';c.lineWidth=9;c.beginPath();c.arc(x-6,GY-200-b,30,.2,PI-.2);c.stroke();ln([[x-86,GY-170-b],[x-86-70*ask-14,GY-150-b-50*ask]],'#11131f',17)}}
  person(HERO,560,GY+52,1.48,1,{t,look:.7,e:emo(t,[[0,'soft'],[1.0,'happy'],[3.1,'calm'],[4.3,'worry'],[5.6,'shock']]),hl:[lerp(66,34,ask),lerp(28,64,ask),1],hr:[lerp(60,44,ask),lerp(50,70,ask),1],hold:notes,lean:-.1*ask,sweat:t>4.8?t:undefined});
 });grade(k,.32);
 const o=1-P(t,2.6,2.9);if(o>.02){c.save();c.globalAlpha=o;plate(1500,320,pop(t,.55),'LEFT','#8fd6ff',84);plate(1500,480,pop(t,1.05),'MONEY LEFT','#7dffb5',112);c.restore()}
 [['DRIVER',3.1,832,'#ffd34a'],['TOLL',3.7,1106,'#ff9f43'],['TAX',4.2,1378,'#8fd6ff'],['APP',4.75,1662,'#ff7a86']].forEach(([s,a,x,col])=>plate(x,258,pop(t,a),s,col,72,250))};
