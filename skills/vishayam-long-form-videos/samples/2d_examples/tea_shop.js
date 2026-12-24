const DUR=15, SFX=[[4.8,1568,.25,.02,18],[8.9,196,.4,.05,9],[13.5,784,1,.04,4]];
const JAR=[1300,880];
function jar(t,fill,glow){const[x,y]=JAR;if(glow>0){const g=c.createRadialGradient(x,y-120,20,x,y-120,420);g.addColorStop(0,`rgba(255,214,70,${.75*glow})`);g.addColorStop(1,'rgba(255,214,70,0)');c.fillStyle=g;c.fillRect(x-420,y-540,840,840)}
el(x,y+10,145,22,'rgba(0,0,0,.3)');rr(x-125,y-270,250,280,50,'rgba(200,232,255,.30)');c.save();c.beginPath();c.roundRect(x-117,y-262,234,264,44);c.clip();
const n=Math.round(fill*95);for(let i=0;i<n;i++){const col=i%7,row=Math.floor(i/7);coin(x-99+col*33+(row%2)*12-6,y-14-row*19+((i*37)%7),24,((i*13)%10)*.08)}c.restore();
rr(x-125,y-270,250,280,50,null,'rgba(255,255,255,.9)',7);rr(x-105,y-300,210,36,12,'#b8422e','#7c2417');ln([[x-95,y-225],[x-100,y-120],[x-95,y-50]],'rgba(255,255,255,.55)',14)}
function bg(t){const eve=P(t,12,13.5);layer(0,()=>{const g=c.createLinearGradient(0,0,0,760);g.addColorStop(0,'#3a3f87');g.addColorStop(.55,'#e9756b');g.addColorStop(1,'#ffd08a');c.fillStyle=g;c.fillRect(-300,-300,2520,1500);const sy=L(620,400,P(t,0,12));el(1520,sy,180,180,'rgba(255,230,160,.25)');el(1520,sy,95,95,'#ffe9ad');
for(let i=0;i<5;i++){const x=(i*470+t*14)%2500-250,y=120+(i*67)%180;for(const[dx,dy,r]of[[0,0,46],[50,-16,58],[105,4,40]])el(x+dx,y+dy,r*1.3,r*.7,'rgba(255,225,215,.55)')}
for(let i=0;i<5;i++){const x=(t*60+i*70)%2300-100,y=230+i*22+Math.sin(t*2+i)*8,f=Math.sin(t*9+i)*12;ln([[x-18,y-f],[x,y],[x+18,y-f]],'#4a2d52',4)}});
layer(.25,()=>{for(let i=0;i<11;i++){const x=-200+i*220,h=170+(i*83)%150;rr(x,700-h,190,h+60,8,i%2?'#9a5872':'#8b4c6c');for(let a=0;a<3;a++)for(let b=0;b<2;b++)rr(x+24+a*55,730-h+b*60,30,36,4,(i+a+b)%3?'#ffd991':'#6d3c5c')}
for(let k=0;k<6;k++){const w=230-k*30;rr(330-w/2,620-k*58,w,62,6,k%2?'#7a3f64':'#874871')}el(330,285,26,38,'#ffd34a')});
layer(.55,()=>{rr(-300,700,2520,90,0,'#6f5160');palm(130,780,1.15,t);palm(1790,790,1.3,t);for(let i=0;i<3;i++){const x=(i*900+t*150)%2700-400;rr(x,690,200,62,26,i%2?'#2f8f83':'#d8a02c');rr(x+40,655,110,50,22,i%2?'#38a596':'#efb63d');for(const d of[45,160]){el(x+d,752,24,24,'#222');el(x+d,752,9,9,'#bbb')}}});}
function ground(){const g=c.createLinearGradient(0,790,0,1080);g.addColorStop(0,'#b98a6a');g.addColorStop(1,'#6e4a3c');c.fillStyle=g;c.fillRect(-300,780,2520,600);c.fillStyle='rgba(60,30,20,.25)';for(let i=0;i<60;i++)el((i*191)%2200-100,810+(i*67)%260,12,4,'rgba(60,30,20,.25)')}
function stallBack(t){rr(120,250,22,600,8,'#6b3f28');rr(758,250,22,600,8,'#6b3f28');rr(140,330,620,340,6,'#2e6f6a');for(let i=0;i<8;i++){rr(175+i*72,375,52,70,12,['#e9b44c','#c8553d','#f4ead5','#8fb339'][i%4]);rr(183+i*72,362,36,16,4,'#d8d8d8')}ln([[160,450],[745,450]],'#4a2c1c',12)}
function stallFront(t){const top=[];for(let i=0;i<8;i++){const x=80+i*92;poly([[x+20,190],[x+112-20*(i/7),190],[x+104,292],[x+12,292]],i%2?'#f7efe0':'#d94f3d');el(x+58,292,46,28+Math.sin(t*3+i)*3,i%2?'#f7efe0':'#d94f3d')}
rr(230,140,440,78,14,'#ffd34a','#7c2417',8);txt('TEA KADAI',450,181,54,'#7c2417',1,'#ffd34a');
rr(100,640,700,240,18,'#8a5234','#4f2b1a',8);for(let i=0;i<5;i++)rr(130+i*132,690,112,160,10,'#a0613d');rr(80,615,740,42,14,'#d9a066');
rr(660,440,110,180,26,'#c9ced6','#7d848f');el(715,440,55,16,'#e9ecf0');rr(700,405,30,30,8,'#7d848f');rr(752,545,45,16,6,'#7d848f');steam(715,400,t,3);
for(let i=0;i<4;i++){glass(150+i*52,617,1)}steam(225,550,t+.4,2,.6)}
function master(t){if(t>12.3)return;const mood=t>8.3&&t<12.6?-1:1;const pour=t<8;const k=(Math.sin(t*4.2)+1)/2;
const hands=pour?[[-110+10*k,-290-90*k],[105,-150+55*k]]:(t>12.8?[[-105,-330-20*Math.sin(t*8)],[105,-330+20*Math.sin(t*8)]]:[[-40,-170],[40,-170]]);
person(440,700,1.05,{t,shirt:'#f4ead5',pants:'#345',skin:'#a9653f',apron:'#2e86ab',must:true,mood,hands});
if(pour){const a=[440+hands[0][0]*1.05,700+hands[0][1]*1.05],b=[440+hands[1][0]*1.05,700+hands[1][1]*1.05];ln([[a[0]+12,a[1]],[(a[0]+b[0])/2+40,a[1]+10],[b[0],b[1]-32]],'#c77b33',11);ln([[a[0]+12,a[1]],[(a[0]+b[0])/2+40,a[1]+10],[b[0],b[1]-32]],'#f0b56b',4);
for(const h of[a,b]){rr(h[0]-28,h[1]-36,56,44,8,'#d5dae2','#7d848f',4)}for(let i=0;i<5;i++){const q=(t*3+i/5)%1;el(b[0]+Math.sin(i*9)*40*q,b[1]-40-30*Math.sin(q*3),5*(1-q),5*(1-q),'#d9954f')}}}
const CUST=[[930,'#e76f51','#264653',1.0,0,'#8d5434'],[1070,'#6a4c93','#333',1.9,2,'#b9774e'],[870,'#2a9d8f','#5b3a29',2.8,4,'#9c6040']];
function customers(t){CUST.forEach(([x,sh,pa,st,ph,sk],i)=>{const k=P(t,st,st+1.9,out),leave=P(t,7.6+i*.15,9.4+i*.15);const px=L(2150+i*90,x+i*20,k)+leave*1300,walk=(k<1&&t>st)||(leave>0&&leave<1)?1:0;if(t<st||leave>=1)return;const sip=walk?0:(Math.sin(t*2.2+i*2)>.3?1:0);
const y=880+i*28;person(px,y,.93,{t,walk,ph,shirt:sh,pants:pa,skin:sk,mood:1,hair:i==1?'#3a2618':'#1d130f',hands:[[-86,-135],sip?[28,-288]:[82,-180]]});glass(px+(sip?28:82)*.93,y-(sip?270:172)*.93,.85,.8);if(!walk)steam(px+80,y-240,t+i,2,.45)})}
// coins fly on an arc
function fly(t,from,to,t0,n,gap,dur,arc){for(let i=0;i<n;i++){const k=(t-t0-i*gap)/dur;if(k<=0||k>=1)continue;const e=io(k);coin(L(from[0],to[0],e),L(from[1],to[1],e)-Math.sin(e*Math.PI)*arc,22,t*14+i);el(L(from[0],to[0],e-.05),L(from[1],to[1],e-.05)-Math.sin((e-.05)*Math.PI)*arc,8,8,'rgba(255,220,90,.45)')}}
// costs walk in, take coins, walk away
const COST=[['MILK',1200,8.3,'can'],['TEA + SUGAR',500,9.2,'sack'],['GAS',350,10.1,'gas'],['RENT',400,11.0,'rent']];
const LEAVE=12.4;
function costs(t){COST.forEach(([name,v,st,kind],i)=>{const k=P(t,st,st+.75,out),lv=P(t,LEAVE+i*.08,LEAVE+1.1+i*.08);if(t<st||lv>=1)return;const x=L(2200,[1530,1720,1600,1770][i],k)+lv*900,y=[900,950,1035,1050][i],walk=k<1||lv>0?1:0;
const o={t,walk,ph:i,shirt:['#3d7ea6','#b5651d','#c1121f','#4b3f72'][i],pants:'#2b2d42',skin:['#8d5434','#b9774e','#9c6040','#d09a70'][i],mood:1,must:kind=='rent',hands:[[-90,-190],[60,-190]]};person(x,y,.82,o);const ix=x-78,iy=y-150;
if(kind=='can'){rr(ix-40,iy-30,80,100,16,'#dfe5ec','#6c7786');rr(ix-22,iy-56,44,30,8,'#dfe5ec','#6c7786');el(ix,iy+20,14,18,'#3d7ea6')}else if(kind=='sack'){el(ix,iy+20,50,58,'#d8b77c');rr(ix-18,iy-52,36,24,8,'#d8b77c');ln([[ix-24,iy-30],[ix+24,iy-30]],'#7c2417',8)}else if(kind=='gas'){rr(ix-38,iy-40,76,120,30,'#d62828','#7c1010');rr(ix-20,iy-62,40,24,6,null,'#7c1010',8)}else{poly([[ix-52,iy],[ix,iy-48],[ix+52,iy]],'#c8553d');rr(ix-38,iy,76,62,4,'#f4ead5');rr(ix-12,iy+22,26,40,3,'#6b3f28')}
})}
const prog=(t,a)=>cl((t-a)/.35);
function money(t){let v=4500*P(t,4.2,7.6);COST.forEach(([n,x,st])=>v-=x*P(t,st+.75,st+1.35));return v}
window.draw=function(t){
cam=key(t,[[0,[960,480,1.0]],[1.2,[900,500,1.02]],[3.8,[640,540,1.32]],[5.2,[1010,590,1.1]],[7.8,[1040,600,1.12]],[9,[1240,640,1.14]],[12.2,[1260,650,1.16]],[13.6,[1210,665,1.45]],[15,[1210,665,1.5]]]);
let sh=0;COST.forEach(c_=>{const d=t-(c_[2]+.75);if(d>0&&d<.25)sh=(1-d/.25)*9});
c.clearRect(0,0,W,H);c.save();c.translate(Math.sin(t*95)*sh,Math.cos(t*81)*sh);
bg(t);layer(1,()=>{ground();stallBack(t);master(t);stallFront(t);
const v=money(t);
customers(t);jar(t,v/4500,P(t,12.9,13.8));
if(t>12.3){const k=P(t,12.3,13.6,out),j=t>13.7?-Math.abs(Math.sin((t-13.7)*7))*30:0;person(L(640,1050,k),940+j,.95,{t,walk:k<1?1:0,shirt:'#f4ead5',pants:'#345',skin:'#a9653f',apron:'#2e86ab',must:true,mood:1,hands:t>13.7?[[-120,-350],[120,-350]]:undefined})}
CUST.forEach(([x,,, st],i)=>fly(t,[x+i*20+40,690+i*28],[JAR[0],600],4.0+i*.25,9,.28,.8,190));
COST.forEach(([n,a,st],i)=>fly(t,[JAR[0],620],[[1455,740],[1645,790],[1525,875],[1695,890]][i],st+.75,6,.07,.6,230));
costs(t);
if(t>13.2)for(let i=0;i<14;i++){const q=(t*.7+i*.173)%1,x=JAR[0]-170+(i*97)%340,y=JAR[1]-80-q*320,r=9*Math.sin(q*Math.PI);poly([[x,y-r*2],[x+r*.5,y-r*.5],[x+r*2,y],[x+r*.5,y+r*.5],[x,y+r*2],[x-r*.5,y+r*.5],[x-r*2,y],[x-r*.5,y-r*.5]],'#fff4b8')}
});
c.restore();
const vg=c.createRadialGradient(960,540,500,960,540,1200);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(20,5,30,.5)');c.fillStyle=vg;c.fillRect(0,0,W,H);
// HUD
if(t>=8.4&&t<13){const p=P(t,8.4,8.9,out),x=L(1950,1450,p);rr(x,40,430,92+COST.length*84,30,'rgba(30,16,40,.92)','#ff6b57',6);txt('TODAY\'S BILLS',x+215,92,48,'#fff');COST.forEach(([n,v,st],i)=>{const k=P(t,st+.6,st+1,x=>x);if(k<=0)return;const y=175+i*84;c.save();c.globalAlpha=k;c.font='38px An, "DejaVu Sans"';c.textBaseline='middle';c.textAlign='left';c.fillStyle='#fff';c.fillText(n,x+32+(1-k)*60,y);c.textAlign='right';c.fillStyle='#ff8a75';c.fillText('− '+rs(v),x+398,y);c.restore()})}
if(t<4){const a=1-P(t,3.6,4);c.globalAlpha=a;txt('ONE TEA SHOP',1500,110,88,'#fff',P(t,.2,.8,x=>x));txt(Math.round(300*P(t,1,3.3))+' CUPS A DAY',1500,215,96,'#ffd34a',P(t,.9,1.4,x=>x));c.globalAlpha=1}
if(t>=4&&t<13){const k=P(t,4,4.4,x=>x),v=money(t),down=t>9;c.save();c.translate(1150,112);c.scale(back(k),back(k));rr(-300,-78,600,156,34,'rgba(30,16,40,.9)',down?'#ff6b57':'#ffd34a',7);txt(down?'MONEY LEFT':'COLLECTED',-135,0,50,'#fff');txt(rs(v),130,2,84,down?'#ff9d8a':'#ffd34a');c.restore()}
if(t>=13){txt('LEFT IN HAND',960,105,84,'#fff',P(t,13.1,13.6,x=>x));txt(rs(2050),960,235,170,'#7dff9a',P(t,13.5,14.1,x=>x))}
c.font='28px An';c.textAlign='right';c.fillStyle='rgba(255,255,255,.85)';c.fillText('EXAMPLE NUMBERS',1885,1050);
}
