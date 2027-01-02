// kit: people
const LINE={say:"a very long name is shortened to three letters",who:'a sign painter on a ladder',does:'pushes a much too long name board together until three letters are left',object:'very long name board',feels:'tired, then happy',
ideas:['a name board so long that it sticks out on both sides is pushed together to three letters','a visiting card that unrolls to the floor','a postman reading a name until night'],beats:[[.3,'long board slides in word by word'],[2.2,'he pushes it together'],[3.2,'three letters jump out']]};
const DUR=4.22,SFX=[[2.3,500,.2,.03,10],[3.2,392,.5,.05,5],[3.35,587,.6,.04,5]];
const PNT=make(YOUTH,{shirt:'#e8743b',pants:'#3b4a7a'});
window.draw=t=>{const k=.45,s=P(t,2.15,3.1),cam={x:960,y:key(t,[[0,-62],[4.2,-66]]),z:key(t,[[0,1],[2.1,1],[3.3,1.06],[4.2,1.08]])};
sky(k,cam,t);layer(cam,.35,()=>far(k,-700,18));layer(cam,1,()=>{palm(90,GY-10,1,t,k);rr(360,GY-480,1200,430,8,'#e9c79a');rr(330,GY-506,1260,44,8,'#c9573a');rr(820,GY-300,280,250,6,'#6d3a20');for(const q of[450,1230]){rr(q,GY-290,240,150,6,'#7fb7d6','#5a3422',9);for(const z of[60,120,180])ln([[q+z,GY-288],[q+z,GY-142]],'#5a3422',5)}ground(k);kolam(960);
 const w=lerp(1860,620,s),y=GY-590;ln([[960-w*.4,y-130],[960-w*.4,y-60]],'#4a2f1c',8);ln([[960+w*.4,y-130],[960+w*.4,y-60]],'#4a2f1c',8);rr(960-w/2,y-76,w,176,16,'#22436e','#ffcf33',10);
 if(s<.5){c.globalAlpha=1-s*2;const nm=['A VERY LONG','AND OLD','FAMILY','SHOP NAME'],at=[.05,.6,1.1,1.6];c.save();c.translate(960-w/2+34,y+14);c.scale(w/1860,1);let X=0;nm.forEach((n,i)=>{const p=pop(t,at[i]),a0=c.globalAlpha;if(p>0){c.globalAlpha=a0*cl(p);T(n,X,(1-p)*40,72,'#fff','left');X+=c.measureText(n).width+26;c.globalAlpha=a0}});c.restore();c.globalAlpha=1}
 'ABC'.split('').forEach((l,i)=>{const p=pop(t,3.0+i*.1);if(p>0){c.save();c.translate(790+i*170,y+14);c.scale(p,p);T(l,0,24,140,'#ffe100');c.restore()}});
 const x=lerp(1790,1400,s);for(const q of[-52,52])ln([[x+q,GY+50],[x+q*.7,GY-430]],'#9a6a3c',13);for(let i=0;i<8;i++)ln([[x-50+i*2,GY+10-i*58],[x+50-i*2,GY+10-i*58]],'#9a6a3c',10);
 person(PNT,x,GY-165,1.3,-1,{t,hl:[lerp(86,96,s),-60+sin(t*9)*6*(1-s),1],hr:[80,-30,s],lean:s*(1-P(t,3.1,3.4))*.25,look:.9,noshadow:1,gy:-.4,sweat:t<3?t:undefined,e:emo(t,[[0,'worry'],[2.1,'angry'],[3.1,'joy']])});
});grade(k,.35)};
