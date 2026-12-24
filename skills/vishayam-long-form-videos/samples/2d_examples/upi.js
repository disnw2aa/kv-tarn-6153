const DUR=11, SFX=[[2,1319,.3,.03,14],[4,784,.3,.03,12],[8.5,1047,.6,.035,6]];

const box=(x,y,w,h,col,on)=>{if(on>0){c.shadowColor=col;c.shadowBlur=60*on}rr(x-w/2,y-h/2,w,h,30,'#131a3d',col,7);c.shadowBlur=0};
function bank(x,y,col,name,on){box(x,y,300,250,col,on);poly([[x-90,y-40],[x,y-95],[x+90,y-40]],col);for(let i=-2;i<=2;i++)rr(x+i*36-9,y-30,18,80,4,col);rr(x-95,y+55,190,18,4,col);txt(name,x,y+170,48,'#fff')}
function phone(x,y,t,ok){rr(x-85,y-160,170,320,28,'#0b0f24','#36d6ff',7);rr(x-70,y-132,140,260,10,'#f4f7ff');if(!ok){for(let i=0;i<49;i++)if((i*7+i*i)%3)rr(x-49+(i%7)*14,y-62+Math.floor(i/7)*14,12,12,1,'#111');ln([[x-58,y-62+50+50*Math.sin(t*4)],[x+58,y-62+50+50*Math.sin(t*4)]],'#ff3c8a',5)}else{el(x,y-25,48,48,'#22c56e');ln([[x-22,y-25],[x-6,y-8],[x+26,y-42]],'#fff',12)}txt(ok?'PAID':'SCAN',x,y+70,44,ok?'#178a4c':'#1b2250',1,'#fff')}
const PATH=[[270,640],[710,330],[1210,330],[1650,640]];
window.draw=t=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#070b24');g.addColorStop(1,'#1d1650');c.fillStyle=g;c.fillRect(0,0,W,H);
for(let i=0;i<90;i++)el((i*211+t*4)%1920,(i*97)%620,2.5,2.5,`rgba(255,255,255,${.3+.3*Math.sin(t*3+i)})`);
cam=key(t,[[0,[420,640,1.45]],[1.8,[440,620,1.45]],[3,[960,500,1]],[8,[960,500,1.03]],[9.2,[1450,640,1.4]],[11,[1470,640,1.45]]]);
layer(.4,()=>{for(let i=0;i<22;i++){const x=i*100-100,h=120+(i*67)%230;rr(x,930-h,86,h+300,4,'#151a46');for(let j=0;j<h/45;j++)for(let k=0;k<2;k++)if((i+j*3+k)%4<2)rr(x+16+k*34,945-h+j*42,18,22,2,'#6a63b8')}});
layer(1,()=>{c.fillStyle='#0d1030';c.fillRect(-300,900,2520,500);
c.setLineDash([4,22]);for(let i=0;i<3;i++)ln([PATH[i],PATH[i+1]],'rgba(120,150,255,.5)',7);c.setLineDash([]);
const legs=[[2,3.6],[4.3,5.9],[6.6,8.2]];
legs.forEach(([a,b],i)=>{const k=P(t,a,b);if(k<=0)return;const p=PATH[i],q=PATH[i+1];ln([p,[L(p[0],q[0],k),L(p[1],q[1],k)]],'#36d6ff',9);if(k<1){for(let j=0;j<7;j++){const m=Math.max(0,k-j*.035);el(L(p[0],q[0],m),L(p[1],q[1],m),24-j*3,24-j*3,`rgba(255,216,74,${1-j*.14})`)}coin(L(p[0],q[0],k),L(p[1],q[1],k),38,t*9)}});
phone(270,640,t,t>2);bank(710,330,'#ff5c8a','YOUR BANK',P(t,3.5,3.9)*(1-P(t,5,5.6)));bank(1210,330,'#46e696','SHOP BANK',P(t,5.8,6.2));
if(t>4)txt('− ₹50',710,120,80,'#ff8aa8',P(t,4,4.5,x=>x));if(t>6.4)txt('+ ₹50',1210,120,80,'#7dff9a',P(t,6.4,6.9,x=>x));
const on=P(t,8.1,8.5);box(1650,640,230,300,'#ffd84a',on);el(1650,610,62,62,'#2a3166');el(1650,610,30,30,'#ffd84a');for(let i=0;i<5;i++)rr(1606+i*20,710,9,40,3,'#8b93c8');
if(t>8.2)for(let i=0;i<3;i++){const r=((t*130+i*60)%180)+80;c.strokeStyle=`rgba(255,216,74,${1-(r-80)/180})`;c.lineWidth=8;for(const d of[0,Math.PI]){c.beginPath();c.arc(1650,610,r,d-.6,d+.6);c.stroke()}}
person(100,915,.8,{t,shirt:'#e76f51',pants:'#334',skin:'#9c6040',hands:[[-80,-150],[150,-300]]});
person(1850,915,.8,{t,shirt:'#2a9d8f',pants:'#334',skin:'#8d5434',must:true,hands:t>8.6?[[-110,-340],[110,-340]]:undefined});
if(t>8.5){const k=P(t,8.5,9,x=>x);c.save();c.translate(1650,400);c.scale(back(k),back(k));rr(-220,-62,440,124,40,'#fff');poly([[-20,58],[30,58],[0,100]],'#fff');txt('₹50 RECEIVED!',0,0,60,'#178a4c',1,'#fff');c.restore()}});
if(t<2)txt('YOU SCAN...',960,1015,84,'#ffd84a',P(t,.2,.7,x=>x));else if(t<9)txt('WHERE DOES ₹50 GO?',960,1000,84,'#fff',P(t,2.4,3,x=>x));else txt('DONE IN SECONDS',960,1000,100,'#ffd84a',P(t,9.2,9.7,x=>x));
c.font='28px An';c.textAlign='right';c.fillStyle='#aab';c.fillText('SIMPLIFIED',1885,1055)}

