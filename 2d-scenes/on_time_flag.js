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
const LINE={say:"a start exactly on time",who:'the owner and his driver',does:'waves the bus off the very second the clock shows ten',object:'station clock board',feels:'firm, happy',ideas:['he waves a green flag the second the board turns to X:X','a rocket countdown for the bus','a rooster crows at the bus door'],beats:[[1.4,'three changes'],[3.1,'board turns to X:X'],[3.9,'bus goes']]};
const DUR=5.16,SFX=[[1.4,587,.3,.03,9],[2.2,900,.08,.03,20],[2.7,900,.08,.03,20],[3.1,1175,.35,.035,8],[3.9,120,.7,.04,4]];
window.draw=t=>{const k=1,go=t>3.7?(t-3.7)**2*560:0,cam={x:960,y:-6,z:1.03+t*.01},on=t>=3.1;sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{ground(k);lamp(1720,k,t);sbus(1230+go,GY-6,1.12,'#e8ecf6',t,{roll:go/60,vib:t>3.2});if(go>2)dust(720+go,GY+10,t,6);
 const f=P(t,2.9,3.2),w=sin(t*14)*.35*f;person(HERO,330,GY+56,1.48,1,{t,look:.7,e:emo(t,[[0,'calm'],[1.4,'happy'],[3.1,'joy']]),hr:[lerp(60,84,f),lerp(60,-92,f)+w*30,1],hold:null});c.save();c.translate(330+84*1.48+10,GY+56-1.48*(315+92-w*30));c.rotate(-.2+w);ln([[0,20],[0,-170]],'#e8e8f0',10);poly([[4,-170],[170,-150+sin(t*12)*12],[160,-70+sin(t*12+1)*12],[4,-80]],'#2fc46b');c.restore()});grade(k,.35);
 fade(1-P(t,2.2,2.4),()=>plate(1150,330,pop(t,1.4),'3 CHANGES','#ffd34a',110));if(t>2.45){const q=pop(t,2.55);c.save();c.translate(1010,330);c.scale(q,q);rr(-260,-110,520,220,26,'#0b0f1c','#59607a',10);T(on?'10:00':'9:59',0,8,170,on?'#7dffb5':'#ff8a5a');c.restore()}};
