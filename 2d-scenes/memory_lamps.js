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
const LINE={say:"lamps in memory of people, quiet and respectful",who:'nobody, only lamps',does:'X small lamps light up in the dark, one for each person',object:'oil lamps on still water',feels:'quiet, sad',
 ideas:['145 lamps on dark water, one for each person','an empty bus stand where nobody comes to board','a wall of 145 empty berths with a flower on each'],beats:[[.2,'first lamps'],[1.3,'lamps spread'],[2.2,'145 appears'],[3.6,'light settles']]};
const DUR=4.54,SFX=[[.3,294,1.2,.03,2],[2.2,220,1.6,.04,2]];
window.draw=t=>{c.fillStyle=lg(0,0,0,H,'#070b22','#152048','#0a1230');c.fillRect(0,0,W,H);const R=rng(8);for(let i=0;i<60;i++)el(R()*W,R()*430,2,2,`rgba(255,255,255,${.25+.35*abs(sin(t+i))})`);
 // far hills and still water
 c.fillStyle='#0b1230';c.beginPath();c.moveTo(0,560);for(let x=0;x<=W;x+=20)c.lineTo(x,470-50*sin(x/250+1)-26*sin(x/90));c.lineTo(W,560);c.fill();c.fillStyle=lg(0,540,0,H,'#1b2a5c','#060a1c');c.fillRect(0,540,W,H);
 let n=0;for(let r=0;r<9;r++){const m=r<8?16:17,s=.42+r*.085,y=575+r*r*3.6+r*26;for(let i=0;i<m;i++){const on=P(t,.1+((n*37)%145)/145*1.9,.35+((n*37)%145)/145*1.9);n++;const x=W/2+(i-(m-1)/2)*(1700/16)*(.62+r*.052)+sin(t*.6+i+r)*4,f=1+.16*sin(t*9+n);if(on<=0)continue;c.globalAlpha=on*.5;const g=c.createRadialGradient(x,y-16*s,0,x,y-16*s,70*s);g.addColorStop(0,'rgba(255,190,90,.9)');g.addColorStop(1,'rgba(255,150,50,0)');c.fillStyle=g;c.fillRect(x-70*s,y-86*s,140*s,140*s);c.globalAlpha=on*.35;el(x,y+34*s,7*s,24*s*f,'#ffb052');c.globalAlpha=on;c.fillStyle='#a8622c';c.beginPath();c.ellipse(x,y,30*s,13*s,0,0,PI);c.fill();el(x,y,30*s,8*s,'#7a3f1a');el(x,y-20*s,8*s,19*s*f,'#ffcf5a');el(x,y-14*s,4*s,10*s,'#fff6d8');c.globalAlpha=1}}
 const k=P(t,2.0,2.7);c.globalAlpha=k;T('100 PEOPLE',W/2,340,210,'#fff2d0','center',16);c.globalAlpha=1};
