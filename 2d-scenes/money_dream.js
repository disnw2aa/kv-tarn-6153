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
const LINE={say:"the good monthly amount looks like a dream",who:'the owner',does:'leans back with his feet up while notes rain from the ceiling fan and a crown lands on him',object:'fan that throws notes, crown',feels:'joy',ideas:['the ceiling fan throws notes and a crown drops on his head','he swims in a tub of coins','his table turns into a throne'],beats:[[.6,'he counts'],[1.7,'number'],[2.8,'notes rain'],[4.7,'crown lands']]};
const DUR=7.25,SFX=[[1.7,587,.3,.03,9],[4.8,784,.4,.03,7]];
window.draw=t=>{const cam={x:key(t,[[0,900],[7.2,860]]),y:key(t,[[0,-10],[7.2,-30]]),z:key(t,[[0,1.05],[7.2,1.22]])};c.fillStyle='#120e22';c.fillRect(0,0,W,H);layer(cam,1,()=>{room(.35,{wall:'#f0c987',floor:'#9a5f3f',win:1420});
 ln([[900,-60],[900,250]],'#4a4f63',12);for(let i=0;i<4;i++){const a=t*(4+P(t,2.2,3)*8)+i*PI/2;c.save();c.translate(900,262);c.scale(1,.22);c.rotate(a);rr(0,-26,330,52,20,'#6d7490');c.restore()}el(900,262,46,24,'#4a4f63');
 table(980,GY+20,420,170,'#7a4a2c');stool(720,GY+50,1.5,'#6d3f26');
 const bob=sin(t*2.4)*4;person(HERO,720,GY+50,1.5,1,{t,sit:1,seat:92,look:.4,gy:-.5*P(t,2,2.6),lean:-.2*P(t,1.9,2.6),feet:[[lerp(60,196,P(t,1.9,2.6)),lerp(0,-122,P(t,1.9,2.6))],[lerp(40,176,P(t,1.9,2.6)),lerp(0,-124,P(t,1.9,2.6))]],e:emo(t,[[0,'calm'],[1.7,'happy'],[3,'joy']]),hl:[40,20,1-P(t,1.9,2.4)],hr:[50,24,1-P(t,1.9,2.4)]});
 if(t>4.3){const q=cl((t-4.3)/.5),y=lerp(120,GY-545,q*q)+(q>=1?abs(sin((t-4.8)*6))*-22*Math.exp(-(t-4.8)*3):0),x=lerp(650,646,q);c.save();c.translate(x,y+bob*.3);c.rotate(-.2);poly([[-70,40],[-84,-40],[-40,0],[0,-62],[40,0],[84,-40],[70,40]],'#ffcf33');rr(-72,30,144,22,6,'#e39a10');for(const g of[-44,0,44])el(g,41,8,8,'#d8323f');c.restore()}
 if(t>2.3)for(let i=0;i<26;i++){const a=2.3+i*.17,u=(t-a)/2.3;if(u<0||u>1)continue;const s=sin(i*7.3);note(900+s*(120+u*820),270+u*u*680,sin(t*3+i)*1.2,1.35)}});grade(.4,.45);plate(1330,470,pop(t,1.7),'₹2 LAKH','#ffd34a',118);if(t>1.95)T('PER MONTH',1330,600,66,'#fff','center',11)};
