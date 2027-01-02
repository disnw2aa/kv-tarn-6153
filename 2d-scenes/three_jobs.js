// kit: people
const HERO=make(MAN,{shirt:'#f3ecd9',pants:null,wrap:'#fbf7ec',border:'#b0262e',skin:'#b0703f'});
// old cream and blue bus seen from the side, x = left, y = ground
function oldBus(x,y,s,t,a=0){c.save();c.translate(x,y);c.scale(s,s);el(300,8,340,16,'rgba(20,8,30,.28)');rr(40,-330,470,250,14,'#f3e4bd','#22436e',6);rr(20,-356,510,36,18,'#fff4d6','#c9b283',4);rr(40,-170,470,90,8,'#2f5d92');for(let i=0;i<5;i++){rr(62+i*90,-306,74,112,8,'#33506b');el(100+i*90,-226,21,23,['#b0703f','#8f5a38','#c98556','#a4633d','#b9744a'][i]);rr(80+i*90,-210,40,16,8,['#fff','#e8743b','#f1ead8','#8d2f7c','#fff'][i])}rr(510,-210,120,120,14,'#2f5d92');rr(616,-216,26,126,8,'#d8a93a');el(650,-170,18,20,'#fff2b0');rr(20,-90,640,18,6,'#1b2c44');for(const q of[130,540]){el(q,-48,58,58,'#20222c');el(q,-48,44,44,'#b98a4a');for(let i=0;i<8;i++)ln([[q,-48],[q+cos(a+i*PI/4)*42,-48+sin(a+i*PI/4)*42]],'#6b4a22',6);el(q,-48,11,11,'#6b4a22')}c.restore()}
function gopuram(x,y,s,k){c.save();c.translate(x,y);c.scale(s,s);const col=['#c08a5c','#a9764c','#c99a68','#b3804f','#d0a574'];for(let i=0;i<7;i++){const w=300-i*34;rr(-w/2,-130-i*64,w,66,4,dk(col[i%5],k*.3));for(let j=0;j<7-i*.5;j++)el(-w/2+20+j*(w-40)/(6.4-i*.5),-96-i*64,9,16,['#e2c58f','#7fa9a3','#cf8f7a'][(i+j)%3]);rr(-w/2-8,-134-i*64,w+16,12,4,dk(col[i%5],.25));rr(-13,-116-i*64,26,44,10,'#4a2f1c')}rr(-170,-70,340,76,4,dk('#b9906a',k*.3));rr(-36,-66,72,72,30,'#3a2418');rr(-46,-594,92,42,20,'#a9764c');for(let j=0;j<5;j++)el(-36+j*18,-604,6,15,'#ffd34a');c.restore()}
const LINE={say:"he leaves three jobs one after another and goes to his town",who:'a man in a white dhoti',does:'walks past three doors and throws away one thing at each, arrives at the temple town',object:'black coat, railway flag, bank book',feels:'calm, decided, happy',
ideas:['at every door he throws something over his shoulder and walks on','three chairs fall behind him like dominoes','three letters burn in three lamps'],beats:[[.3,'coat flies back at the court door'],[1.3,'green flag flies at the railway door'],[2.3,'ledger flies at the bank door'],[3.4,'temple tower, he smiles']]};
const DUR=4.47,SFX=[[.4,420,.12,.03,20],[1.4,420,.12,.03,20],[2.2,420,.12,.03,20],[3.4,523,.7,.04,4]];
const M=walk([[0,300],[3.1,2560],[3.7,2760],[4.47,2780]],1.5);
const door=(x,n,col)=>{rr(x,GY-470,440,416,8,'#eadfc6');rr(x-16,GY-500,472,46,8,col);rr(x+40,GY-440,360,92,10,col);T(n,x+220,GY-392,72,'#fff','center',0,330);rr(x+140,GY-320,160,266,6,'#5a3422');rr(x+156,GY-304,128,250,4,'#2a1a12')};
window.draw=t=>{const k=key(t,[[0,.3],[4.4,.5]]),x=M.x(t),cam={x:key(t,[[0,900],[.4,960],[3.2,2760],[4.47,2900]]),y:key(t,[[3,0],[4,-30]]),z:key(t,[[0,1.12],[3,1.1],[4,1]])};
sky(k,cam,t);layer(cam,.35,()=>far(k,-700,26));layer(cam,1,()=>{door(420,'LAWYER','#8c1f3a');door(1130,'RAILWAY','#1f7a5a');door(1840,'BANK','#24407f');gopuram(3330,GY-50,1.15,k);palm(2950,GY-10,1,t,k);palm(3700,GY-10,1.1,t,k);ground(k,{});rr(2980,GY-60-170,20,230,4,'#7a4a2c');rr(2850,GY-340,290,120,12,'#2f8a4a','#fff',6);T('MY TOWN',2995,GY-278,80,'#fff','center',0,240);
 const fly=(a,fn)=>{if(t>a){const q=t-a,X=M.x(a)+20-q*240,Y=GY-330-q*520+q*q*620;c.save();c.translate(X,min(GY+20,Y));c.rotate(Y<GY+20?-q*5:.2);fn();c.restore()}};
 fly(.35,()=>{poly([[-60,-50],[60,-50],[84,70],[16,60],[0,20],[-16,60],[-84,70]],'#1c1a24');poly([[-20,-50],[20,-50],[0,-6]],'#fff')});
 fly(1.35,()=>{ln([[-50,60],[40,-60]],'#7a4a2c',9);poly([[40,-60],[130,-40],[110,30],[14,-20]],'#2fa25a')});
 fly(2.15,()=>{rr(-60,-44,120,88,8,'#24407f','#ffcf33',6);rr(-44,-30,88,60,4,'#fff6de')});
 const th=max(...[.35,1.35,2.15].map(a=>key(t,[[a-.25,0],[a,1],[a+.3,0]])));
 person(HERO,x,GY+46,1.5,1,{t,...M.gait(t),hl:[-40,-120,th],look:.8,e:emo(t,[[0,'calm'],[3,'happy'],[3.6,'joy']])});
});grade(k,.35)};
