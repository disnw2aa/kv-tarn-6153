// kit: people
const LINE={say:'One loan is enough to take away your sleep every night',who:'a father and his loan',does:'sleeps, wakes at the message, sits up and cries',object:'bed, phone and a heavy loan stone',feels:'peace, shock, tears',
 ideas:['the EMI message turns into a heavy stone that sits on his chest in bed','he counts sheep and every sheep carries a bill','his pillow slowly turns into a calculator'],
 beats:[[.4,'sleeps in peace'],[2.0,'phone lights up'],[3.2,'the loan stone drops on the bed'],[5.2,'sits up, holds his head'],[7.2,'cries, calendar pages fly']]};
const DUR=10,SFX=[[2.0,880,.25,.04,9],[2.3,880,.25,.04,9],[3.55,70,.5,.09,9],[7.4,294,.9,.04,3]];
const DAD=make(MAN,{shirt:'#7fb7d6',pants:'#5b6b9c'});
window.draw=t=>{const k=1,hit=t>3.5&&t<4?sin(t*70)*9*(4-t)*2:0,cam={x:key(t,[[0,900],[2,880],[2.4,800],[3.1,820],[3.5,900],[5,900],[7,870],[10,850]]),y:key(t,[[0,-40],[2.4,-20],[3.4,-60],[5.2,-60],[7,-70]])+hit,z:key(t,[[0,1.12],[2,1.2],[2.4,1.62],[3,1.62],[3.4,1.12],[5.2,1.2],[7,1.5],[10,1.62]])};
 c.fillStyle='#120e22';c.fillRect(0,0,W,H);layer(cam,1,()=>{room(k,{wall:'#7f9ad0',floor:'#8a5a44',win:1330});
  // calendar, its pages fly away later
  rr(300,250,200,230,8,'#f5efe2','#5a3422',5);rr(300,250,200,56,8,'#d8323f');T('EMI DAY',400,280,42,'#fff');T(t<7.2?'5':String(5+floor((t-7.2)*4)),400,392,110,'#1c1216');if(t>7.2)for(let i=0;i<9;i++){const q=cl((t-7.2-i*.25)/1.5);if(q>0&&q<1){c.save();c.translate(400+q*q*760+i*8,380-sin(q*PI)*170+q*260);c.rotate(q*7+i);c.globalAlpha=1-q*.6;rr(-46,-54,92,108,6,'#f5efe2','#c9bda5',3);if(q>.3)T(5+i,0,4,64,'#d8323f');c.restore()}}
  const by=GY-120,dent=P(t,3.45,3.6)*(1-P(t,5.0,5.5))*20;rr(420,by-250,40,390,10,'#6d3f26');rr(1180,by-110,36,250,10,'#6d3f26');rr(440,by+30,760,70,10,'#83502f');rr(440,by-34,750,74,26,'#e9edf8');
  rr(462,by-92,170,78,32,'#fff');                                                       // his pillow
  const up=P(t,4.9,5.5),lie=1-up,hx=lerp(1010,760,up);
  // lying: the whole body is turned; sitting: legs under the blanket
  const e=emo(t,[[0,'sleep'],[2.15,'calm'],[2.7,'worry'],[3.45,'shock'],[5.4,'sad'],[7.0,'cry']]);
  if(lie>.5)person(DAD,1056,by-72+dent,1.3,1,{t,rot:-PI/2,noshadow:1,look:.2,e,feet:[[8,0],[-10,0]],hl:t>2.3&&t<3.3?[56,18,P(t,2.3,2.6)]:t>3.4?[70,60,1]:null,hold:t>2.3&&t<3.3?phone('#ff8a94'):null});
  else person(DAD,lerp(700,720,up),by+92,1.42,1,{t,sit:1,seat:92,noshadow:1,look:.4,feet:[[190,-70],[180,-66]],lean:.14+.1*P(t,6.8,7.4),tilt:.2+.12*P(t,6.8,7.3)+sin(t*9)*.02*P(t,7,7.4),e,cry:P(t,7,7.5),hl:[34,-34,P(t,5.4,5.8)],hr:[62,-30,P(t,5.4,5.8)]});
  // blanket
  c.fillStyle=lg(0,by-130,0,by+60,'#d8565f','#a83348');c.beginPath();const L=lie>.5?800:830,Tp=lie>.5?by-118+dent+sin(t*2)*4:by-86;c.moveTo(L,by+50);c.quadraticCurveTo(L-20,Tp+20,L+50,Tp);c.quadraticCurveTo(1030,Tp-14,1185,by-60);c.quadraticCurveTo(1212,by-10,1196,by+50);c.fill();for(let i=0;i<4;i++)ln([[L+70+i*88,Tp+26+i*6],[L+60+i*88,by+44]],'rgba(255,255,255,.16)',9);
  // phone on the bedside table, then in his hand
  table(230,GY+20,170,150,'#6d3f26');if(t<2.4){const on=t>2;rr(290,GY-160,70,16,5,'#11131f');if(on){c.globalAlpha=.5+.3*sin(t*30);poly([[284,GY-160],[366,GY-160],[470,GY-520],[180,GY-520]],lg(0,GY-160,0,GY-520,'rgba(255,120,130,.8)','rgba(255,120,130,0)'));c.globalAlpha=1}}
  // the loan as a stone
  if(t>3.1&&t<5.6){const q=cl((t-3.1)/.4),y=lerp(-500,by-196+dent,q*q)+key(t,[[4.9,0],[5.6,600]],x=>x*x),x=930+key(t,[[4.9,0],[5.6,420]]);c.save();c.translate(x,y);c.rotate(key(t,[[4.9,0],[5.6,1.3]]));poly([[-150,96],[-176,10],[-120,-84],[-20,-116],[96,-92],[168,-10],[150,96]],'#6b6f85');poly([[-150,96],[-176,10],[-120,-84],[-70,-20],[-84,96]],'#585c72');poly([[-20,-116],[96,-92],[60,-40],[-40,-56]],'#868ba3');T('LOAN',2,-6,96,'#fff','center',12);T('₹5 LAKH',2,66,52,'#ffd34a','center',9);c.restore();if(t<4)for(let i=0;i<10;i++){const u=(t-3.5)*2;if(u>0)el(930+(i-4.5)*46*(1+u),by-70-sin(i*2)*26-u*40,16*(1-u*.8),12*(1-u*.8),'rgba(255,255,255,.5)')}}
  box(690,by-400,pop(t,2.2)*(1-P(t,3.0,3.2)),'EMI DUE','₹14,500','#ff6474')
 });grade(1,.62);example()};
