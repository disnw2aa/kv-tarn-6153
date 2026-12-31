// kit: people
const HERO=make(MAN,{shirt:'#7fa9dd',pants:'#3b4358',hair:'#17110f'});
const fade=(a,fn)=>{if(a<=.02)return;c.save();c.globalAlpha*=cl(a);fn();c.restore()};
const at=(x,y,k,fn,r=0)=>{if(k<=.02)return;c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);fn();c.restore()};
const plate=(x,y,k,s,col='#ffd34a',z=84,f='rgba(16,12,36,.94)')=>{if(k<=.02)return;at(x,y,k,()=>{c.font=`${z}px Ta,An`;const w=c.measureText(s).width*1.06+90;rr(-w/2,-z*.86,w,z*1.72,24,f,col,7);T(s,0,z*.05,z,col)})};
const wheel=(x,y,r,a)=>{el(x,y,r,r,'#1b1d27');el(x,y,r*.62,r*.62,'#d9dee8');el(x,y,r*.5,r*.5,'#8f98ad');for(let i=0;i<5;i++)ln([[x,y],[x+cos(a+i*1.257)*r*.5,y+sin(a+i*1.257)*r*.5]],'#e9edf5',r*.09);el(x,y,r*.15,r*.15,'#3a3f52')};
const cross=(x,y,k,s=1)=>at(x,y,k*s,()=>{ln([[-90,-90],[90,90]],'#fff',52);ln([[90,-90],[-90,90]],'#fff',52);ln([[-90,-90],[90,90]],'#e5243b',34);ln([[90,-90],[-90,90]],'#e5243b',34)});
// old metal scooter, feet of the wheels at y, looks right when d=1
function scooter(x,y,s,d=1,o={}){const b=o.col||'#2f8f5b',a=o.roll||0;c.save();c.translate(x,y);c.scale(s*d,s);if(o.rot)c.rotate(o.rot);if(!o.noshadow)el(0,5,170,13,'rgba(20,8,30,.3)');wheel(-104,-40,40,a);wheel(122,-40,40,a);
 ln([[122,-40],[96,-150],[74,-236]],'#c8cfdc',13);rr(-60,-62,150,20,8,dk(b,.25));c.fillStyle=lg(-190,-170,-20,-40,lt(b,.32),b,dk(b,.28));c.beginPath();c.moveTo(-190,-70);c.bezierCurveTo(-196,-150,-130,-168,-60,-162);c.bezierCurveTo(-26,-158,-20,-110,-24,-52);c.lineTo(-54,-46);c.bezierCurveTo(-64,-96,-142,-98,-156,-44);c.lineTo(-184,-48);c.closePath();c.fill();
 el(-104,-112,44,20,lt(b,.2));rr(-176,-190,168,30,14,'#241a1c');rr(-170,-190,70,12,6,'#4a3636');c.fillStyle=lg(60,-230,130,-60,lt(b,.38),b,dk(b,.2));c.beginPath();c.moveTo(52,-226);c.bezierCurveTo(96,-226,112,-150,120,-92);c.lineTo(84,-52);c.lineTo(56,-52);c.bezierCurveTo(70,-120,62,-180,44,-214);c.closePath();c.fill();
 c.fillStyle=b;c.beginPath();c.moveTo(70,-66);c.bezierCurveTo(82,-112,154,-114,172,-54);c.lineTo(156,-48);c.bezierCurveTo(144,-86,100,-86,90,-46);c.closePath();c.fill();
 rr(46,-254,52,34,12,b);el(100,-240,20,20,'#c8cfdc');el(104,-240,15,15,o.lamp?'#fff6c0':'#eef6ff');ln([[72,-250],[40,-268],[22,-262]],'#c8cfdc',9);ln([[24,-262],[4,-256]],'#20222c',13);ln([[70,-252],[62,-300]],'#c8cfdc',6);el(60,-310,20,14,'#dfe6f0');if(o.fn)o.fn();c.restore()}
// rounded old sedan, side view, wheels stand on y
function sedan(x,y,s,d=1,o={}){const b=o.col||'#f4f1e8',a=o.roll||0;c.save();c.translate(x,y);c.scale(s*d,s);el(0,6,330,16,'rgba(20,8,30,.3)');c.fillStyle=lg(0,-240,0,-40,lt(b,.4),b,dk(b,.22));c.beginPath();c.moveTo(-300,-60);c.bezierCurveTo(-312,-130,-250,-150,-176,-150);c.bezierCurveTo(-150,-226,-90,-246,0,-246);c.bezierCurveTo(70,-246,104,-206,130,-156);c.bezierCurveTo(220,-156,292,-140,302,-96);c.lineTo(304,-58);c.closePath();c.fill();
 poly([[-146,-154],[-122,-206],[-30,-222],[-30,-154]],'#4c6b80');c.fillStyle='#4c6b80';c.beginPath();c.moveTo(-14,-222);c.quadraticCurveTo(70,-226,100,-156);c.lineTo(-14,-154);c.fill();ln([[-22,-226],[-22,-60]],dk(b,.35),4);ln([[-296,-108],[296,-108]],dk(b,.2),5);rr(-60,-134,26,7,3,'#c8cfdc');rr(30,-134,26,7,3,'#c8cfdc');rr(-322,-76,60,16,8,'#c8cfdc');rr(262,-76,60,16,8,'#c8cfdc');el(292,-112,15,18,'#fff3c4');el(-300,-108,9,14,'#d8323f');for(const q of[-182,186]){c.fillStyle=dk(b,.55);c.beginPath();c.arc(q,-52,62,PI,0);c.fill();wheel(q,-48,50,a)}c.restore()}
const LINE={say:"neither the machine nor the car is sold, only the name",who:'an auctioneer and the price tag',does:'throws the price tag on the machine, then on the car, it falls off both and sticks to the name badge',object:'red price tag and a shining name badge',feels:'curious, surprised',
 ideas:['a price tag jumps from thing to thing and only sticks to the name','a name lifted out of an empty car like a soul','a safe that holds only one word'],beats:[[.6,'tag hits the machine'],[1.4,'tag hits the car'],[2.4,'curtain opens, badge'],[3.6,'tag sticks to the name']]};
const DUR=4.45,SFX=[[.95,300,.2,.03,12],[1.8,300,.2,.03,12],[2.4,520,.5,.03,6],[3.55,780,.6,.04,5]];const BOSS=make(OFFICE,{shirt:'#26304f',tie:'#d8323f',pants:'#1c2238'});
window.draw=t=>{const cam={x:key(t,[[0,560],[.95,560],[1.35,960],[2.0,980],[2.6,1420],[4.4,1430]]),y:key(t,[[2,0],[2.7,20]]),z:key(t,[[0,1.5],[2.0,1.42],[2.8,1.42],[4.4,1.5]])};
 layer(cam,.4,()=>{room(.55,{wall:'#5a2436',floor:'#7a3f2c',win:-3000});for(let i=0;i<13;i++)rr(-300+i*220,0,200,860,0,lg(-300+i*220,0,-100+i*220,0,'#4a1626','#8a2740','#4a1626'))});
 layer(cam,1,()=>{c.fillStyle=lg(0,GY-10,0,GY+260,'#a4663c','#5a3018');c.fillRect(-900,GY-10,4200,600);for(const x of[560,1000,1440]){rr(x-210,GY-120,420,130,12,lg(x-210,0,x+210,0,'#6d3a1e','#b9743f','#6d3a1e'));rr(x-226,GY-140,452,30,10,'#d9a24c')}
  // machine
  c.save();c.translate(560,GY-140);rr(-150,-40,300,40,6,'#4d5870');rr(-120,-190,70,160,8,'#5f8f86');rr(-130,-240,200,60,10,'#6fa39a');wheel(40,-110,72,t*2.2);wheel(110,-60,40,-t*3.6);rr(-20,-250,26,20,4,'#e5a03a');c.restore();
  sedan(1000,GY-140,.68,1,{});
  // badge
  const g=P(t,2.35,2.9),s=1+.06*sin(t*5)*P(t,3.6,3.9);if(g>0){const q=c.createRadialGradient(1440,GY-250,10,1440,GY-250,420);q.addColorStop(0,`rgba(255,235,160,${.75*g})`);q.addColorStop(1,'rgba(255,200,90,0)');c.fillStyle=q;c.fillRect(960,GY-720,960,760);poly([[1380,GY-760],[1500,GY-760],[1700,GY-130],[1180,GY-130]],`rgba(255,240,190,${.22*g})`)}
  rr(1250,GY-160,380,30,12,'#7a1630');at(1440,GY-240,(.62+.22*g)*s,()=>{c.fillStyle=lg(0,-60,0,60,'#ffffff','#aeb8cc','#f4f7fd','#7f8ba6');c.beginPath();c.moveTo(-250,0);c.quadraticCurveTo(-150,-74,0,-74);c.quadraticCurveTo(150,-74,250,0);c.quadraticCurveTo(150,74,0,74);c.quadraticCurveTo(-150,74,-250,0);c.fill();ln([[-206,0],[206,0]],'#1d2338',86);if(g>.9)T('THE NAME',0,3,74,'#ffffff','center',0,370)});
  if(g<1){const k=1-g;for(const z of[-1,1]){const X=z<0?1210:1670-230*k;rr(X,GY-420,230*k,300,6,'#a3203f');for(let i=0;i<5;i++)rr(X+(i+.5)*46*k-6*k,GY-420,14*k,300,0,'rgba(60,8,24,.45)');rr(X,GY-428,230*k,20,8,'#ffd34a')}}
  // tag flies
  const tx=t<1.25?key(t,[[0,1160],[.9,600]]):t<2.9?key(t,[[1.25,600],[1.75,1010]]):key(t,[[2.9,1010],[3.55,1560]]),ty=t<1.25?key(t,[[0,GY-520],[.9,GY-330]])+P(t,1.0,1.25)*190:t<2.9?GY-140-sin(P(t,1.25,1.75)*PI)*200-190*P(t,1.25,1.75)+P(t,1.95,2.3)*190:key(t,[[2.9,GY-140],[3.55,GY-170]])-sin(P(t,2.9,3.55)*PI)*330;
  at(tx,ty,.82,()=>{ln([[-66,-20],[-110,-60]],'#f1e2b8',6);c.fillStyle='#e5243b';c.beginPath();c.moveTo(-90,0);c.lineTo(-40,-62);c.lineTo(120,-62);c.lineTo(120,62);c.lineTo(-40,62);c.closePath();c.fill();el(-50,0,13,13,'#fff');T('₹',40,4,104,'#fff')},sin(t*6)*.12*(t<3.55?1:0));
  cross(560,GY-250,pop(t,1.0)*(1-P(t,2.2,2.4)),.9);cross(1000,GY-230,pop(t,1.82)*(1-P(t,2.6,2.8)),.9);
  person(BOSS,1790,GY+40,1.4,-1,{t,look:.8,e:emo(t,[[0,'calm'],[2.5,'happy'],[3.55,'joy']]),hl:[78,lerp(40,-60,P(t,3.2,3.5)),P(t,3.1,3.4)]})});
 if(t>3.5)for(let i=0;i<22;i++){const q=(t-3.5)*1.1,a=i*.7;el(960+cos(a)*(200+i*26)*q*1.6,560+sin(a)*(130+i*14)*q*1.5,7*(1.2-q)+2,7*(1.2-q)+2,i%2?'#ffd34a':'#fff')}
 grade(.62,.35);plate(960,985,pop(t,3.6),'ONLY THE NAME IS SOLD','#ffd34a',72)};
