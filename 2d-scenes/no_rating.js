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
const LINE={say:"a new name without ratings, people scroll past",who:'a thumb scrolling a phone',does:'scrolls past the bus because its stars are empty',object:'booking list on a phone',feels:'sad',ideas:['a thumb scrolls past our bus because its stars are empty','the bus wears an invisible cloak','a beauty contest where nobody votes'],beats:[[.8,'X people'],[2.1,'X people'],[4.6,'bus shines'],[5.8,'phone list'],[7.6,'empty stars']]};
const DUR=8.6,SFX=[[.8,392,.25,.03,9],[2.1,330,.25,.03,9],[7.6,220,.5,.04,5]];
window.draw=t=>{const k=.95,cam={x:960,y:-6,z:key(t,[[0,1.02],[5.6,1.1]])};sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{ground(k);lamp(260,k,t);sbus(1040,GY+30,1.2,'#e8ecf6',t,{sleep:0,lit:.55});const n=t<2.1?10:8;for(let i=0;i<n;i++){const b=[MAN,YOUTH,LADY,OFFICE,PAX][i%5];}
 person(HERO,300,GY+50,1.4,1,{t,look:.7,e:emo(t,[[0,'worry'],[2.1,'sad'],[4.6,'calm']]),hl:[40,60,1]});if(t>4.3&&t<5.6)for(let i=0;i<5;i++)star(560+i*230,350+sin(i*3)*70+90,30*abs(sin(t*5+i)),'#fff6c8')});grade(k,.4);
 const o=1-P(t,5.4,5.6);fade(o,()=>{plate(820,300,pop(t,.8),'12 NOW','#ffd34a',110);plate(1240,300,pop(t,2.1),'9 NOW','#ff8a94',110)});
 const q=P(t,5.4,5.8);if(q>0){fade(q*.75,()=>{c.fillStyle='#070a1c';c.fillRect(0,0,W,H)});const sc=key(t,[[5.9,0],[7.3,150]]);scr(960,630,1080,760,.4+.6*q,()=>{c.fillStyle='#eef1f8';c.fillRect(-540,-380,1080,760);[['BUS 1',4.5,'#2f7fd1'],['BUS 2',4,'#d8323f'],['BUS 3',4.5,'#2fa36b'],['OUR BUS',0,'#8d93a6']].forEach(([s,r,col],i)=>{const y=-250+i*185-sc*.6;rr(-500,y-78,1000,158,22,'#fff',i==3&&t>7.4?'#d8323f':'#d5daea',i==3&&t>7.4?10:4);rr(-470,y-42,150,84,14,col);for(let j=0;j<3;j++)rr(-458+j*44,y-26,34,32,5,'#dff1ff');T(s,-290,y+2,62,'#1b1d2e','left');for(let j=0;j<5;j++)star(180+j*70,y,31,j+.5<r+.01?'#ffb52e':'#d3d8e6')});});
  const ty=key(t,[[5.9,900],[7.2,720]]);el(1640,ty+120,70,150,'#b9744a',-.5);el(1590,ty+20,44,52,'#c98556',-.5)}};
