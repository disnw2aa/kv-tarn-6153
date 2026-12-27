// Tamil + English mix on screen (user rule 2026-12-27). Loaded only with TEXT=mix; without it every kit draws exactly as before.
// The kits call mixText(words, size, y): fixed English words become Tamil, Tamil letters get a size and height that sit well beside the English font.
window.mixFont='Ta,';
const MIX_TAMIL=/[\u0B80-\u0BFF]/,MIX_WORDS={'EXAMPLE NUMBERS':'உதாரண கணக்கு','SIMPLIFIED':'சுருக்கமா','YEARS':'வருஷம்','TOTAL':'மொத்தம்','LEFT':'மிச்சம்','ONLY THIS LEFT':'மிச்சம்','HIDDEN COST':'மறைஞ்ச செலவு','HIDDEN':'மறைஞ்சது',
'EXPENSES':'செலவு','SPENT':'செலவானது','BALANCE':'மிச்சம்','BILL':'BILL','MESSAGES':'MESSAGES','START':'முதல்ல','STOP HERE':'இங்கயே STOP','YOU CAN GO':'நீங்க போகலாம்','YOU':'நீங்க','YOU SEE':'கண்ணுக்கு','THIS':'தெரியுறது','YOU DO NOT':'கண்ணுக்கு','SEE THIS':'தெரியாதது',
'SAVINGS GONE':'சேமிப்பு காலி','ONE SHOCK IS ENOUGH':'ஒரு அடி போதும்','MONEY BUS':'பண வண்டி','GO UP':'மேல போகும்','FALL DOWN':'கீழ விழும்','BUT THEN...':'ஆனா அப்புறம்...','ICE CREAM':'ICE CREAM','OPEN':'OPEN'};
window.mixWord=s=>{s=String(s);let m=s.match(/^(\d+) OUT OF (\d+)$/);if(m)return`${m[2]}-ல ${m[1]} பேர்`;m=s.match(/^(HIDDEN|TOTAL)(: .*)$/);if(m)return MIX_WORDS[m[1]]+m[2];return(MIX_WORDS[s]??s).replace(/(₹[\d.,]+) LAKH\b/g,'$1 லட்சம்').replace(/(₹[\d.,]+) CRORE\b/g,'$1 கோடி')};
// readable on a phone: every word at least 38 px high on the finished 1920 screen (30 in the box beside the presenter), nothing in the lowest 45 px.
// The biggest size a word reaches counts, so words that are still popping in give no false alarm.
let MIX_SEEN=new Map();
window.mixLook=(c,s,z,y,box)=>{if(!/[A-Za-z\u0B80-\u0BFF]{2}/.test(s)||/^(உதாரண கணக்கு|சுருக்கமா|RPM|FUEL)$/.test(s))return;const m=c.getTransform(),k=Math.hypot(m.b,m.d),px=z*k*(box?.65:1),id=(box?'box ':'')+s,o=MIX_SEEN.get(id);if(!o||px>=o.px-.5)MIX_SEEN.set(id,{s,px,y:Math.abs(m.b)<.3*k?m.d*y+m.f:0,box})};
window.mixProblems=()=>{const e=[];for(const o of MIX_SEEN.values()){if(o.px<(o.box?30:38))e.push(`too small to read (${Math.round(o.px)} px${o.box?' in the box':''}), use a shorter word: ${o.s}`);if(!o.box&&o.y>1035)e.push(`too low on the screen: ${o.s}`)}MIX_SEEN=new Map();return e};
window.mixText=(s,z,y)=>{s=mixWord(s);return MIX_TAMIL.test(s)?[s,z*.94,y-z*.07]:[s,z,y]};
