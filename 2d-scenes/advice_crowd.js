// kit: people
const LINE={say:"relatives come from everywhere to give advice",who:'relatives',does:'pop out from door, windows and roof and all talk at once',object:'speech bubbles',feels:'helpless young man, excited relatives',
ideas:['relatives pop up from every window of his house with advice','advice falls like rain on an umbrella','phone explodes with missed calls'],beats:[[.3,'he sits with tea, alone'],[1.0,'first relatives pop up'],[1.9,'more relatives and bubbles'],[2.6,'he hides under a towel']]};
const DUR=3.66,SFX=[[1.0,500,.08,.04,25],[1.4,560,.08,.04,25],[1.8,620,.08,.04,25],[2.1,680,.08,.04,25]];
const Y1=make(YOUTH,{shirt:'#48b96a',pants:'#39415f'}),U1=make(MAN,{shirt:'#e8743b'}),U2=make(OLD,{}),A1=make(LADY,{}),A2=make(GRANDMA,{}),U3=make(OFFICE,{must:1,tie:'#2f8a4a'});
const bub=(x,y,k,s,col,w=430)=>{if(k<=.02)return;c.save();c.translate(x,y);c.scale(k,k);poly([[-20,40],[30,40],[0,96]],'#fff');rr(-w/2,-58,w,116,30,'#fff',col,7);T(s,0,2,72,col,'center',0,w-44);c.restore()};
window.draw=t=>{const k=.45,cam={x:960,y:key(t,[[0,60],[1,0]]),z:key(t,[[0,1.3],[1,1],[3.66,1.05]])},sh=t>1&&t<3?sin(t*40)*1.5:0;cam.x+=sh;
sky(k,cam,t);layer(cam,.35,()=>far(k,-700,18));layer(cam,1,()=>{
 rr(300,GY-560,1320,510,8,'#f0c27a');rr(270,GY-590,1380,46,8,'#c9573a');
 const win=(x,B,a,d)=>{rr(x-14,GY-454,308,268,8,'#7a4a2c');rr(x,GY-440,280,240,4,'#3a2a30');c.save();c.beginPath();c.rect(x,GY-460,280,260);c.clip();const p=pop(t,a);if(p>0)person(B,x+140,GY+128+(1-p)*420,1.42,d,{t,look:.7,hl:[74,-50+sin(t*14+x)*26,1],e:EMO[sin(t*10+x)>0?'joy':'happy'],noshadow:1});c.restore();rr(x-20,GY-204,320,22,4,'#c9b49a')};
 win(360,A1,1.0,1);win(1280,U2,1.4,-1);rr(810,GY-400,300,350,6,'#7a4a2c');rr(826,GY-384,268,334,4,'#3a2a30');ground(k);
 const p3=pop(t,1.75,.5);if(p3>0)person(U1,lerp(-260,160,cl(p3)),GY+60,1.5,1,{t,hl:[90,-60+sin(t*13)*24,1],look:.9,e:EMO.joy});
 const p4=pop(t,2.0,.5);if(p4>0)person(A2,lerp(2200,1770,cl(p4)),GY+60,1.5,-1,{t,hl:[84,-70+sin(t*15)*22,1],look:.9,e:EMO.happy});
 stool(960,GY+70,1.5);const hd=P(t,2.4,2.8);person(Y1,950,GY+70,1.45,1,{t,sit:1,seat:102,hl:hd>.02?[34,-70,hd]:[78,20,1],hr:[-20,-70,hd],tilt:hd*.25,lean:hd*.12,look:sin(t*3),e:emo(t,[[0,'calm'],[1,'shock'],[1.9,'worry'],[2.6,'cry']])});
 bub(470,GY-640,pop(t,1.25),'WHY THIS?','#8d2f7c',420);bub(1460,GY-640,pop(t,1.6),'SEE MY SON','#2f6b3c',460);bub(960,GY-648,pop(t,2.05),'KEEP YOUR JOB!','#c2453f',450);
});grade(k,.35)};
