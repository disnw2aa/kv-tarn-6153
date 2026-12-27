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
const LINE={say:"a new rule closes the cheap way",who:'a body builder and the owner',does:'they are about to shake hands when a huge rule board falls between them',object:'a huge falling board NEW X',feels:'happy, then shock',
 ideas:['a huge board falls between two hands about to shake','the cheap price tag turns into a red light','a rubber stamp comes down on the bus frame'],beats:[[.6,'builder walks in with a spanner'],[1.9,'cheap price sign'],[3.2,'hands reach out'],[4.6,'board falls, both jump'],[6.3,'central government, new rule']]};
const DUR=8.0,SFX=[[1.8,587,.3,.03,9],[4.75,60,.6,.1,7],[4.75,120,.3,.05,9],[6.4,440,.5,.03,5]];
const LOCAL=make(SHOPMAN,{shirt:'#e8743b',apron:'#5b6174',pants:'#4a3a30',skin:'#a4633d'});
window.draw=t=>{const k=.55,land=4.7,sh=t>land?sin(t*70)*13*Math.exp(-(t-land)*4):0,cam={x:key(t,[[0,900],[3.2,960],[8,960]]),y:-10+sh,z:key(t,[[0,1],[3.4,1.22],[4.5,1.22],[4.8,1.0],[8,1.05]])};
 sky(k,cam,t);layer(cam,.35,()=>far(k));layer(cam,1,()=>{shop(40,'BODY SHOP',k,t,{empty:1,banana:0,wall:'#8fa0b8',awning:'#3f7fd0'});ground(k);
  // bare bus frame standing behind
  c.save();c.translate(1560,GY+10);el(0,8,420,16,'rgba(0,0,0,.35)');rr(-400,-86,800,26,4,'#59607a');for(let i=0;i<8;i++)ln([[-390+i*111,-80],[-390+i*111,-330]],'#7f8bb0',12);ln([[-394,-330],[392,-330]],'#7f8bb0',14);ln([[-394,-205],[392,-205]],'#7f8bb0',10);for(const q of[-270,250]){el(q,-36,52,52,'#14151f');el(q,-36,28,28,'#cdd3e2')}c.restore();
  const M=walk([[0,240],[1.5,700],[3,740]],1.46),j=t>land?abs(sin(cl((t-land)/.45)*PI))*50:0,back=P(t,land,land+.4)*215,hs=P(t,3.0,3.5)*(1-P(t,land-.05,land+.15));
  person(LOCAL,M.x(t)-back,GY+48-j,1.46,1,{t,...M.gait(t),look:.8,e:emo(t,[[0,'happy'],[1.8,'joy'],[land,'shock'],[6.2,'worry']]),hr:[98,44,hs],hl:t>1.7&&t<3?[70,-40,P(t,1.7,2)*(1-P(t,2.8,3))]:null});
  person(HERO,1150+back*.95,GY+48-j,1.46,-1,{t:t+1,look:.8,e:emo(t,[[0,'calm'],[2,'happy'],[land,'shock'],[6.2,'worry']]),hr:[98,44,hs],sweat:t>5.5?t:undefined});
  // the board falls between them
  const q=cl((t-4.25)/.45),y=lerp(-900,GY+40,q*q);if(t>4.2){c.save();c.translate(945,y);rr(-250,-640,500,650,26,lg(0,-640,0,0,'#27408f','#152457'),'#ffd34a',12);rr(-250,-640,500,120,26,'#d8323f');T('RULE',0,-574,92,'#fff');T('NEW',0,-440,110,'#ffd34a');T('2026',0,-300,170,'#fff');if(t>6.1){const z=pop(t,6.2);c.save();c.scale(z,z);c.restore();c.globalAlpha=P(t,6.1,6.3);T('NEW RULE',0,-140,74,'#7dffb5','center',0,440);c.globalAlpha=1}c.restore()}
  if(t>land)for(let i=0;i<12;i++){const u=(t-land)*1.3;if(u<1)el(945+(i-5.5)*70*(1+u*.8),GY+34-sin(i*3)*22-u*50,30*(1-u*.5),20*(1-u*.5),`rgba(230,205,170,${.75*(1-u)})`)}
 });grade(k,.35);
 const o=1-P(t,4.2,4.4);if(o>.02){c.save();c.globalAlpha=o;plate(960,218,pop(t,1.75),'CHEAP!','#7dffb5',84);c.restore()}};
