// kit: people
const HERO=make(MAN,{shirt:'#f3ecd9',pants:null,wrap:'#fbf7ec',border:'#b0262e',skin:'#b0703f'});
// old cream and blue bus seen from the side, x = left, y = ground
function oldBus(x,y,s,t,a=0){c.save();c.translate(x,y);c.scale(s,s);el(300,8,340,16,'rgba(20,8,30,.28)');rr(40,-330,470,250,14,'#f3e4bd','#22436e',6);rr(20,-356,510,36,18,'#fff4d6','#c9b283',4);rr(40,-170,470,90,8,'#2f5d92');for(let i=0;i<5;i++){rr(62+i*90,-306,74,112,8,'#33506b');el(100+i*90,-226,21,23,['#b0703f','#8f5a38','#c98556','#a4633d','#b9744a'][i]);rr(80+i*90,-210,40,16,8,['#fff','#e8743b','#f1ead8','#8d2f7c','#fff'][i])}rr(510,-210,120,120,14,'#2f5d92');rr(616,-216,26,126,8,'#d8a93a');el(650,-170,18,20,'#fff2b0');rr(20,-90,640,18,6,'#1b2c44');for(const q of[130,540]){el(q,-48,58,58,'#20222c');el(q,-48,44,44,'#b98a4a');for(let i=0;i<8;i++)ln([[q,-48],[q+cos(a+i*PI/4)*42,-48+sin(a+i*PI/4)*42]],'#6b4a22',6);el(q,-48,11,11,'#6b4a22')}c.restore()}
function gopuram(x,y,s,k){c.save();c.translate(x,y);c.scale(s,s);const col=['#c08a5c','#a9764c','#c99a68','#b3804f','#d0a574'];for(let i=0;i<7;i++){const w=300-i*34;rr(-w/2,-130-i*64,w,66,4,dk(col[i%5],k*.3));for(let j=0;j<7-i*.5;j++)el(-w/2+20+j*(w-40)/(6.4-i*.5),-96-i*64,9,16,['#e2c58f','#7fa9a3','#cf8f7a'][(i+j)%3]);rr(-w/2-8,-134-i*64,w+16,12,4,dk(col[i%5],.25));rr(-13,-116-i*64,26,44,10,'#4a2f1c')}rr(-170,-70,340,76,4,dk('#b9906a',k*.3));rr(-36,-66,72,72,30,'#3a2418');rr(-46,-594,92,42,20,'#a9764c');for(let j=0;j<5;j++)el(-36+j*18,-604,6,15,'#ffd34a');c.restore()}
const LINE={say:"going back in time to an old year",who:'an old bus',does:'drives backwards around a giant clock while the years run back to 1912',object:'giant clock and year counter',feels:'mystery',
ideas:['a bus drives backwards on the rim of a clock and the years roll back','a key under the seat of a bus','footprints lead to a bus'],beats:[[.3,'hands spin back'],[1.6,'bus runs on the rim'],[2.8,'year stops at 1912, light']]};
const DUR=3.52,SFX=[[.3,700,.05,.02,40],[.8,700,.05,.02,40],[1.3,700,.05,.02,40],[1.8,700,.05,.02,40],[2.8,440,.8,.04,4]];
window.draw=t=>{const q=io(cl((t-.1)/2.6)),bg=c.createRadialGradient(960,620,60,960,620,1150);bg.addColorStop(0,'#3c5f86');bg.addColorStop(.55,'#1e3354');bg.addColorStop(1,'#101a33');c.fillStyle=bg;c.fillRect(0,0,W,H);
const R=rng(5);for(let i=0;i<60;i++)el(R()*W,R()*H*.9,2+R()*2,2+R()*2,`rgba(255,235,180,${.3+.4*abs(sin(t*2+i))})`);
const z=key(t,[[0,1],[2.6,1.06],[3.52,1.1]]);c.save();c.translate(960,720);c.scale(z*.82,z*.82);
for(let i=0;i<14;i++){c.save();c.rotate(i*PI/7-q*3);poly([[0,0],[-50,-1400],[50,-1400]],'rgba(255,220,140,.045)');c.restore()}
el(0,16,404,404,'rgba(0,0,0,.35)');el(0,0,400,400,'#6b3f22');el(0,0,372,372,'#d8a93a');el(0,0,356,356,'#fff6de');
for(let i=0;i<60;i++){const a=i*PI/30,b=i%5?16:40;ln([[cos(a)*340,sin(a)*340],[cos(a)*(340-b),sin(a)*(340-b)]],'#4a2f1c',i%5?4:11)}
const h=-q*PI*6+.9;ln([[0,0],[sin(h/3)*170,-cos(h/3)*170]],'#2a1a12',20);ln([[0,0],[sin(h)*270,-cos(h)*270]],'#2a1a12',11);el(0,0,20,20,'#c2453f');
rr(-235,92,470,164,26,'#1c1216','#d8a93a',9);const yr=Math.round(lerp(2026,1912,q));T(yr,0,198,140,q>.99?'#ffe100':'#fff');
c.save();c.rotate(.55-q*1.15);c.translate(0,-398);c.save();c.scale(-1,1);oldBus(-165,0,.5,t,-q*40);c.restore();c.restore();c.restore();
if(t>2.7){const k=P(t,2.7,3.0);c.globalAlpha=k*.35;const g=c.createRadialGradient(960,860,20,960,860,620);g.addColorStop(0,'#ffe9a0');g.addColorStop(1,'rgba(255,220,120,0)');c.fillStyle=g;c.fillRect(0,0,W,H);c.globalAlpha=1}};
