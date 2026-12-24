const DUR=11, SFX=[[2.2,330,.3,.03,12],[3.4,311,.3,.03,12],[4.6,294,.3,.03,12],[5.8,262,.3,.03,12],[8.6,196,1,.03,4]];
const EAT=[2.2,3.4,4.6,5.8];
function apple(x,y){el(x-18,y,42,48,'#d62828');el(x+18,y,42,48,'#e5383b');ln([[x,y-40],[x+6,y-72]],'#5a3b2a',9);el(x+28,y-64,22,11,'#52b788',-.4)}
function milk(x,y){rr(x-38,y-80,76,140,12,'#f1faff','#457b9d',5);poly([[x-38,y-80],[x-20,y-115],[x+20,y-115],[x+38,y-80]],'#a8dadc');rr(x-38,y-30,76,46,0,'#457b9d')}
function oil(x,y){rr(x-36,y-70,72,130,22,'#ffc43d','#a86d08',5);rr(x-16,y-108,32,44,6,'#ffc43d','#a86d08',5);rr(x-20,y-124,40,22,5,'#d62828')}
function rice(x,y){el(x,y+10,66,62,'#e9d8a6');rr(x-30,y-78,60,38,10,'#e9d8a6');ln([[x-38,y-46],[x+38,y-46]],'#9b2226',10);el(x,y+14,26,26,'#fff')}
function bread(x,y){rr(x-62,y-50,124,100,40,'#d99c5b','#8a5a2b',6);for(const d of[-28,8,44])ln([[x+d,y-38],[x+d-18,y-8]],'#f3d19c',9)}
function eggs(x,y){rr(x-66,y+8,132,44,12,'#b08968');for(const d of[-40,0,40])el(x+d,y,22,30,'#fdf0d5')}
const ITEMS=[[apple,690,650],[milk,770,575],[oil,930,580],[rice,1100,590],[bread,880,660],[eggs,1100,650]];
const GONE=[[1,EAT[0]],[3,EAT[1]],[0,EAT[2]],[2,EAT[3]]];
window.draw=t=>{
cam=key(t,[[0,[960,620,1.18]],[2,[960,590,1.05]],[6.6,[960,580,1.05]],[8,[1420,470,1.3]],[8.8,[960,540,1]],[11,[960,540,1.03]]]);
const night=P(t,2,7);
layer(.3,()=>{const g=c.createLinearGradient(0,0,0,1080);g.addColorStop(0,'#2a9d8f');g.addColorStop(1,'#1d5c63');c.fillStyle=g;c.fillRect(-300,-300,2520,1700);
// window: days race past
rr(130,150,420,420,16,`rgb(${L(150,30,night)},${L(215,40,night)},${L(245,90,night)})`,'#f4ead5',20);const sx=200+((t*.55)%1)*320;el(sx,330-Math.sin(((t*.55)%1)*Math.PI)*110,42,42,'#ffe66d');ln([[340,160],[340,560]],'#f4ead5',14);ln([[140,360],[540,360]],'#f4ead5',14)});
layer(.7,()=>{rr(1500,180,300,300,22,'#fff','#264653',10);rr(1500,180,300,80,18,'#e63946');const yr=Math.min(10,1+Math.floor(P(t,1.8,7,x=>x)*9.99));txt('YEAR',1650,221,56,'#fff',1,'#7c1d25');txt(String(yr),1650,372,160,'#264653',1,'#fff')});
layer(1,()=>{rr(-300,830,2520,500,0,'#8a5234');rr(-300,815,2520,40,8,'#c68b59');
// basket back, items, basket front
el(930,700,330,80,'#7f4f24');
ITEMS.forEach(([f,x,y],i)=>{const g=GONE.find(q=>q[0]==i),k=g?P(t,g[1],g[1]+.6,x=>x):0;if(k>=1)return;c.save();c.translate(x,y-k*260);c.scale(1-k,1-k);c.rotate(k*2);f(0,0);c.restore();
if(k>0)for(let j=0;j<9;j++){const a=j*.7;el(x+Math.cos(a)*k*130,y-k*260+Math.sin(a)*k*130,12*(1-k),12*(1-k),'#fff4b8')}});
poly([[590,710],[1270,710],[1200,860],[660,860]],'#b5773a');for(let i=0;i<8;i++)ln([[620+i*85,718],[672+i*73,852]],'#8a5a2b',10);for(const y of[755,805])ln([[612,y],[1248,y]],'#d99c5b',9);rr(575,690,710,36,18,'#d99c5b','#8a5a2b',5);
// the note, with bites taken out of it
const shake=EAT.some(e=>t>e-.15&&t<e+.25)?Math.sin(t*70)*6:0;c.save();c.translate(1520+shake,690);c.rotate(-.06);EAT.forEach((e,i)=>{const k=P(t,e,e+.35,back);if(k<=0)return;const[bx,by]=[[200,-95],[-200,95],[200,95],[-200,-95]][i];
for(const[dx,dy,r]of[[0,0,44],[-36,10,24],[30,-16,24],[14,34,26]]){c.beginPath();c.rect(-400,-300,800,600);c.arc(bx+dx*Math.sign(-bx)*-1,by+dy,r*k,0,7);c.clip('evenodd')}});
rr(-200,-95,400,190,14,'#c9c5b1','#6b705c',8);rr(-172,-70,344,140,8,null,'#6b705c',4);txt('₹500',0,4,104,'#3a3d2f',1,'#e9e6d6');c.restore();
// the price bug
const stops=[[0,1900,900],[EAT[0],1720,610],[EAT[1],1320,760],[EAT[2],1715,775],[EAT[3],1330,605],[7.4,1530,560],[11,1530,560]];const[bx,by]=key(t,stops.map(s=>[s[0],[s[1],s[2]]]));const big=1+.22*EAT.filter(e=>t>e).length;
c.save();c.translate(bx,by+Math.sin(t*9)*5);c.scale(big,big);for(let i=4;i>=0;i--)el(i*30,Math.sin(t*10+i)*5,27,27,i%2?'#80b918':'#aacc00');el(-6,-6,31,31,'#aacc00');for(const d of[-16,6]){el(d,-16,10,11,'#fff');el(d-2,-15,5,6,'#111')}el(-6,8,14,8+6*Math.abs(Math.sin(t*14)),'#5a1a1a');ln([[-18,-34],[-28,-56]],'#55751a',6);ln([[4,-34],[14,-56]],'#55751a',6);c.restore();});
if(t<8.4)txt(t<2.2?'SAME ₹500 NOTE':'PRICE RISE IS EATING IT',960,100,100,'#fff',P(t,t<2.2?.2:2.2,t<2.2?.7:2.7,x=>x));
if(t>=8.8){txt('SAME ₹500.',960,110,120,'#fff',P(t,8.8,9.2,x=>x));txt('LESS FOOD.',960,260,150,'#ffd34a',P(t,9.4,9.8,x=>x))}
c.font='28px An';c.textAlign='right';c.fillStyle='#fff';c.fillText('ILLUSTRATIVE',1885,1055)}
