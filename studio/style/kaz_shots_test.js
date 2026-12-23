// ---------- characters ----------
const YOU = { cols: PAL.red, hat: 'bandana', hatCol: '#d8312b', dotCol: '#fff' };
const PATCH = { cols: PAL.yellow, hat: 'bandana', hatCol: '#6c43c0', dotCol: '#fff' };
const SAILOR = { cols: PAL.blue, hat: 'sailor', belt: false };
const C = (base, extra) => Object.assign({}, base, extra);
const walkLegs = (t, sp = 9, amp = .55) => ({ L: [Math.sin(t * sp) * amp + .05, -Math.max(0, Math.sin(t * sp + 1)) * .7], R: [-Math.sin(t * sp) * amp + .05, -Math.max(0, -Math.sin(t * sp + 1)) * .7] });
const walkArms = (t, sp = 9, amp = .6) => ({ L: [.3 - Math.sin(t * sp) * amp, -.3], R: [.3 + Math.sin(t * sp) * amp, -.3] });
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);

// deck background (sky, sea, pillars, bulwark, floor)
function deckBG(ctx, t, cam, o = {}) {
  applyCam(ctx, cam, .08); drawSky(ctx, o.skyTop, o.skyBot);
  if (o.sun) { applyCam(ctx, cam, .1); drawSun(ctx, o.sun[0], o.sun[1], o.sun[2], t, o.sunPow || 1); }
  applyCam(ctx, cam, .14);
  drawCloud(ctx, 160 + t * 6, 260, 120, 1); drawCloud(ctx, 760 + t * 4, 150, 90, 2); drawCloud(ctx, 1050 + t * 5, 420, 70, 3, .9); drawCloud(ctx, -100 + t * 5, 520, 80, 4, .9);
  applyCam(ctx, cam, .3); drawPillars(ctx, o.horizon || 760, o.set || 'A');
  applyCam(ctx, cam, .45); drawSea(ctx, o.horizon || 760, t);
  if (o.farShip) { drawShip(ctx, o.farShip[0], (o.horizon || 760) + 40, o.farShip[1], t, { skull: true, flag: '#1b1820', hull: '#3d2a2a', ph: 1 }); }
  applyCam(ctx, cam, 1);
  drawBulwark(ctx, o.back || 1000, o.wallH || 140);
  drawDeckFloor(ctx, o.back || 1000, o.vx || 540);
}
function caribbeanHeat(ctx, a) { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'screen'; const g = ctx.createRadialGradient(900, 200, 50, 900, 200, 1500); g.addColorStop(0, `rgba(255,220,120,${.55 * a})`); g.addColorStop(1, `rgba(255,170,60,${.12 * a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); }


const SHOTS = [];
window.NO_CAPS = true;
const HERO = { cols: ['#7fb6e8', '#f6f1e8'] };
function titleTag(ctx, a, b, oy=0) {
  ctx.save(); ctx.setTransform(1,0,0,1,0,oy);
  rrect(ctx, 150, 150, 780, 220, 44); ctx.fillStyle = 'rgba(18,16,24,.92)'; ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = '#fff'; ctx.stroke();
  text(ctx, a, 540, 235, 60, '#fff', INK, 0); text(ctx, b, 540, 325, 88, '#ffd23a', INK, 0);
  ctx.restore();
}

function grade(ctx, warm=.5) {
  ctx.save(); ctx.setTransform(1,0,0,1,0,0);
  ctx.globalCompositeOperation='soft-light'; ctx.fillStyle=`rgba(255,190,120,${.35*warm})`; ctx.fillRect(0,0,W,H);
  ctx.globalCompositeOperation='source-over';
  const v=ctx.createRadialGradient(540,900,500,540,900,1400); v.addColorStop(0,'rgba(0,0,0,0)'); v.addColorStop(1,'rgba(20,10,30,.45)');
  ctx.fillStyle=v; ctx.fillRect(0,0,W,H); ctx.restore();
}
function rays(ctx, x, y, n, len, a) {
  ctx.save(); ctx.setTransform(1,0,0,1,0,0); ctx.globalCompositeOperation='screen';
  for (let k=0;k<n;k++){ const ang=Math.PI*.55+k*.16; ctx.beginPath(); ctx.moveTo(x,y);
    ctx.lineTo(x+Math.cos(ang-.035)*len, y+Math.sin(ang-.035)*len); ctx.lineTo(x+Math.cos(ang+.035)*len, y+Math.sin(ang+.035)*len); ctx.closePath();
    const g=ctx.createLinearGradient(x,y,x+Math.cos(ang)*len,y+Math.sin(ang)*len); g.addColorStop(0,`rgba(255,240,200,${a})`); g.addColorStop(1,'rgba(255,240,200,0)'); ctx.fillStyle=g; ctx.fill(); }
  ctx.restore();
}
function bird(ctx,x,y,s){ ctx.save(); ctx.translate(x,y); ctx.scale(s,s); ctx.beginPath(); ctx.moveTo(-20,0); ctx.quadraticCurveTo(-10,-12,0,0); ctx.quadraticCurveTo(10,-12,20,0); ctx.lineWidth=4; ctx.strokeStyle=INK; ctx.lineCap='round'; ctx.stroke(); ctx.restore(); }
function tinyCrew(ctx,x,y){ for(let k=0;k<3;k++){ drawStick(ctx,{cols:PAL.blue,x:x+k*26,y:y,s:70,hat:'sailor',face:{eyes:'wide',mouth:'o'},arms:{L:[2.6,.2],R:[2.6,.2]},shadow:false}); } }

function house(ctx,x,base,w,h,wall,roof,seed){
  ctx.save();
  path(ctx,[[x,base],[x+w,base],[x+w,base-h],[x,base-h]]); fillStroke(ctx,wall,5);
  path(ctx,[[x-20,base-h],[x+w/2,base-h-h*.55],[x+w+20,base-h]]); fillStroke(ctx,roof,5);
  for(const [wx,wy] of [[.18,.35],[.62,.35]]){ rrect(ctx,x+w*wx,base-h+h*wy,w*.2,h*.25,4); fillStroke(ctx,'#ffe9a8',4); }
  rrect(ctx,x+w*.42,base-h*.42,w*.16,h*.42,4); fillStroke(ctx,'#8a4a2a',4);
  ctx.restore();
}
function tree(ctx,x,base,s){ line(ctx,x,base,x,base-60*s,14*s,'#6b4024'); circle(ctx,x,base-95*s,55*s); fillStroke(ctx,'#3fa35b',4); circle(ctx,x-30*s,base-75*s,38*s); fillStroke(ctx,'#4cb868',4); }
function car(ctx,x,y,s,c){ ctx.save(); ctx.translate(x,y); ctx.scale(s,s); rrect(ctx,-60,-40,120,34,10); fillStroke(ctx,c,4); rrect(ctx,-35,-62,70,26,8); fillStroke(ctx,'#cfe9f7',4); circle(ctx,-35,-4,13); fillStroke(ctx,'#222',3); circle(ctx,35,-4,13); fillStroke(ctx,'#222',3); ctx.restore(); }

// hair on top of a drawStick head (head centre y - .765*s, radius .19*s)
function hair(ctx,x,y,s,style,col){
  const hx=x, hy=y-.765*s, r=.19*s; ctx.save(); ctx.lineJoin='round';
  if(style==='boy'){ ctx.beginPath();
    ctx.moveTo(hx-r*1.0,hy-r*.05);
    const tips=[[-1.08,-.55],[-.75,-1.25],[-.35,-.95],[-.05,-1.42],[.3,-1.0],[.62,-1.3],[.9,-.75],[1.05,-.1]];
    let prev=[-1.0,-.05];
    for(const [tx,ty] of tips){ ctx.quadraticCurveTo(hx+(prev[0]+tx)/2*r, hy+(Math.min(prev[1],ty)-.05)*r*.75, hx+tx*r, hy+ty*r); prev=[tx,ty]; }
    ctx.quadraticCurveTo(hx+.7*r,hy-.45*r,hx+.15*r,hy-.62*r); ctx.quadraticCurveTo(hx-.5*r,hy-.75*r,hx-1.0*r,hy-.05*r);
    ctx.closePath(); fillStroke(ctx,col,.017*s); }
  if(style==='mom'){ ctx.beginPath(); ctx.ellipse(hx,hy+r*.25,r*1.18,r*1.25,0,Math.PI*.98,Math.PI*2.02); ctx.lineTo(hx+r*1.15,hy+r*1.3); ctx.quadraticCurveTo(hx+r*.8,hy-r*.2,hx,hy-r*.55); ctx.quadraticCurveTo(hx-r*.8,hy-r*.2,hx-r*1.15,hy+r*1.3); ctx.closePath(); fillStroke(ctx,col,.017*s);
    circle(ctx,hx+r*.2,hy-r*1.15,r*.35); fillStroke(ctx,col,.017*s); }
  ctx.restore();
}
function rim(ctx,x,y,r,a){ ctx.save(); ctx.globalCompositeOperation='screen'; ctx.lineWidth=r*.09; ctx.strokeStyle=`rgba(255,235,190,${a})`; ctx.beginPath(); ctx.arc(x,y,r*.93,-1.9,-.2); ctx.stroke(); ctx.restore(); }
function house2(ctx,x,base,w,h,wall,roof){
  const d=w*.28;                                     // visible side depth (3/4 view)
  path(ctx,[[x+w,base],[x+w+d,base-d*.35],[x+w+d,base-h-d*.35],[x+w,base-h]]); fillStroke(ctx,mix(wall,'#3a2a3a',.28),4);
  path(ctx,[[x,base],[x+w,base],[x+w,base-h],[x,base-h]]); fillStroke(ctx,wall,4);
  path(ctx,[[x-14,base-h],[x+w/2,base-h-h*.6],[x+w+14,base-h]]); fillStroke(ctx,roof,4);
  path(ctx,[[x+w/2,base-h-h*.6],[x+w/2+d,base-h-h*.6-d*.35],[x+w+d+12,base-h-d*.35],[x+w+14,base-h]]); fillStroke(ctx,mix(roof,'#1a1020',.3),4);
  for(const wx of [.14,.64]){ rrect(ctx,x+w*wx,base-h*.72,w*.22,h*.26,3); fillStroke(ctx,'#ffe3a0',3); line(ctx,x+w*wx+w*.11,base-h*.72,x+w*wx+w*.11,base-h*.46,3); }
  rrect(ctx,x+w*.42,base-h*.45,w*.16,h*.45,3); fillStroke(ctx,'#7a3f26',3);
  ctx.fillStyle='rgba(0,0,0,.18)'; ctx.fillRect(x,base-6,w+d,6);
  for(let k=0;k<6;k++){ rrect(ctx,x-10+k*(w/5.2),base-24,6,26,2); fillStroke(ctx,'#fff',2); } line(ctx,x-10,base-18,x+w,base-18,4,'#fff');
}
function bush(ctx,x,y,s){ for(const [dx,dy,r] of [[-30,0,32],[0,-14,38],[32,0,30]]){ circle(ctx,x+dx*s,y+dy*s,r*s); fillStroke(ctx,'#3c9a52',3); } }


function moodTint(ctx, mood){ ctx.save(); ctx.setTransform(1,0,0,1,0,0);
  const M={dusk:['multiply','rgba(190,150,230,.35)','screen','rgba(255,170,120,.12)'], night:['multiply','rgba(70,80,170,.55)','screen','rgba(120,140,255,.08)'], day:['soft-light','rgba(255,220,160,.25)','screen','rgba(255,255,255,.04)']}[mood];
  ctx.globalCompositeOperation=M[0]; ctx.fillStyle=M[1]; ctx.fillRect(0,0,W,H); ctx.globalCompositeOperation=M[2]; ctx.fillStyle=M[3]; ctx.fillRect(0,0,W,H); ctx.restore(); }
function rain(ctx,t){ ctx.save(); ctx.setTransform(1,0,0,1,0,0); ctx.strokeStyle='rgba(220,230,255,.45)'; ctx.lineWidth=4; const r=rng(9);
  for(let k=0;k<70;k++){ const x=r()*W, y=(r()*H+t*1400)%H; ctx.beginPath(); ctx.moveTo(x,y); ctx.lineTo(x-14,y+120); ctx.stroke(); } ctx.restore(); }
function moon(ctx,x,y,r){ ctx.save(); ctx.setTransform(1,0,0,1,0,0); const g=ctx.createRadialGradient(x,y,r*.6,x,y,r*3); g.addColorStop(0,'rgba(220,230,255,.5)'); g.addColorStop(1,'rgba(220,230,255,0)'); ctx.fillStyle=g; circle(ctx,x,y,r*3); ctx.fill();
  circle(ctx,x,y,r); ctx.fillStyle='#f4f4f8'; ctx.fill(); ctx.fillStyle='#d6d8e4'; for(const [a,b,c] of [[-.3,-.2,.18],[.25,.1,.14],[-.05,.35,.1]]){ circle(ctx,x+a*r,y+b*r,c*r); ctx.fill(); }
  ctx.fillStyle='#fff'; const q=rng(4); for(let k=0;k<40;k++){ circle(ctx,q()*W,q()*700,1.5+q()*2.5); ctx.fill(); } ctx.restore(); }
function blush(ctx,x,y,s){ const hx=x, hy=y-.765*s, r=.19*s; ctx.save(); ctx.fillStyle='rgba(255,140,160,.45)'; ellipse(ctx,hx-r*.55,hy+r*.3,r*.18,r*.11); ctx.fill(); ellipse(ctx,hx+r*.55,hy+r*.3,r*.18,r*.11); ctx.fill(); ctx.restore(); }
// BRAND key art: the IFVERSE family in front of their house
SHOTS.push({ start: 0, end: 3, tr: 'cut', draw(ctx, lt, t) {
  const cam = { x: 540, y: 900, z: 1, r: 0 };
  applyCam(ctx, cam, .08); drawSky(ctx, '#3a8fe6', '#ffe2b8');
  applyCam(ctx, cam, .1); drawSun(ctx, 860, 760, 90, t, 1); rays(ctx,860,760,12,1700,.15);
  applyCam(ctx, cam, .14); drawCloud(ctx, 200, 700, 130, 1); drawCloud(ctx, 620, 560, 90, 3, .9);
  applyCam(ctx, cam, 1);
  ctx.fillStyle='#9fd38f'; ctx.beginPath(); ctx.moveTo(0,1080); ctx.quadraticCurveTo(400,1010,700,1070); ctx.quadraticCurveTo(900,1110,1080,1050); ctx.lineTo(1080,1300); ctx.lineTo(0,1300); ctx.fill();
  ctx.save(); ctx.filter='blur(2.5px)';
  house2(ctx,220,1250,520,360,'#f4d7a8','#c4452f'); tree(ctx,90,1260,1.6); tree(ctx,960,1255,1.4); bush(ctx,250,1262,1.2); bush(ctx,760,1262,1.1);
  ctx.restore();
  ctx.fillStyle='#86c46f'; ctx.fillRect(0,1250,W,700);
  ctx.fillStyle='#d8cfbd'; path(ctx,[[470,1250],[610,1250],[760,1920],[320,1920]]); ctx.fill();
  const fam=[ {x:230,s:760,cols:PAL.green,hair:'boy',hc:'#3a2a1e',face:{eyes:'happy',mouth:'smile'},arms:{L:[.9,-2.2],R:[.3,-.1]}},
              {x:420,s:720,cols:PAL.purple,hair:'mom',hc:'#5a3420',face:{eyes:'normal',mouth:'smile',look:[.4,0]},arms:{L:[.3,-.1],R:[.9,-.6]}},
              {x:850,s:560,cols:['#ff7fb0','#ff7fb0'],hair:'mom',hc:'#7a3f22',face:{eyes:'happy',mouth:'grin'},arms:{L:[2.5,.3],R:[2.5,.3]}},
              {x:620,s:880,cols:['#7fb6e8','#f6f1e8'],hair:'boy',hc:'#5a3420',face:{eyes:'wide',mouth:'grin',browUp:1},arms:{L:[2.3,.5],R:[.4,-1.4]}} ];
  for(const f of fam){ drawStick(ctx,{cols:f.cols,x:f.x,y:1700,s:f.s,hat:'none',limbW:.04,lw:.02,face:f.face,arms:f.arms}); hair(ctx,f.x,1700,f.s,f.hair,f.hc); blush(ctx,f.x,1700,f.s); rim(ctx,f.x,1700-.765*f.s,.19*f.s,.5); }
  for(let k=0;k<10;k++) sparkle(ctx,120+k*95,980+((k*37)%120),14+k%3*8,.9);
  grade(ctx,.7);
  ctx.save(); ctx.setTransform(1,0,0,1,0,0);
  ctx.shadowColor='rgba(0,0,0,.35)'; ctx.shadowBlur=24; ctx.shadowOffsetY=8;
  text(ctx,'IFVERSE',540,330,190,'#ffd23a',INK,26,'Poppins',700);
  ctx.shadowColor='transparent';
  rrect(ctx,170,400,740,96,48); ctx.fillStyle='rgba(18,16,24,.9)'; ctx.fill();
  text(ctx,'I WOKE UP AS ___',540,465,60,'#fff',INK,0);
  ctx.restore();
}});
// A: giant, low street-level angle
SHOTS.push({ start: 3, end: 6, tr: 'cut', draw(ctx, lt, t) {
  const cam = { x: 540, y: 900, z: 1, r: 0 };
  applyCam(ctx, cam, .08); drawSky(ctx, '#6f63c9', '#f6b89a');
  applyCam(ctx, cam, .1); drawSun(ctx, 120, 980, 95, t, 1.2); rays(ctx,120,980,10,1600,.18);
  applyCam(ctx, cam, .14); drawCloud(ctx, 820, 900, 120, 2); drawCloud(ctx, 260, 1080, 80, 3, .85);
  applyCam(ctx, cam, 1);
  // distant hills
  ctx.fillStyle='#9fd38f'; ctx.beginPath(); ctx.moveTo(0,1260); ctx.quadraticCurveTo(300,1180,600,1250); ctx.quadraticCurveTo(850,1300,1080,1220); ctx.lineTo(1080,1400); ctx.lineTo(0,1400); ctx.fill();
  // giant behind the houses, lit from the left, long shadow
  const gx=600, gy=1560, gs=1500;
  ctx.save(); ctx.globalAlpha=.25; ctx.fillStyle='#1a2040'; ellipse(ctx,gx+330,gy+40,420,40,0); ctx.fill(); ctx.restore();
  drawStick(ctx, Object.assign({}, HERO, { x: gx, y: gy, s: gs, hat:'none', limbW:.04, lw:.02, shadow:false,
    face: { eyes: 'wide', look: [-.6,.9], mouth: 'teeth', browUp: 1 }, arms: { L: [.6,-1.4], R: [1.5,-.3] }, legs:{L:[.22,-.05],R:[.22,-.05]} }));
  hair(ctx,gx,gy,gs,'boy','#5a3420'); blush(ctx,gx,gy,gs); rim(ctx,gx,gy-.765*gs,.19*gs,.55);
  // houses in front (reach his knees)
  ctx.save(); ctx.filter='blur(1px)';
  house2(ctx,-60,1420,230,170,'#f4d7a8','#c4452f'); house2(ctx,620,1430,240,180,'#cfe3f2','#3b5f9e'); house2(ctx,880,1415,200,150,'#f7e6c4','#6b4a8f');
  ctx.restore();
  tree(ctx,330,1440,1.3); bush(ctx,560,1445,1); bush(ctx,140,1452,.8);
  // sidewalk + street in perspective
  ctx.fillStyle='#cfc7b6'; ctx.fillRect(0,1440,W,70); ctx.fillStyle='#55585f'; path(ctx,[[0,1510],[W,1510],[W,1920],[0,1920]]); ctx.fill();
  ctx.fillStyle='#f2d24a'; for(let k=0;k<6;k++){ const y=1540+k*k*14; const w=30+k*22; path(ctx,[[540-w/2+ (k*8),y],[540+w/2+(k*8),y],[540+w/2+(k*8),y+8+k*4],[540-w/2+(k*8),y+8+k*4]]); ctx.fill(); }
  // people on the sidewalk looking up
  for(const [x,c,f] of [[200,PAL.green,.8],[300,PAL.purple,.6],[860,PAL.yellow,-.7]]) drawStick(ctx,{cols:c,x:x,y:1500,s:170,hat:'none',limbW:.04,face:{eyes:'wide',mouth:'o',look:[f*.3,-1]},arms:{L:[2.6,.2],R:[2.6,.2]}});
  // foreground car, big and blurred (camera depth)
  ctx.save(); ctx.filter='blur(6px)'; car(ctx,230,1910,3.2,'#e0392f'); ctx.restore();
  car(ctx,840,1640,1.4,'#2f63c9');
  bird(ctx,860,640,1.4); bird(ctx,940,600,1);
  moodTint(ctx,'dusk'); grade(ctx,.4);
  titleTag(ctx, 'I WOKE UP AS', 'A GIANT', 1420);
}});
// B: snowman, over Mom's shoulder, sun beam melting him
SHOTS.push({ start: 6, end: 9, tr: 'cut', draw(ctx, lt, t) {
  const cam = { x: 540, y: 900, z: 1, r: 0 }; applyCam(ctx, cam, 1);
  ctx.save(); ctx.filter='blur(2.5px)';
  const wg=ctx.createLinearGradient(0,0,0,1300); wg.addColorStop(0,'#f3d3a0'); wg.addColorStop(1,'#dcae74'); ctx.fillStyle=wg; ctx.fillRect(0,0,W,1350);
  ctx.globalAlpha=.18; ctx.fillStyle='#b98450'; for(let x=0;x<W;x+=90) ctx.fillRect(x,0,40,1350); ctx.globalAlpha=1;
  rrect(ctx,620,300,380,470,14); fillStroke(ctx,'#bfe3f7',12,'#6e4226');
  ctx.fillStyle='#fff'; for(let k=0;k<34;k++){ circle(ctx,640+(k*67)%340,320+(k*131)%440,4+k%3*2); ctx.fill(); }
  line(ctx,810,300,810,770,9,'#6e4226'); line(ctx,620,535,1000,535,9,'#6e4226');
  rrect(ctx,80,330,180,240,8); fillStroke(ctx,'#e0392f',6); text(ctx,'GO',170,465,66,'#fff',INK,0);
  rrect(ctx,300,380,140,170,8); fillStroke(ctx,'#2f63c9',6);
  rrect(ctx,40,780,240,260,10); fillStroke(ctx,'#9a6a44',6); for(let k=0;k<3;k++){ rrect(ctx,60,800+k*78,200,62,6); fillStroke(ctx,'#b27c52',4);} 
  ctx.restore();
  ctx.fillStyle='#a86c42'; ctx.fillRect(0,1350,W,600); ctx.fillStyle='rgba(0,0,0,.09)'; for(let y=1380;y<1920;y+=70) ctx.fillRect(0,y,W,6);
  // sun beam from the window onto the bed
  ctx.save(); ctx.globalCompositeOperation='screen'; const bg=ctx.createLinearGradient(800,500,420,1400); bg.addColorStop(0,'rgba(255,236,170,.6)'); bg.addColorStop(1,'rgba(255,236,170,0)'); ctx.fillStyle=bg;
  path(ctx,[[640,560],[1000,560],[720,1500],[200,1500]]); ctx.fill(); ctx.restore();
  rrect(ctx,40,1020,1000,480,34); fillStroke(ctx,'#7a4a2c',7);
  rrect(ctx,70,1100,940,330,30); fillStroke(ctx,'#ffffff',6);
  rrect(ctx,90,1060,360,190,60); fillStroke(ctx,'#f3f0ea',6);
  // snowman hero (bigger, scarf, beanie), melting
  const sx=380;
  ellipse(ctx,sx+40,1418,260,40); ctx.fillStyle='rgba(140,205,240,.85)'; ctx.fill();
  for(const [x,y,r] of [[sx,1230,170],[sx,960,135]]){ circle(ctx,x,y,r); fillStroke(ctx,'#fbfdff',8); ctx.save(); circle(ctx,x,y,r); ctx.clip(); ctx.fillStyle='rgba(120,160,210,.18)'; circle(ctx,x+r*.45,y+r*.35,r*.9); ctx.fill(); ctx.restore(); }
  ctx.save(); ctx.translate(sx,960); ctx.scale(135/.19,135/.19); ctx.lineCap='round'; drawFace(ctx,0,0,.19,{eyes:'wide',mouth:'o',browUp:1,look:[.8,.1]},{},null); ctx.restore();
  ctx.save(); ctx.translate(sx+8,995); path(ctx,[[0,-12],[150,8],[0,20]]); fillStroke(ctx,'#f28a2b',6); ctx.restore();
  rrect(ctx,sx-140,1060,280,56,26); fillStroke(ctx,'#e0392f',6); rrect(ctx,sx+60,1090,60,150,20); fillStroke(ctx,'#e0392f',6);
  ctx.beginPath(); ctx.arc(sx,880,128,Math.PI*1.08,Math.PI*1.92); ctx.closePath(); fillStroke(ctx,'#2f63c9',6); circle(ctx,sx,742,28); fillStroke(ctx,'#fff',5);
  for(let k=0;k<5;k++){ ellipse(ctx,sx-150+k*70,1330+(k%2)*24,11,18); ctx.fillStyle='#bfe8fb'; ctx.fill(); }
  sweat(ctx,sx+160,880,2.4);
  rrect(ctx,560,1130,470,320,60); fillStroke(ctx,'#4a8fd6',7);
  // Mom, over-the-shoulder, big and blurred in the foreground right
  ctx.save(); ctx.filter='blur(5px)';
  drawStick(ctx,{cols:PAL.purple,x:930,y:2550,s:1900,hat:'none',limbW:.04,face:{eyes:'wide',mouth:'o',turn:-1,look:[-1,.2]},flip:-1,arms:{L:[.3,-.1],R:[1.4,-.7]}});
  hair(ctx,930,2550,1900,'mom','#3a2216'); ctx.restore();
  grade(ctx,.7);
  titleTag(ctx, 'I WOKE UP AS', 'A SNOWMAN');
}});

// C: vampire, night street in the rain
SHOTS.push({ start: 9, end: 12, tr: 'cut', draw(ctx, lt, t) {
  const cam = { x: 540, y: 900, z: 1, r: 0 };
  applyCam(ctx, cam, .08); drawSky(ctx, '#0f1640', '#3a3f8a');
  moon(ctx, 160, 520, 62);
  applyCam(ctx, cam, .14); drawCloud(ctx, 760, 520, 110, 1, .4);
  applyCam(ctx, cam, 1);
  ctx.fillStyle='#2b3566'; ctx.beginPath(); ctx.moveTo(0,1180); ctx.quadraticCurveTo(450,1110,1080,1170); ctx.lineTo(1080,1400); ctx.lineTo(0,1400); ctx.fill();
  ctx.save(); ctx.filter='blur(2px)';
  house2(ctx,-80,1330,300,230,'#8a7fb0','#4a3a6a'); house2(ctx,640,1340,320,240,'#7d8fb8','#3a3f6a');
  ctx.restore();
  for(const [x,y] of [[-40,1180],[100,1180],[690,1185],[850,1185]]){ const g=ctx.createRadialGradient(x+30,y+30,5,x+30,y+30,120); g.addColorStop(0,'rgba(255,210,120,.55)'); g.addColorStop(1,'rgba(255,210,120,0)'); ctx.fillStyle=g; circle(ctx,x+30,y+30,120); ctx.fill(); }
  ctx.fillStyle='#3d4470'; ctx.fillRect(0,1330,W,600); ctx.fillStyle='#2a2f52'; ctx.fillRect(0,1500,W,420);
  // street lamp + light cone
  line(ctx,170,1500,170,820,22,'#1d2040'); rrect(ctx,120,780,110,60,14); fillStroke(ctx,'#ffd98a',6,'#1d2040');
  ctx.save(); ctx.globalCompositeOperation='screen'; const lg=ctx.createLinearGradient(170,840,170,1700); lg.addColorStop(0,'rgba(255,215,140,.55)'); lg.addColorStop(1,'rgba(255,215,140,0)'); ctx.fillStyle=lg; path(ctx,[[130,840],[210,840],[520,1720],[-160,1720]]); ctx.fill(); ctx.restore();
  // puddle reflections
  ctx.fillStyle='rgba(255,215,140,.25)'; ellipse(ctx,200,1640,170,24); ctx.fill(); ctx.fillStyle='rgba(200,210,255,.18)'; ellipse(ctx,760,1700,220,26); ctx.fill();
  // vampire hero with cape, umbrella
  const hx=560, hy=1660, hs=1000;
  ctx.beginPath(); ctx.moveTo(hx-150,hy-560); ctx.quadraticCurveTo(hx-330,hy-200,hx-260,hy-60); ctx.lineTo(hx+260,hy-60); ctx.quadraticCurveTo(hx+330,hy-200,hx+150,hy-560); ctx.closePath(); fillStroke(ctx,'#2a0f2e',7);
  ctx.beginPath(); ctx.moveTo(hx-120,hy-540); ctx.quadraticCurveTo(hx-260,hy-220,hx-200,hy-90); ctx.lineTo(hx+200,hy-90); ctx.quadraticCurveTo(hx+260,hy-220,hx+120,hy-540); ctx.closePath(); ctx.fillStyle='#b01e3c'; ctx.fill();
  drawStick(ctx,Object.assign({},HERO,{cols:['#1f2235','#1f2235'],x:hx,y:hy,s:hs,hat:'none',limbW:.04,lw:.02,face:{eyes:'wide',mouth:'teeth',browUp:1,look:[.3,-.4]},arms:{L:[.3,-.1],R:[2.0,.9]}}));
  hair(ctx,hx,hy,hs,'boy','#141020'); blush(ctx,hx,hy,hs);
  const fx=hx, fy=hy-.765*hs+.19*hs*.45; ctx.fillStyle='#fff'; path(ctx,[[fx-22,fy],[fx-12,fy+26],[fx-4,fy]]); ctx.fill(); path(ctx,[[fx+4,fy],[fx+12,fy+26],[fx+22,fy]]); ctx.fill();
  ctx.save(); ctx.translate(hx+190,hy-1060); ctx.beginPath(); ctx.arc(0,0,240,Math.PI,0); ctx.quadraticCurveTo(160,-30,80,0); ctx.quadraticCurveTo(0,-30,-80,0); ctx.quadraticCurveTo(-160,-30,-240,0); ctx.closePath(); fillStroke(ctx,'#1b1b24',7); line(ctx,0,0,0,330,10,'#1b1b24'); ctx.restore();
  rim(ctx,hx,hy-.765*hs,.19*hs,.7);
  rain(ctx,t); moodTint(ctx,'night'); grade(ctx,.2);
  titleTag(ctx,'I WOKE UP AS','A VAMPIRE');
}});
// D: ghost in Sister's bedroom, warm lamp at night
SHOTS.push({ start: 12, end: 15, tr: 'cut', draw(ctx, lt, t) {
  const cam = { x: 540, y: 900, z: 1, r: 0 }; applyCam(ctx, cam, 1);
  const wg=ctx.createLinearGradient(0,0,0,1350); wg.addColorStop(0,'#5b4a7a'); wg.addColorStop(1,'#8a6a8a'); ctx.fillStyle=wg; ctx.fillRect(0,0,W,1350);
  ctx.globalAlpha=.12; ctx.fillStyle='#fff'; for(let x=20;x<W;x+=120) for(let y=40;y<1300;y+=120){ star5(ctx,x+(y%240?60:0),y,10,0,'#fff'); } ctx.globalAlpha=1;
  rrect(ctx,640,260,340,420,14); ctx.fillStyle='#141a48'; ctx.fill(); ctx.lineWidth=12; ctx.strokeStyle='#4a3050'; ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.rect(640,260,340,420); ctx.clip(); moon(ctx,880,380,46); ctx.restore();
  line(ctx,810,260,810,680,9,'#4a3050'); line(ctx,640,470,980,470,9,'#4a3050');
  ctx.fillStyle='#6a4a5a'; ctx.fillRect(0,1350,W,600); ellipse(ctx,560,1700,430,100); ctx.fillStyle='#e9a0b8'; ctx.fill();
  // lamp with warm glow
  rrect(ctx,70,1080,150,250,10); fillStroke(ctx,'#8a5a3a',6); path(ctx,[[90,900],[210,900],[240,1040],[60,1040]]); fillStroke(ctx,'#ffd98a',6);
  ctx.save(); ctx.globalCompositeOperation='screen'; const lg=ctx.createRadialGradient(150,980,20,150,980,900); lg.addColorStop(0,'rgba(255,200,120,.7)'); lg.addColorStop(1,'rgba(255,200,120,0)'); ctx.fillStyle=lg; ctx.fillRect(0,0,W,H); ctx.restore();
  // bed + sister under blanket
  rrect(ctx,240,1120,800,420,30); fillStroke(ctx,'#6e3f2a',7); rrect(ctx,270,1190,740,280,26); fillStroke(ctx,'#fff3f6',6);
  drawStick(ctx,{cols:['#ff7fb0','#ff7fb0'],x:760,y:1500,s:600,shadow:false,hat:'none',limbW:.04,lw:.02,face:{eyes:'wide',mouth:'o',browUp:1,look:[-.8,-.6]},arms:{L:[2.4,.6],R:[2.4,.6]}});
  hair(ctx,760,1500,600,'mom','#7a3f22'); blush(ctx,760,1500,600);
  rrect(ctx,300,1300,730,240,60); fillStroke(ctx,'#ff9fc0',7);
  // ghost hero floating
  const gx=360, gy=760; ctx.save(); ctx.globalAlpha=.92;
  ctx.beginPath(); ctx.arc(gx,gy,190,Math.PI,0); ctx.lineTo(gx+190,gy+330); for(let k=0;k<5;k++){ const x0=gx+190-k*76; ctx.quadraticCurveTo(x0-19,gy+380+Math.sin(t*4+k)*14,x0-38,gy+330); ctx.quadraticCurveTo(x0-57,gy+290,x0-76,gy+330); } ctx.closePath();
  const gg=ctx.createLinearGradient(gx,gy-190,gx,gy+360); gg.addColorStop(0,'#ffffff'); gg.addColorStop(1,'#dfe6ff'); ctx.fillStyle=gg; ctx.fill(); ctx.lineWidth=8; ctx.strokeStyle=INK; ctx.stroke(); ctx.restore();
  ctx.save(); ctx.translate(gx,gy); ctx.scale(190/.19,190/.19); ctx.lineCap='round'; drawFace(ctx,0,0,.19,{eyes:'happy',mouth:'grin',look:[.8,.4]},{},null); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation='screen'; const gl=ctx.createRadialGradient(gx,gy+80,60,gx,gy+80,420); gl.addColorStop(0,'rgba(200,220,255,.35)'); gl.addColorStop(1,'rgba(200,220,255,0)'); ctx.fillStyle=gl; circle(ctx,gx,gy+80,420); ctx.fill(); ctx.restore();
  grade(ctx,.5);
  titleTag(ctx,'I WOKE UP AS','A GHOST');
}});
// E: 3D background + 2D vampire
SHOTS.push({ start: 15, end: 18, tr: 'cut', draw(ctx, lt, t) {
  ctx.save(); ctx.setTransform(1,0,0,1,0,0); const im=document.getElementById('bg3d'); ctx.drawImage(im,0,0,W,H); ctx.restore();
  const hx=540, hy=1700, hs=1050;
  ctx.save(); ctx.fillStyle='rgba(0,0,10,.35)'; ellipse(ctx,hx,hy+10,300,40); ctx.fill(); ctx.restore();
  ctx.beginPath(); ctx.moveTo(hx-160,hy-590); ctx.quadraticCurveTo(hx-350,hy-210,hx-275,hy-60); ctx.lineTo(hx+275,hy-60); ctx.quadraticCurveTo(hx+350,hy-210,hx+160,hy-590); ctx.closePath(); fillStroke(ctx,'#2a0f2e',7);
  ctx.beginPath(); ctx.moveTo(hx-130,hy-570); ctx.quadraticCurveTo(hx-275,hy-230,hx-210,hy-95); ctx.lineTo(hx+210,hy-95); ctx.quadraticCurveTo(hx+275,hy-230,hx+130,hy-570); ctx.closePath(); ctx.fillStyle='#b01e3c'; ctx.fill();
  drawStick(ctx,Object.assign({},HERO,{cols:['#1f2235','#1f2235'],x:hx,y:hy,s:hs,hat:'none',limbW:.04,lw:.02,shadow:false,face:{eyes:'wide',mouth:'teeth',browUp:1,look:[-.5,-.6]},arms:{L:[.3,-.1],R:[2.0,.9]}}));
  hair(ctx,hx,hy,hs,'boy','#141020'); blush(ctx,hx,hy,hs);
  ctx.save(); ctx.translate(hx+200,hy-1110); ctx.beginPath(); ctx.arc(0,0,250,Math.PI,0); ctx.quadraticCurveTo(170,-30,85,0); ctx.quadraticCurveTo(0,-30,-85,0); ctx.quadraticCurveTo(-170,-30,-250,0); ctx.closePath(); fillStroke(ctx,'#1b1b24',7); line(ctx,0,0,0,340,10,'#1b1b24'); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation='screen'; ctx.lineWidth=14; ctx.strokeStyle='rgba(255,200,120,.5)'; ctx.beginPath(); ctx.arc(hx,hy-.765*hs,.19*hs*.95,-.6,.9); ctx.stroke(); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation='screen'; ctx.lineWidth=14; ctx.strokeStyle='rgba(150,170,255,.45)'; ctx.beginPath(); ctx.arc(hx,hy-.765*hs,.19*hs*.95,2.3,3.9); ctx.stroke(); ctx.restore();
  rain(ctx,t); grade(ctx,.15);
  titleTag(ctx,'I WOKE UP AS','A VAMPIRE');
}});
