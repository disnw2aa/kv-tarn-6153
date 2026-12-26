// kit: people
const LINE={say:'He opened a shop, but from morning till night not one customer came',who:'a shop owner and a dog',does:'waves at passers-by, sits, swats a fly, falls asleep',object:'shop, clock and cash box',feels:'hope, bored, sad',
 ideas:['the day races past while only a fly and a dog visit him','he sells things to his own reflection','dust and spider webs grow over him while the clock spins'],
 beats:[[.5,'waves happily, a woman walks past'],[3.2,'clock spins, he sits and hits a fly'],[5.8,'evening, he sleeps, the dog sits down'],[7.8,'cash box opens: a moth and ₹0']]};
const DUR=10,SFX=[[4.1,180,.12,.05,30],[4.9,180,.12,.05,30],[7.9,392,.5,.04,5],[8.2,311,.7,.04,4]];
const OWNER=make(SHOPMAN,{shirt:'#f2c14e',apron:'#c2453f'}),PASS=make(LADY,{shirt:'#2d6fb8',wrap:'#e8743b',skin:'#c98556'});
window.draw=t=>{const k=key(t,[[0,.1],[3,.25],[6,1]]),z=key(t,[[0,1.05],[3,1.1],[3.6,1.32],[5.6,1.32],[6.2,1.2],[7.5,1.22],[8,2.0],[10,2.12]]),cam={x:key(t,[[0,960],[3,960],[3.6,900],[5.6,900],[6.2,960],[7.5,960],[8,1236],[10,1240]]),y:key(t,[[3,-20],[3.6,20],[7.5,20],[8,150]]),z};
 sky(k,cam,t);layer(cam,.35,()=>far(k,-600,18));layer(cam,1,()=>{house(-90,460,330,'#7cc0a6',k,{door:270,win:[60]});palm(1150,GY-20,.95,t,k);shop(500,'NEW SHOP',k,t,{awning:'#2d9be8',wall:'#e2a25e'});house(1330,480,360,'#c98fbf',k,{tile:1,door:60,win:[230]});ground(k);lamp(1860,k,t);
  // clock on the shop wall
  const h=key(t,[[0,9],[3,10.5],[6.2,21],[10,21.4]]);el(790,GY-352,54,54,'#5a3422');el(790,GY-352,45,45,'#fff8e6');ln([[790,GY-352],[790+sin(h/12*2*PI)*24,GY-352-cos(h/12*2*PI)*24]],'#1c1216',7);ln([[790,GY-352],[790+sin(h*2*PI)*36,GY-352-cos(h*2*PI)*36]],'#d8323f',4);
  // cash box on a table, he sits beside it
  table(1130,GY+30,210,150,'#7a4a2c');const op=P(t,7.7,8.0);rr(1180,GY-206,112,70,8,'#3f5c8c');rr(1196,GY-190,80,38,5,'#22335a');c.save();c.translate(1180,GY-204);c.rotate(-op*1.25);rr(0,-20,112,24,8,'#5577ad');c.restore();if(op>.5)T('₹0',1236,GY-170,40,'#ff6474');
  const sit=P(t,2.9,3.3),slap=max(...[4.1,4.9].map(a=>key(t,[[a-.35,0],[a-.12,1],[a,-.6],[a+.25,0]]))),sl=P(t,5.7,6.3),wv=1-P(t,2.2,2.6);if(sit>.05)stool(1010,GY+36,1.35);
  person(OWNER,1000,GY+36,1.42,1,{t,sit,seat:92,look:.5,lean:-.02+sl*.16,tilt:sl*.45+sin(t*1.6)*.03*sl,e:emo(t,[[0,'happy'],[1.9,'calm'],[2.8,'worry'],[5.7,'sleep']]),hl:wv>0?[92,-74+sin(t*13)*16,wv]:slap?[60+slap*30,-20-slap*70,1]:[70,92,sit]});
  const px=key(t,[[0,-60],[3.4,1600]],x=>x);if(t<3.4)person(PASS,px,GY+96,1.46,1,{t,walk:.95,ph:px/300,look:.9,e:EMO.calm,hold:bagHand('#7a5aa8')});
  if(t>3.3&&t<5.7){const fx=1075+sin(t*7)*46,fy=GY-330+cos(t*9)*34;for(const q of[-1,1])el(fx+q*7,fy-4,8,4+3*abs(sin(t*60)),'rgba(255,255,255,.8)',q*.6);el(fx,fy,6,5,'#1c1216')}
  for(const a of[4.1,4.9])if(t>a&&t<a+.25)for(let i=0;i<6;i++){const u=i*PI/3,r=30+(t-a)*150;ln([[1095+cos(u)*r,GY-300+sin(u)*r],[1095+cos(u)*(r+20),GY-300+sin(u)*(r+20)]],'#fff',6)}
  if(sl>.5)for(let i=0;i<3;i++){const q=(t*.5+i/3)%1;c.globalAlpha=1-q;T('Z',1090+q*70+sin(q*6)*12,GY-440-q*120,40+q*34,'#fff','center',8);c.globalAlpha=1}
  // the only visitor: a street dog
  {const x=key(t,[[4.6,1850],[6.4,1400]]),m=t<6.4&&t>4.6,y=GY+70,b='#c98a52',s=P(t,6.4,6.8);el(x,y+4,78,10,'rgba(20,8,30,.28)');for(const[i,q]of[-44,-28,30,46].entries())ln([[x+q,y-56+(i>1?s*22:0)],[x+q+(m?sin(t*16+i*1.7)*17:i>1?-s*16:0),y]],i%2?dk(b,.2):b,13);ln([[x+58,y-70+s*26],[x+92,y-104+s*20+sin(t*14)*12]],b,11);c.save();c.translate(x,y-66);c.rotate(-s*.28);el(0,0,66,29,b);c.restore();el(x-70,y-104,30,27,b);el(x-94,y-96,18,13,lt(b,.25));el(x-110,y-99,6,5,'#1c1216');el(x-76,y-109,4.5,5.5,'#1c1216');poly([[x-62,y-124],[x-44,y-140],[x-44,y-108]],dk(b,.3))}
  if(t>8){const q=t-8;for(const g of[-1,1]){c.save();c.translate(1236+q*40+sin(q*5)*24,GY-216-q*66);c.rotate(g*.5);c.scale(g*(.25+.75*abs(sin(t*26))),1);el(9,-2,11,8,'#e9d9b4');el(6,6,7,6,'#cdb88c');c.restore()}}
 });grade(k,.45);const lb=t<3?'MORNING':t<5.7?'NOON':'NIGHT',a=t<3?.1:t<5.7?3:5.7;c.save();c.translate(230,985);c.scale(pop(t,a),pop(t,a));rr(-150,-46,300,92,46,t<3?'#ff9a4a':t<5.7?'#2d9be8':'#4a3fb5','#fff',5);T(lb,0,4,56,'#fff');c.restore()};
