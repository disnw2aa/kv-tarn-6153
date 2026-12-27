// kit: people
const HERO=make(MAN,{shirt:'#8fb8ea',pants:'#39415f',skin:'#b9744a'});
// a long sleeper bus seen from the side, wheels on y; o: sleepers, lights 0..1, roll
function sbus(x,y,s,col,t,o={}){c.save();c.translate(x,y);c.scale(s*(o.d||1),s);el(0,6,560,20,'rgba(10,6,30,.4)');const b=o.vib?sin(t*30)*1.5:0;c.translate(0,b);
 rr(-540,-372,1080,336,38,lg(0,-372,0,-36,lt(col,.35),col,dk(col,.3)));rr(-540,-372,1080,30,26,dk(col,.35));rr(-540,-118,1080,16,0,'#ffcf33');rr(-540,-96,1080,8,0,'rgba(255,255,255,.7)');
 const lit=o.lit??1;for(let d=0;d<2;d++)for(let i=0;i<7;i++){const X=-506+i*124,Y=-326+d*102;rr(X,Y,110,84,10,mix('#33415f','#ffd98a',lit),dk(col,.5),5);if(o.sleep!==0){rr(X+6,Y+52,98,26,8,i%2?'#4f7fd6':'#d8565f');el(X+26,Y+46,15,16,['#b9744a','#c98556','#a4633d'][(i+d)%3]);el(X+22,Y+38,16,11,'#1c1216')}}
 rr(376,-326,140,236,14,mix('#33415f','#bfe8ff',.75),dk(col,.5),6);el(520,-78,12,17,'#fff6c8');rr(-548,-66,20,34,5,'#ff465a');
 for(const q of[-360,-250,330]){el(q,-40,58,58,'#14151f');el(q,-40,34,34,'#cdd3e2');for(let i=0;i<5;i++)el(q+cos((o.roll||0)+i*1.257)*21,-40+sin((o.roll||0)+i*1.257)*21,6,6,'#59607a')}c.restore()}
const plate=(x,y,k,s,col,z=84,w=0,f='rgba(16,12,36,.94)')=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);c.font=`${z}px Ta,An`;const W1=w||c.measureText(s).width*1.05+80;rr(-W1/2,-z*.78,W1,z*1.56,24,f,col,7);T(s,0,z*.05,z,col,'center',0,W1-50);c.restore()};
const HELP=make(YOUTH,{shirt:'#a8a24a',pants:'#4d4a2c'}),DRV2=make(MAN,{shirt:'#d0ab58',pants:'#6d5a35',skin:'#a4633d'}),OFFC=make(MAN,{shirt:'#c2a269',pants:'#5d4c2c',skin:'#a4633d',belly:8}),PAX=make(YOUTH,{shirt:'#e5604d',pants:'#2f3f66'}),STR=make(MAN,{shirt:'#3b3947',pants:'#23222c',skin:'#a4633d',must:0});
const fade=(a,fn)=>{if(a<=.02)return;c.save();c.globalAlpha=a;fn();c.restore()};
const cap=(x,y,s,d=1)=>{c.save();c.translate(x,y);c.scale(s*d,s);rr(-46,-30,92,34,14,'#5d4c2c');poly([[20,-2],[78,6],[74,16],[18,8]],'#3b3020');rr(-46,-6,92,10,3,'#2b2218');el(4,-14,9,9,'#ffcf33');c.restore()};
const dust=(x,y,t,n=5,d=-1)=>{for(let i=0;i<n;i++){const q=(t*1.5+i/n)%1;el(x+d*q*150,y-q*34,14+q*26,10+q*15,`rgba(215,190,150,${.6*(1-q)})`)}};
const box3=(x,y,w,h)=>{rr(x-w/2,y-h,w,h,6,lg(0,y-h,0,y,'#d29a5a','#a86c34'));rr(x-w*.09,y-h,w*.18,h,0,'#e6c08a');rr(x-w/2,y-h,w,10,4,'#e0ac6c')};
const pile=(x,y,n,r=24)=>{for(let i=0;i<n;i++){const q=i%5,l=floor(i/5);coin(x+(q-2)*r*1.5+(l%2)*8,y-l*r*.8,r)}};
const scr=(x,y,w,h,k,fn)=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);rr(-w/2-20,-h/2-20,w+40,h+40,46,'#0d0f1c','#3d4468',7);c.beginPath();c.roundRect(-w/2,-h/2,w,h,30);c.clip();fn();c.restore()};
const star=(x,y,r,f)=>{const p=[];for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,q=i%2?r*.45:r;p.push([x+cos(a)*q,y+sin(a)*q])}poly(p,f)};
const LINE={say:"after a long fight the target comes in sight",who:'the owner in a small boat',does:'rows past number buoys towards the shore',object:'boat, buoys, shore',feels:'tired, then joy',ideas:['he rows past buoys X, X, X until he sees the shore','he climbs a pole with numbers','a lighthouse counts passengers'],beats:[[.4,'28'],[1.8,'29'],[4.5,'31'],[5.9,'sees the shore']]};
const DUR=6.96,SFX=[[.4,392,.3,.03,8],[1.8,440,.3,.03,8],[4.5,587,.4,.035,7],[5.9,784,.5,.035,5]];
window.draw=t=>{const k=key(t,[[0,.98],[7,.62]]),x=key(t,[[0,360],[1.8,820],[4.4,1660],[7,2080]],q=>q),cam={x:x+330,y:-20,z:1.05};sky(k,{x:960,y:0,z:1},t);const wv=(X,o)=>sin(X/110+t*1.6+o)*13;layer(cam,1,()=>{
 for(let r=0;r<2;r++){c.fillStyle=['#2f7fb8','#1f629a'][r];c.beginPath();c.moveTo(-900,1500);for(let X=-900;X<=4200;X+=20)c.lineTo(X,760+r*0+wv(X,r));c.lineTo(4200,1500);c.fill();if(!r)for(const[n,X]of[[18,620],[19,1130],[21,1880]]){const q=x>X-280?1:.55,yy=742+wv(X,0);ln([[X,yy],[X,yy-150]],'#eef2fb',12);poly([[X-54,yy+20],[X+54,yy+20],[X+30,yy-40],[X-30,yy-40]],n>20?'#2fc46b':'#d8323f');rr(X-88,yy-280,176,138,24,x>X-280?(n>20?'#0d5a3c':'#7a1424'):'#22305e','#fff',8);T(n,X,yy-208,110,'#fff')}
  if(!r){const y=770+wv(x,0),s=sin(t*3.4);c.save();c.translate(x,y);c.rotate(sin(t*1.6)*.04);person(HERO,-20,10,1.3,1,{t,sit:1,seat:40,noshadow:1,look:.8,lean:.12+s*.16,feet:[[70,-8],[60,-6]],e:emo(t,[[0,'worry'],[1.8,'calm'],[4.5,'happy'],[5.8,'joy']]),hl:t>5.8?[60,-90,P(t,5.8,6.1)]:[70+s*22,58,1],hr:[78+s*22,62,1],sweat:t<4.5?t:undefined});poly([[-210,-26],[230,-30],[170,64],[-150,64]],'#a8622c');rr(-216,-38,452,20,8,'#c98435');ln([[70+s*30,-70],[150-s*70,80]],'#6d3f26',14);c.restore()}}
 for(let i=0;i<14;i++){const X=x-900+((i*190-t*60)%2300+2300)%2300;if(X<2280)ln([[X,850+i%3*50],[X+80,850+i%3*50]],'rgba(255,255,255,.35)',6)}
 // shore
 c.fillStyle='#e6c787';c.beginPath();c.moveTo(2200,1300);c.quadraticCurveTo(2420,760,2900,690);c.lineTo(4200,660);c.lineTo(4200,1300);c.lineTo(2250,1300);c.fill();c.save();c.translate(0,-215);palm(2720,GY-10,.95,t,k);palm(2990,GY-20,1.15,t+2,k);c.restore();
});grade(k,.35);
 plate(1330,320,pop(t,5.7),'LAND AHEAD!','#7dffb5',110)};
