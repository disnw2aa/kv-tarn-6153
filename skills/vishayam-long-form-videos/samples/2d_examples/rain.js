const DUR=11, SFX=[[9,523,.6,.022,6],[9.4,784,.6,.022,6]];

function cloudB(x,y,s,col){for(const[dx,dy,r]of[[-150,20,80],[-60,-30,115],[60,-20,100],[150,25,75],[0,35,110]])el(x+dx*s,y+dy*s,r*s,r*s*.8,col)}
const mix=(a,b,k)=>'rgb('+a.map((v,i)=>Math.round(L(v,b[i],k))).join(',')+')';
function hut(x,y,s,lit){rr(x-90*s,y-120*s,180*s,120*s,6,'#e8c39a');poly([[x-120*s,y-115*s],[x,y-215*s],[x+120*s,y-115*s]],'#a4472f');rr(x-22*s,y-70*s,44*s,70*s,4,'#5a3422');rr(x+40*s,y-85*s,32*s,30*s,3,lit?'#ffd96b':'#6b4a3a')}
window.draw=t=>{const storm=P(t,1.5,3.5)*(1-P(t,7,8.5)),green=P(t,4,8);
cam=key(t,[[0,[900,540,1.05]],[2,[930,530,1.05]],[4,[960,540,1]],[5.6,[860,640,1.12]],[7.6,[1010,660,1.15]],[9,[1420,740,1.55]],[11,[1440,740,1.62]]]);
const g=c.createLinearGradient(0,0,0,800);g.addColorStop(0,mix([95,170,235],[40,48,78],storm));g.addColorStop(1,mix([250,220,170],[105,118,145],storm));c.fillStyle=g;c.fillRect(0,0,W,H);
layer(.2,()=>{el(300,170,90,90,`rgba(255,225,120,${1-storm})`);poly([[-300,800],[180,330],[430,520],[720,250],[1120,620],[1500,380],[2200,800]],mix([120,140,185],[62,70,100],storm))});
layer(.5,()=>{c.beginPath();c.moveTo(-300,900);for(let x=-300;x<=2220;x+=40)c.lineTo(x,640+Math.sin(x/260)*55);c.lineTo(2220,900);c.fillStyle=mix([176,156,90],[70,140,75],green);c.fill();palm(200,720,.9,t);palm(1780,730,1,t)});
layer(1,()=>{c.fillStyle=mix([190,145,92],[96,140,66],green);c.fillRect(-300,760,2520,600);
// lake
const lv=P(t,4,7);el(620,900,430,100,'#7a5537');el(620,900+40*(1-lv),400*(.45+.55*lv),82*(.35+.65*lv),mix([80,150,200],[50,120,180],storm));
for(let i=0;i<8;i++){const q=(t*.8+i*.13)%1;if(t>3.4&&t<8){c.strokeStyle=`rgba(220,245,255,${1-q})`;c.lineWidth=3;c.beginPath();c.ellipse(620+Math.sin(i*9)*260*lv,905+Math.cos(i*5)*35*lv,60*q,14*q,0,0,7);c.stroke()}}
hut(1120,790,1,storm>.4);hut(1660,800,1.15,storm>.4);
// pipe and tap
ln([[900,930],[1200,960],[1400,960],[1400,840]],'#7d8794',26);const fl=P(t,7,8.6);if(fl>0&&fl<1){const p=[[900,930],[1200,960],[1400,960],[1400,840]],i=Math.min(2,Math.floor(fl*3)),k=fl*3-i;el(L(p[i][0],p[i+1][0],k),L(p[i][1],p[i+1][1],k),16,16,'#7fd3ff')}
ln([[1400,840],[1460,840],[1460,862]],'#7d8794',22);rr(1385,800,30,34,6,'#d62828');
const pf=P(t,8.6,10.4);if(t>8.6&&pf<1)ln([[1460,875],[1460,955]],'#7fd3ff',13);
el(1460,975,58,52,'#c9773a');rr(1432,915,56,22,8,'#c9773a');el(1460,918,30,8,pf>.95?'#7fd3ff':'#5a3019');
person(1570,1010,.72,{t,shirt:'#c1121f',apron:'#f4a261',pants:'#6a1b4d',skin:'#b9774e',hands:t>10.4?[[-105,-330],[105,-330]]:[[-120,-110],[60,-140]]});
// kids running in the rain
const rk=P(t,3,6.6,x=>x);if(t>3&&rk<1)person(L(-150,1250,rk),1040,.55,{t,walk:1,shirt:'#ffb703',pants:'#234',skin:'#8d5434',hands:[[-110,-320],[110,-320]]});
for(let i=0;i<26;i++){const x=(i*149)%1900,y=800+(i*83)%260;if(Math.hypot((x-620)/430,(y-900)/105)>1.1)ln([[x,y],[x-6,y-26*green],[x+8,y-6]],'#3f8a3d',5)}
// clouds
const cx=L(1900,0,P(t,0,3.5));cloudB(cx+500,190,1.25,mix([255,255,255],[86,94,120],storm));cloudB(cx+1150,150,1,mix([240,244,255],[70,78,104],storm));cloudB(cx+60,260,.8,mix([255,255,255],[96,104,130],storm));});
const r=P(t,2.8,3.6)*(1-P(t,7,8));if(r>0){c.strokeStyle=`rgba(210,232,255,${.55*r})`;c.lineWidth=3;c.beginPath();for(let i=0;i<320;i++){const x=(i*137.5+t*260)%2200-100,y=(i*89+t*1500)%1150-60;c.moveTo(x,y);c.lineTo(x-9,y+44)}c.stroke()}
if(t>3.1&&t<3.3){c.fillStyle='rgba(255,255,255,.16)';c.fillRect(0,0,W,H);ln([[1350,0],[1290,210],[1350,220],[1240,470]],'#fff',10)}
[[.2,2.6,'MONSOON ARRIVES'],[3.6,6.8,'THE LAKE FILLS UP'],[7,8.8,'PIPED TO THE VILLAGE'],[9.2,11,'WATER AT HOME']].forEach(([a,b,s])=>{if(t>=a&&t<b)txt(s,960,110,96,'#fff',P(t,a,a+.5,x=>x))})}

