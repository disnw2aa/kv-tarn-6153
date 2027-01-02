// kit: people
const HERO=make(MAN,{shirt:'#f3ecd9',pants:null,wrap:'#fbf7ec',border:'#b0262e',skin:'#b0703f'});
// old cream and blue bus seen from the side, x = left, y = ground
function oldBus(x,y,s,t,a=0){c.save();c.translate(x,y);c.scale(s,s);el(300,8,340,16,'rgba(20,8,30,.28)');rr(40,-330,470,250,14,'#f3e4bd','#22436e',6);rr(20,-356,510,36,18,'#fff4d6','#c9b283',4);rr(40,-170,470,90,8,'#2f5d92');for(let i=0;i<5;i++){rr(62+i*90,-306,74,112,8,'#33506b');el(100+i*90,-226,21,23,['#b0703f','#8f5a38','#c98556','#a4633d','#b9744a'][i]);rr(80+i*90,-210,40,16,8,['#fff','#e8743b','#f1ead8','#8d2f7c','#fff'][i])}rr(510,-210,120,120,14,'#2f5d92');rr(616,-216,26,126,8,'#d8a93a');el(650,-170,18,20,'#fff2b0');rr(20,-90,640,18,6,'#1b2c44');for(const q of[130,540]){el(q,-48,58,58,'#20222c');el(q,-48,44,44,'#b98a4a');for(let i=0;i<8;i++)ln([[q,-48],[q+cos(a+i*PI/4)*42,-48+sin(a+i*PI/4)*42]],'#6b4a22',6);el(q,-48,11,11,'#6b4a22')}c.restore()}
function gopuram(x,y,s,k){c.save();c.translate(x,y);c.scale(s,s);const col=['#c08a5c','#a9764c','#c99a68','#b3804f','#d0a574'];for(let i=0;i<7;i++){const w=300-i*34;rr(-w/2,-130-i*64,w,66,4,dk(col[i%5],k*.3));for(let j=0;j<7-i*.5;j++)el(-w/2+20+j*(w-40)/(6.4-i*.5),-96-i*64,9,16,['#e2c58f','#7fa9a3','#cf8f7a'][(i+j)%3]);rr(-w/2-8,-134-i*64,w+16,12,4,dk(col[i%5],.25));rr(-13,-116-i*64,26,44,10,'#4a2f1c')}rr(-170,-70,340,76,4,dk('#b9906a',k*.3));rr(-36,-66,72,72,30,'#3a2418');rr(-46,-594,92,42,20,'#a9764c');for(let j=0;j<5;j++)el(-36+j*18,-604,6,15,'#ffd34a');c.restore()}
const Q=(say,who,does,object,feels,a,b,d,...beats)=>({say,who,does,object,feels,ideas:[a,b,d],beats});
const FA=make(OFFICE,{shirt:'#39415a',pants:'#2a2d3e',hair:'#e9e6e4',tie:'#8c1f3a',skin:'#b0744a'}),MO=make(LADY,{wrap:'#1f6b45',border:'#e0b23c',shirt:'#174f35',hair:'#4a4246',skin:'#b87a50'}),DA=make(LADY,{wrap:'#8c1f3a',border:'#e0b23c',shirt:'#6b1830'}),SO=make(YOUTH,{shirt:'#7fb2e0',pants:'#3a4258'});
const OUTD=(t,k,cam,back,front,o={})=>{sky(k,cam,t);layer(cam,.35,()=>far(k,-700,20));layer(cam,1,()=>{back&&back();ground(k);front()});grade(k,.35)};
const IND=(t,o,cam,fn)=>{c.fillStyle='#000';layer(cam,1,()=>{room(o.k??.4,{wall:o.wall||'#e6c79c',floor:o.floor||'#9a6246',win:o.win??-900});fn()});grade(.45,.4)};
const NT=(s,x,y,z,col='#fff',al='center',st=0,mw=0)=>T(s,x,y+(/[\u0b80-\u0bff]/.test(s)?0:z*.13),z,col,al,st,mw);
const bub2=(x,y,k,s,col,w=520,z=76,dx=0)=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);poly([[dx-24,50],[dx+30,50],[dx*1.5,120]],'#fff');rr(-w/2,-66,w,132,34,'#fff',col,8);NT(s,0,2,z,col,'center',0,w-50);c.restore()};
const plate=(x,y,k,s,bg,col='#fff',w=520,z=84,h=128)=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);rr(-w/2+6,-h/2+10,w,h,22,'rgba(10,6,20,.35)');rr(-w/2,-h/2,w,h,22,bg,'#fff',7);NT(s,0,2,z,col,'center',0,w-50);c.restore()};
const pap=(x,y,w,h,r,fn)=>{c.save();c.translate(x,y);c.rotate(r);rr(-w/2+10,-h/2+12,w,h,8,'rgba(20,8,30,.3)');rr(-w/2,-h/2,w,h,8,'#fffaf0','#c9b48a',4);fn&&fn();c.restore()};
const lines=(x,y,w,n,dy=34,col='#cbbf9f')=>{for(let i=0;i<n;i++)rr(x,y+i*dy,w*(i==n-1?.6:1),10,5,col)};
const rays=(x,y,r,col,a,t)=>{c.save();c.translate(x,y);c.globalAlpha=a;for(let i=0;i<14;i++){c.rotate(PI/7);poly([[0,0],[-r*.07,-r],[r*.07,-r]],col)}c.restore()};
const pots=(x,y,s,o={})=>{c.save();c.translate(x,y);c.scale(s,s);if(o.r)c.rotate(o.r);el(0,6,120,14,'rgba(20,8,30,.3)');c.fillStyle=lg(-130,0,130,0,'#9a6a14','#f0c552','#ffe79a','#b57c1a');c.beginPath();c.moveTo(-84,-190);c.bezierCurveTo(-170,-150,-150,-10,-70,0);c.lineTo(70,0);c.bezierCurveTo(150,-10,170,-150,84,-190);c.closePath();c.fill();rr(-104,-216,208,30,14,lg(-104,0,104,0,'#a8741a','#ffe79a','#b57c1a'));for(let i=0;i<5;i++)ln([[-118+i*4,-120+i*12],[118-i*4,-120+i*12]],'rgba(120,70,10,.25)',3);for(const q of[-1,1]){c.strokeStyle='#b57c1a';c.lineWidth=13;c.beginPath();c.arc(q*138,-130,27,0,7);c.stroke()}c.restore()};
const wheelT=(x,y,r,a)=>{el(x,y,r,r,'#1d1f2b');el(x,y,r*.64,r*.64,'#c9cedb');for(let i=0;i<5;i++)ln([[x,y],[x+cos(a+i*1.257)*r*.58,y+sin(a+i*1.257)*r*.58]],'#59607a',4);el(x,y,r*.16,r*.16,'#59607a')};
const mopedT=(x,y,s,a)=>{c.save();c.translate(x,y);c.scale(s,s);el(0,6,140,12,'rgba(20,8,30,.28)');wheelT(-96,-46,48,a);wheelT(100,-46,48,a);ln([[-96,-46],[-20,-60],[40,-70]],'#2a8a5a',16);ln([[40,-70],[78,-170]],'#2a8a5a',16);ln([[100,-46],[72,-190]],'#9aa3b5',12);ln([[-20,-60],[-44,-140]],'#2a8a5a',14);rr(-142,-162,150,24,12,'#2a1d1c');rr(-150,-130,70,10,4,'#9aa3b5');rr(-30,-84,66,46,10,'#9aa3b5');ln([[72,-190],[44,-206]],'#3a3f52',12);el(92,-168,18,18,'#fff2b0');c.restore()};
const nail=(x,y,r,s=1)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(-5,-34,10,62,3,'#8d93a6');poly([[-5,26],[5,26],[0,46]],'#8d93a6');rr(-15,-42,30,10,4,'#b9c0cf');c.restore()};
const magnet=(x,y,s,r=0)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.lineCap='butt';c.strokeStyle='#d8323f';c.lineWidth=44;c.beginPath();c.arc(0,0,62,PI,0);c.stroke();ln([[-62,0],[-62,46]],'#d8323f',44);ln([[62,0],[62,46]],'#d8323f',44);rr(-84,44,44,36,3,'#dfe4ee');rr(40,44,44,36,3,'#dfe4ee');c.restore()};
const stand=(B,x,d,t,o={})=>person(B,x,o.y??GY+46,o.s??1.42,d,{t,...o});
const cross=(x,y,s,k)=>{if(k<=0)return;ln([[x-s,y-s],[x-s+2*s*min(1,k*2),y-s+2*s*min(1,k*2)]],'#ff3b4a',s*.26);if(k>.5)ln([[x+s,y-s],[x+s-4*s*(k-.5),y-s+4*s*(k-.5)]],'#ff3b4a',s*.26)};
const tick=(x,y,s,k)=>{if(k<=0)return;ln([[x-s,y],[x-s*.3,y+s*.7]],'#3fe07a',s*.3);if(k>.4)ln([[x-s*.3,y+s*.7],[lerp(x-s*.3,x+s,(k-.4)/.6),lerp(y+s*.7,y-s*.8,(k-.4)/.6)]],'#3fe07a',s*.3)};

const LINE=Q('children get a small coin salary for a part time job','two boys and the bus owner','nails go in, a coin comes out','tin and coins','joy','a boy swaps a tin of nails for coins','a salary slip made of nails','a nail bank',[.3,'boy lifts the tin'],[1.2,'coins drop in his hand'],[2.1,'he jumps']);
const DUR=2.91,SFX=[[1.1,1200,.1,.03,20],[1.3,1300,.1,.03,20]];
window.draw=t=>{const k=.45,cam={x:960,y:10,z:key(t,[[0,1],[2.9,1.12]])},j=t>2?abs(sin((t-2)*7))*60:0;
OUTD(t,k,cam,()=>{palm(150,GY,1,t,k);house(1350,460,300,'#e8b04a',k,{tile:1,door:60,win:[250]});oldBus(160,GY-20,.95,t,0)},()=>{
stand(HERO,1240,-1,t,{hl:[86,10+sin(t*6)*4,1],e:EMO.happy,look:.8});
const tin=(x,y)=>{rr(x-36,y-70,72,76,6,'#b9c0cf','#6b7186',4);for(let i=0;i<5;i++)nail(x-24+i*12,y-76,(i-2)*.25,.6)};
person(BOY,960,GY+50-j*.0,1.75,1,{t,up:j,hl:[78,-20,1],hr:[60,-30,1],e:emo(t,[[0,'happy'],[1.2,'joy']])});tin(1065,GY-118-j);
person(make(BOY,{shirt:'#e5484d',pants:'#5a3f7a'}),760,GY+60,1.7,1,{t,hl:[60,-40+sin(t*9)*14,1],e:EMO.joy});
for(let i=0;i<5;i++){const a=.9+i*.16,q=(t-a)/.5;if(q>0&&q<1)coin(1125-q*70,GY-260+q*q*130-j,24)}});
plate(900,262,pop(t,1.1),'PART TIME','#2f8f5b','#fff',620,110,160)};
