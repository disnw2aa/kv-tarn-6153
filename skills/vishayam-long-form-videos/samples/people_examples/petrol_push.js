// kit: people
const LINE={say:'Petrol price goes up again and again, people cannot run their bikes',who:'a young man and a petrol bunk worker',does:'rides in, sees the price jump, then pushes his bike away',object:'price board and motorbike',feels:'happy, shock, tired',
 ideas:['he rides in smiling and leaves pushing the bike while the board keeps climbing behind him','the price board grows like a tree above the bunk','petrol drops counted like gold with tweezers'],
 beats:[[.6,'rides in'],[2.4,'board jumps, shock'],[4.9,'pushes the bike away'],[7.2,'board climbs again, he wipes sweat']]};
const DUR=9.5,SFX=[[2.4,520,.3,.04,9],[2.7,660,.3,.04,9],[7.2,740,.3,.04,9]];
const HERO=make(YOUTH,{shirt:'#e8743b'}),MAN2=make(MAN,{shirt:'#1f9d6b',pants:'#2b3350',skin:'#a4633d',L:85});
window.draw=t=>{const k=.12+t*.05,cut=t>4.4,price=[[0,98],[2.4,104],[2.75,109],[3.1,114],[6.2,119],[7.2,126]].filter(q=>t>=q[0]).pop(),pj=1+.16*max(0,1-abs(t-price[0]-.1)*6)*(price[0]>0);
 const bx=cut?key(t,[[4.4,1700],[9.5,2600]],x=>x):key(t,[[0,-260],[2.0,880]],x=>1-(1-x)**2.2),cam={x:cut?bx+20:key(t,[[0,560],[2.1,1010],[2.6,1050]]),y:cut?-10:key(t,[[2.2,0],[2.6,-70],[4.4,-80]]),z:cut?key(t,[[4.4,1.18],[9.5,1.02]]):key(t,[[2.1,1.02],[2.7,1.32],[4.4,1.4]])};
 sky(k,cam,t);layer(cam,.35,()=>far(k,-900,30));layer(cam,1,()=>{palm(250,GY-20,1,t,k);house(-500,520,330,'#e59a7a',k,{tile:1,door:300,win:[70]});ground(k);
  // petrol bunk: roof, pump, price board
  for(const x of[700,1330])rr(x,GY-560,34,566,4,dk('#c9d2e2',k*.25));rr(640,GY-640,1010,104,12,dk('#d8323f',k*.2));rr(640,GY-566,1010,22,4,dk('#ffcf33',k*.2));T('PETROL',1145,GY-600,74,'#fff');
  rr(1080,GY-300,150,306,16,dk('#2d6fb8',k*.2));rr(1100,GY-276,110,84,8,'#12222e');T('₹'+price[1],1155,GY-232,50,'#7dffb5');ln([[1230,GY-210],[1290,GY-150],[1262,GY-60],[1236,GY-40]],'#23252f',11);
  const px=1560,py=GY-430;rr(px-9,py,18,436,3,dk('#5a6174',k*.2));c.save();c.translate(px,py);c.scale(pj,pj);rr(-150,-110,300,196,18,'#141826',price[0]>0?'#ff6474':'#7dffb5',9);T('1 LITRE',0,-66,46,'#cfd6e8');T('₹'+price[1],0,20,124,price[0]>0?'#ff6474':'#7dffb5');c.restore();
  person(MAN2,1290,GY+16,1.36,cut?1:-1,{t:t+1,look:.7,e:emo(t,[[0,'happy'],[2.6,'calm']]),hl:!cut?[70,30,key(t,[[2.2,0],[2.5,1]])]:null});
  if(!cut){bike(bx,GY+44,1.5,t,{roll:bx/66,col:'#2f7fd1'});person(HERO,bx-34,GY+44,1.38,1,{t,...ride(t),lean:.1-.14*P(t,2.45,2.65),tilt:-.18*P(t,2.45,2.7),gy:-.8*P(t,2.4,2.6),e:emo(t,[[0,'happy'],[2.45,'shock'],[3.7,'worry']]),lag:cl((2-t)/1.6)})}
  else{const v=900/5.1;bike(bx+74,GY+44,1.5,t,{roll:bx/66,col:'#2f7fd1'});const wipe=key(t,[[7.2,0],[7.5,1],[8.3,1],[8.6,0]]);person(HERO,bx,GY+48,1.42,1,{t,walk:.9,ph:bx/329,lean:.3,tilt:.05+sin(t*4)*.03,look:.7,sweat:t*.8,e:emo(t,[[4.4,'worry'],[7.0,'sad']]),hl:[lerp(60,30,wipe),lerp(98,-52,wipe),1],hr:[66,96,1]});
   for(let i=0;i<4;i++){const q=(t*.7+i/4)%1;el(bx-40-q*90,GY+44-q*24,10+q*18,7+q*12,`rgba(200,170,130,${.5*(1-q)})`)}}
 });grade(k,.42);example()};
