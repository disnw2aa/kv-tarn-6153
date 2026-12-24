// Drawn pointing hand for the subscribe card: fingertip at 0,0, drawn into the 2D context c. No picture, no watermark.
function drawHand(c){
 const parts=[[-14,0,28,112,14],[12,64,27,60,13],[37,70,27,58,13],[62,78,25,54,12],[-14,88,101,72,24]];
 const sh=()=>{for(const [x,y,w,h,q] of parts){c.beginPath();c.roundRect(x,y,w,h,q);c.fill();if(c.lineWidth>3)c.stroke()}
  c.save();c.translate(-20,112);c.rotate(-.55);c.beginPath();c.roundRect(-13,-34,27,72,13);c.fill();if(c.lineWidth>3)c.stroke();c.restore()};
 c.save();c.rotate(-.3);c.lineJoin='round';c.strokeStyle=c.fillStyle='#4a1d10';c.lineWidth=8;sh();c.lineWidth=1;c.shadowColor='transparent';c.fillStyle='#e9b184';sh();
 c.strokeStyle='#4a1d10';c.lineWidth=3;c.lineCap='round';for(const x of [13,38,63]){c.beginPath();c.moveTo(x,84);c.lineTo(x,120);c.stroke()}
 c.fillStyle='#f6cda6';c.beginPath();c.roundRect(-7,5,14,17,7);c.fill();
 c.fillStyle='#4a1d10';c.beginPath();c.roundRect(-20,152,112,36,8);c.fill();c.fillStyle='#fff1cf';c.beginPath();c.roundRect(-16,156,104,28,5);c.fill();
 c.fillStyle='#4a1d10';c.beginPath();c.roundRect(-22,180,116,46,14);c.fill();c.fillStyle='#17878a';c.beginPath();c.roundRect(-18,184,108,38,10);c.fill();c.restore()}
