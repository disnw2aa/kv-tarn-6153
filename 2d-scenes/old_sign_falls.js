// kit: people
const LINE={say:"she holds a decision, it falls and another one takes its place",who:'a woman in a maroon saree',does:'runs to the Friday board and holds it, it falls, a Monday board comes up',object:'two wooden sign boards',feels:'hope, effort, shock',
ideas:['she holds up a falling sign board while another one grows out of the ground','a sand house washed away','a stamp wiped off by rain'],beats:[[.4,'runs to the leaning board'],[1.4,'pushes against it'],[2.6,'board falls, dust'],[3.1,'Monday board jumps up']]};
const DUR=3.99,SFX=[[2.75,110,.35,.05,9],[3.15,330,.3,.03,8]];
const W1=make(LADY,{wrap:'#8c1f3a',border:'#e0b23c',shirt:'#6b1830'}),M=walk([[0,420],[.95,800]]);
const sign=(x,a,txt,col,up=0,off=0,sq=1)=>{c.save();c.translate(x,GY+40+up);c.scale(1,sq);c.rotate(a);rr(-16,-330,32,340,6,'#7a4a2c');rr(-300+off,-560,600,240,18,col,'#5a3422',12);for(const q of[-272,272])el(q+off,-530,9,9,'#3a2418');T(txt,off,-436,132,'#fff','center',12,540);c.restore()};
window.draw=t=>{const k=.45,f=key(t,[[0,.02],[.9,.16],[1.5,.05],[2.2,.17],[2.75,.2]]),sq=key(t,[[2.25,1],[2.75,.09]],x=>x*x),z=key(t,[[0,1],[1.6,1.08],[2.6,1.02],[3.99,1.06]]),cam={x:key(t,[[0,930],[3.99,1000]]),y:0,z};
sky(k,cam,t);layer(cam,.35,()=>far(k,-700,18));layer(cam,1,()=>{palm(160,GY-10,1,t,k);palm(1800,GY-10,1.1,t,k);ground(k);
 const r=pop(t,2.85,.5);c.save();c.beginPath();c.rect(-600,-600,4200,GY+640);c.clip();if(r>0)sign(1420,0,'MONDAY','#1f7a5a',640*(1-r));c.restore();
 sign(900,f,'FRIDAY','#c2453f',0,262,sq);const back_=P(t,2.3,2.9);
 person(W1,M.x(t)-back_*130,GY+44,1.5,1,{t,...M.gait(t),lean:key(t,[[.8,0],[1.2,.3],[2.1,.26],[2.6,-.12]]),hl:[86,-60,P(t,.8,1.1)*(1-back_)],hr:[88,10,P(t,.8,1.1)*(1-back_)],look:.8,e:emo(t,[[0,'worry'],[1,'angry'],[2.4,'shock'],[3.3,'sad']])});
 if(t>2.72){const q=t-2.72;for(let i=0;i<12;i++){c.globalAlpha=max(0,.6-q*.6);el(800+i*50,GY+20-q*50*(i%3+1),40+q*50,24+q*30,'#e8d3ae');c.globalAlpha=1}}
});grade(k,.4)};
