const DUR=12, SFX=[[2,1568,.2,.018,20],[9,262,1,.04,4],[10,196,1,.04,4]];

function bikeD(x,y,t,move){const spin=move?t*11:0;c.save();c.translate(x,y);el(0,8,200,18,'rgba(0,0,0,.25)');for(const wx of[-125,135]){el(wx,-62,66,66,'#1b1b1f');el(wx,-62,44,44,'#b9c0c9');for(let i=0;i<5;i++){const a=spin+i*1.256;ln([[wx,-62],[wx+Math.cos(a)*42,-62+Math.sin(a)*42]],'#555',6)}}
ln([[-125,-62],[-45,-135],[70,-135],[135,-62]],'#333',18);poly([[-120,-165],[10,-160],[40,-200],[105,-188],[80,-105],[-40,-100]],'#e63946');rr(-125,-188,130,26,12,'#222');ln([[135,-62],[92,-215],[60,-232]],'#444',14);el(108,-192,22,18,'#ffe58a');
// rider
ln([[-55,-192],[35,-165],[45,-95]],'#2b2d42',36);ln([[-55,-192],[-15,-285]],'#1d7874',62);ln([[-12,-270],[40,-232],[70,-232]],'#1d7874',28);el(70,-232,15,15,'#a9653f');face(0,-345,50,'#a9653f',t,(t>5.5&&t<8.8)?-1:1,true);c.restore()}
const DIST=t=>key(t,[[0,[0]],[1.5,[0]],[9,[5200]],[10,[5600]],[12,[5600]]])[0];
window.draw=t=>{const dist=DIST(t),move=t>1.5&&t<10,mo=Math.min(24,Math.max(0,Math.floor((t-2)/6.5*24)+1)),eve=P(t,5,9);
cam=key(t,[[0,[760,700,1.35]],[1.4,[760,700,1.35]],[2.4,[960,540,1]],[9,[960,540,1]],[10.4,[960,500,1.02]],[12,[960,500,1.05]]]);
const g=c.createLinearGradient(0,0,0,780);g.addColorStop(0,eve<.5?'#58b6e8':'#4b4a8f');g.addColorStop(1,eve<.5?'#dff4ff':'#ffb27a');c.fillStyle=g;c.fillRect(0,0,W,H);
layer(.15,()=>{el(1550,230+eve*300,85,85,'#fff0b0');for(let i=0;i<8;i++){const x=((i*420-dist*.08)%3000+3000)%3000-500;el(x,720,330,220+(i%3)*60,'#8fb8a8')}});
layer(.5,()=>{for(let i=0;i<14;i++){const x=((i*260-dist*.35)%3600+3600)%3600-500;if(i%3==0){rr(x,520,190,260,8,['#f4a261','#e76f51','#90be6d'][i%3]);for(let k=0;k<6;k++)rr(x+28+(k%2)*86,545+Math.floor(k/2)*72,48,40,4,'#fff3c4')}else palm(x,790,.95,t+i)}});
layer(1,()=>{c.fillStyle='#8aa35a';c.fillRect(-300,770,2520,80);c.fillStyle='#4a4e57';c.fillRect(-300,840,2520,500);for(let i=0;i<14;i++){const x=((i*220-dist)%3080+3080)%3080-400;rr(x,950,110,14,4,'#f5e9b8')}
// showroom
const sx=-dist;if(sx>-1100){rr(sx+80,430,520,410,14,'#eef2f7','#5a6478',8);rr(sx+110,520,460,300,8,'#bfe3f5');rr(sx+110,450,460,60,8,'#e63946');txt('BIKE SHOWROOM',sx+340,481,44,'#fff',1,'#7c1d25')}
// month milestones
[6,12,18,24].forEach((m,i)=>{const x=760+DIST(2+(m-1)/24*6.5)-dist;if(x>-100&&x<2100){rr(x-8,690,16,160,4,'#6b4b32');rr(x-95,620,190,90,14,'#ffd84a','#7c5a00',6);txt('MONTH '+m,x,667,46,'#3a2a00',1,'#ffd84a')}});
bikeD(760,970,t,move);
if(move&&t<8.6)for(let i=0;i<4;i++){const q=(t*1.8+i/4)%1;coin(640-q*460,780-Math.sin(q*Math.PI)*120+q*180,30,t*10+i)}
if(move)for(let i=0;i<5;i++){const q=(t*2+i/5)%1;el(560-q*220,945-q*45,12+q*30,12+q*30,`rgba(230,230,230,${.5*(1-q)})`)}});
if(t<2)txt('NEW BIKE: ₹1 LAKH',1330,230,100,'#fff',P(t,.2,.8,x=>x));
if(t>=2&&t<9){rr(110,60,560,200,34,'rgba(20,24,44,.9)','#ffd84a',7);txt('MONTH '+mo+' / 24',390,115,62,'#fff');txt('PAID  '+rs(4800*mo),390,200,72,'#ffd84a');rr(1310,60,500,130,34,'rgba(20,24,44,.9)','#36d6ff',7);txt('EMI  ₹4,800',1560,127,68,'#36d6ff')}
if(t>=9){const k=P(t,9,9.5,x=>x);c.save();c.translate(960,330);c.scale(back(k),back(k));rr(-520,-230,1040,460,50,'rgba(20,24,44,.94)','#ff6b57',9);txt('TOTAL PAID',0,-150,70,'#fff');txt('₹1.15 LAKH',0,-20,150,'#ffd84a');txt('EXTRA ₹15,200',0,140,96,'#ff8a75',P(t,10,10.5,x=>x));c.restore()}
c.font='28px An';c.textAlign='right';c.fillStyle='#fff';c.fillText('EXAMPLE NUMBERS',1885,1055)}

