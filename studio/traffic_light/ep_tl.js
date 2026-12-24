let HOUSE_LIGHTS = false;

// ================= EPISODE: I Woke Up as a Traffic Light =================
const HX = 4.2, HZ = 1.6;                 // hero corner
const SX = -4.2, SZ = 1.6;                // pedestrian countdown box (opposite corner)
const CWZ = 4.2;                          // crosswalk line (z)
function moodOf(name) {
  return ({
    morning: { top: '#5fa8ee', bot: '#ffe6c2', fog: 0xf3dcc0, sun: 0xfff0d6, sunI: 2.8, sunPos: [14, 16, 10], amb: 0xfff2e0, ambI: .55, hemi: [0xcfe4ff, 0x8a7a60, 1.0] },
    chaos:   { top: '#3f8be0', bot: '#ffd2a0', fog: 0xf0c8a0, sun: 0xfff0d6, sunI: 2.6, sunPos: [14, 16, 10], amb: 0xffe8d0, ambI: .5, hemi: [0xcfe4ff, 0x8a7a60, 1.0] },
    golden:  { top: '#6c74c8', bot: '#ffb46a', fog: 0xf5b07a, sun: 0xffc27a, sunI: 3.0, sunPos: [-16, 7, -12], amb: 0xffc8a0, ambI: .5, hemi: [0xffd8b0, 0x7a5a40, .9] },
    sunset:  { top: '#3b3478', bot: '#ff9a55', fog: 0xe88a60, sun: 0xff9a5a, sunI: 2.8, sunPos: [-18, 4.5, -20], amb: 0xffa080, ambI: .55, hemi: [0xffb08a, 0x5a3a40, .8] },
  })[name];
}
function car2(col, { driver = null, cam = null, waveTex = null } = {}) {
  const g = new T.Group(), body = smat(col, { roughness: .45, metalness: .1 }), dark = smat(0x22232c);
  g.add(sm(new T.BoxGeometry(1.9, .55, 4.0), body, 0, .62, 0));
  g.add(sm(new T.BoxGeometry(1.8, .35, 1.2), body, 0, 1.0, 1.25));          // hood
  g.add(sm(new T.BoxGeometry(1.8, .4, .9), body, 0, 1.0, -1.45));            // trunk
  const ws = new T.Mesh(new T.PlaneGeometry(1.6, .55), new T.MeshStandardMaterial({ color: 0xbfe0ff, transparent: true, opacity: .35, roughness: .1 })); ws.position.set(0, 1.42, .6); ws.rotation.x = -.35; g.add(ws);
  g.add(sm(new T.BoxGeometry(1.4, .5, .25), dark, 0, 1.05, -.55));         // seat back
  for (const [x, z] of [[-.95, -1.3], [.95, -1.3], [-.95, 1.3], [.95, 1.3]]) { const w = sm(new T.CylinderGeometry(.36, .36, .3, 20), dark, x, .36, z); w.rotation.z = Math.PI / 2; g.add(w); const hub = sm(new T.CylinderGeometry(.15, .15, .32, 12), smat(0xd8d8e0, { metalness: .6, roughness: .3 }), x, .36, z); hub.rotation.z = Math.PI / 2; g.add(hub); }
  for (const s of [-1, 1]) { g.add(sm(new T.SphereGeometry(.13, 14, 10), smat(0xfff6d8, { emissive: 0xfff0c0, emissiveIntensity: .8 }), s * .62, .85, 2.0)); g.add(sm(new T.BoxGeometry(.3, .12, .05), smat(0xff3a3a, { emissive: 0xff2020, emissiveIntensity: .6 }), s * .62, .85, -2.0)); }
  g.userData.driverPos = [0, .55, -.25];
  return g;
}
function iceTruck() {
  const g = new T.Group();
  g.add(sm(new T.BoxGeometry(2.2, 2.2, 4.4), smat(0xfff4f8), 0, 1.5, -.4));
  g.add(sm(new T.BoxGeometry(2.2, 1.3, 1.6), smat(0xff8fb8), 0, 1.05, 2.4));
  g.add(sm(new T.BoxGeometry(2.0, .6, .05), smat(0xbfe0ff, { roughness: .1 }), 0, 1.45, 3.21));
  g.add(sm(new T.BoxGeometry(2.25, .35, 4.45), smat(0xff6fa0), 0, .55, -.4));
  for (let i = 0; i < 5; i++) g.add(sm(new T.BoxGeometry(.05, .12, .5), smat([0xff6fa0, 0x7fd0ff, 0xffe06a][i % 3]), 1.12, 2.3, -2.2 + i * .9));
  const cone = sm(new T.ConeGeometry(.45, 1.1, 20), smat(0xe0a060), 0, 3.15, -.4); cone.rotation.x = Math.PI; g.add(cone);
  g.add(sm(new T.SphereGeometry(.55, 20, 14), smat(0xffb8d8), 0, 3.85, -.4)); g.add(sm(new T.SphereGeometry(.12, 10, 8), smat(0xd02040), 0, 4.45, -.4));
  for (const [x, z] of [[-1, -1.9], [1, -1.9], [-1, 2.2], [1, 2.2]]) { const w = sm(new T.CylinderGeometry(.42, .42, .3, 20), smat(0x22232c), x, .42, z); w.rotation.z = Math.PI / 2; g.add(w); }
  return g;
}
function schoolBus() {
  const g = new T.Group(), Y = smat(0xf6c21a, { roughness: .5 });
  g.add(sm(new T.BoxGeometry(2.5, 2.4, 9), Y, 0, 1.6, 0)); g.add(sm(new T.BoxGeometry(2.4, 1.2, 1.6), Y, 0, 1.0, 5.2));
  g.add(sm(new T.BoxGeometry(2.52, .12, 9.02), smat(0x1b1b24), 0, 1.25, 0));
  for (let i = 0; i < 6; i++) for (const s of [-1, 1]) g.add(sm(new T.BoxGeometry(.05, .7, 1.1), smat(0x2a3448, { roughness: .2 }), s * 1.26, 2.2, -3.6 + i * 1.35));
  g.add(sm(new T.BoxGeometry(2.2, .9, .05), smat(0x2a3448, { roughness: .1 }), 0, 2.2, 4.51));
  g.add(sm(new T.BoxGeometry(2.6, .25, .3), smat(0x1b1b24), 0, .5, 6.0)); { const sg = K.sign('SCHOOL BUS', 2.0, .42, { bg: '#f6c21a', color: '#1b1b24' }); sg.position.set(0, 2.95, 4.53); g.add(sg); }
  for (const s of [-1, 1]) g.add(sm(new T.SphereGeometry(.16, 14, 10), smat(0xfff6d8, { emissive: 0xfff0c0, emissiveIntensity: 1.2 }), s * .85, 1.1, 6.0));
  for (const [x, z] of [[-1.15, -3], [1.15, -3], [-1.15, 4.6], [1.15, 4.6]]) { const w = sm(new T.CylinderGeometry(.5, .5, .35, 20), smat(0x22232c), x, .5, z); w.rotation.z = Math.PI / 2; g.add(w); }
  return g;
}
function pigeon(seed) {
  const g = new T.Group(), r = K.rng(seed), grey = smat(0x8a90a8), dark = smat(0x5a6078);
  const b = sm(new T.SphereGeometry(.2, 16, 12), grey, 0, .22, 0); b.scale.set(1, .85, 1.4); g.add(b);
  g.add(sm(new T.SphereGeometry(.11, 14, 10), smat(0x6a7090), 0, .42, .2));
  g.add(sm(new T.SphereGeometry(.06, 10, 8), smat(0x7fb0a0, { metalness: .4, roughness: .3 }), 0, .34, .17));
  const beak = sm(new T.ConeGeometry(.03, .09, 8), smat(0xf0a040), 0, .42, .33); beak.rotation.x = Math.PI / 2; g.add(beak);
  for (const s of [-1, 1]) { g.add(sm(new T.SphereGeometry(.022, 8, 6), smat(0x111111), s * .07, .45, .27)); g.add(sm(new T.CylinderGeometry(.012, .012, .1, 6), smat(0xe07a60), s * .06, .05, 0)); }
  const tail = sm(new T.BoxGeometry(.14, .03, .2), dark, 0, .2, -.3); tail.rotation.x = .3; g.add(tail);
  g.rotation.y = r() * 6.28; return g;
}
// --- hero face canvas: drawn on the housing front (transparent where the lamps are)
function heroFace(f = {}) {
  const c = cv(512, 1110), g = c.getContext('2d'), r = 120;
  const ex = 256, ey = 140;
  for (const s of [-1, 1]) {
    const x = ex + s * 105, y = ey + (f.look ? f.look[1] * 6 : 0);
    if (f.eyes === 'happy') { g.beginPath(); g.arc(x, y + 14, 46, Math.PI * 1.1, Math.PI * 1.9); g.lineWidth = 18; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    else if (f.eyes === 'closed') { g.beginPath(); g.moveTo(x - 44, y + 6); g.quadraticCurveTo(x, y + 30, x + 44, y + 6); g.lineWidth = 16; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    else if (f.eyes === 'wink' && s > 0) { g.beginPath(); g.moveTo(x - 44, y + 10); g.lineTo(x + 44, y + 10); g.lineWidth = 16; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    else {
      const big = f.eyes === 'wide' ? 1.22 : 1;
      g.beginPath(); g.ellipse(x, y, 56 * big, 66 * big, 0, 0, 7); g.fillStyle = '#fff'; g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke();
      const lx = (f.look ? f.look[0] : 0) * 18, ly = (f.look ? f.look[1] : 0) * 20;
      g.beginPath(); g.ellipse(x + lx, y + ly + 6, 26 * big, 32 * big, 0, 0, 7); g.fillStyle = INK; g.fill();
      g.beginPath(); g.arc(x + lx - 9, y + ly - 6, 9, 0, 7); g.fillStyle = '#fff'; g.fill();
    }
    if (f.brow) { const a = f.brow === 'angry' ? s * .35 : f.brow === 'worry' ? -s * .3 : 0, yy = y - 92 - (f.brow === 'up' ? 18 : 0);
      g.save(); g.translate(x, yy); g.rotate(a); g.beginPath(); g.moveTo(-44, 0); g.lineTo(44, 0); g.lineWidth = 17; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); g.restore(); }
    g.beginPath(); g.ellipse(ex + s * 175, ey + 62, 34, 18, 0, 0, 7); g.fillStyle = f.blush ? 'rgba(255,110,140,.85)' : 'rgba(255,120,140,.45)'; g.fill();
  }
  if (f.sweat) { g.beginPath(); g.moveTo(430, 40); g.quadraticCurveTo(470, 110, 430, 120); g.quadraticCurveTo(392, 110, 430, 40); g.fillStyle = '#8fd0ff'; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); }
  // mouth at the bottom of the housing
  const mx = 256, my = 1015, m = f.mouth || 'smile';
  g.lineWidth = 14; g.strokeStyle = INK; g.lineCap = 'round';
  if (m === 'grin' || m === 'open') { g.beginPath(); g.moveTo(mx - 90, my - 20); g.quadraticCurveTo(mx, my + (m === 'open' ? 95 : 75), mx + 90, my - 20); g.closePath(); g.fillStyle = '#8a2232'; g.fill(); g.stroke();
    g.save(); g.clip(); g.beginPath(); g.ellipse(mx, my + 50, 50, 26, 0, 0, 7); g.fillStyle = '#ff7a8a'; g.fill(); g.fillStyle = '#fff'; g.fillRect(mx - 70, my - 22, 140, 18); g.restore(); }
  else if (m === 'o') { g.beginPath(); g.ellipse(mx, my + 10, 34, 44, 0, 0, 7); g.fillStyle = '#8a2232'; g.fill(); g.stroke(); }
  else if (m === 'wobble') { g.beginPath(); g.moveTo(mx - 80, my); for (let i = 0; i <= 8; i++) g.lineTo(mx - 80 + i * 20, my + (i % 2 ? -12 : 12)); g.stroke(); }
  else if (m === 'grit') { g.beginPath(); g.roundRect(mx - 80, my - 26, 160, 52, 16); g.fillStyle = '#fff'; g.fill(); g.stroke(); for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(mx - 80 + i * 40, my - 26); g.lineTo(mx - 80 + i * 40, my + 26); g.lineWidth = 8; g.stroke(); } g.beginPath(); g.moveTo(mx - 80, my); g.lineTo(mx + 80, my); g.stroke(); }
  else { g.beginPath(); g.arc(mx, my - 40, 70, Math.PI * .2, Math.PI * .8); g.stroke(); }
  return c;
}
function makeHero(sc) {
  const g = new T.Group(), pole = smat(0x2c2f3c, { roughness: .5, metalness: .3 });
  g.add(sm(new T.CylinderGeometry(.13, .17, 3.1, 18), pole, 0, 1.55, 0));
  g.add(sm(new T.CylinderGeometry(.3, .36, .2, 18), pole, 0, .1, 0));
  const body = new T.Mesh(new T.BoxGeometry(1.25, 2.7, .75, 1, 1, 1), smat(0xf5c32c, { roughness: .45 })); body.position.set(0, 4.35, 0); body.castShadow = true; g.add(body);
  // rounded look: bevel strips
  g.add(sm(new T.BoxGeometry(1.33, .08, .8), smat(0x2c2f3c), 0, 5.72, 0)); g.add(sm(new T.BoxGeometry(1.33, .08, .8), smat(0x2c2f3c), 0, 2.98, 0));
  const lampY = [4.82, 4.22, 3.62], lampC = [0xff3030, 0xffb020, 0x30e060], lamps = [];
  const offC = [0x4a1414, 0x4a3410, 0x0f3a1e];
  for (let i = 0; i < 3; i++) {
    const back = sm(new T.CylinderGeometry(.34, .34, .05, 32), smat(0x1b1b24), 0, lampY[i], .39); back.rotation.x = Math.PI / 2; g.add(back);
    const m = new T.MeshStandardMaterial({ color: offC[i], emissive: lampC[i], emissiveIntensity: 0, roughness: .2, metalness: .1 });
    const d = new T.Mesh(new T.SphereGeometry(.27, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), m); d.scale.y = .35; d.rotation.x = Math.PI / 2; d.position.set(0, lampY[i], .41); g.add(d);
    g.add(sm(new T.BoxGeometry(.7, .05, .16), smat(0x1b1b24), 0, lampY[i] + .31, .47));
    const pl = new T.PointLight(lampC[i], 0, 6, 2); pl.position.set(0, lampY[i], 1.9); g.add(pl);
    lamps.push({ m, pl, off: offC[i] });
  }
  const fc = heroFace({}), ft = new T.CanvasTexture(fc); ft.colorSpace = T.SRGBColorSpace;
  const fp = new T.Mesh(new T.PlaneGeometry(1.25, 2.7), new T.MeshBasicMaterial({ map: ft, transparent: true, depthWrite: false })); fp.position.set(0, 4.35, .385); g.add(fp);
  // hair tuft (the hero's own brown hair)
  const hc = cv(600, 360), hg = hc.getContext('2d'); hair(hg, 300, 360, 270, 'boy', '#5a3420');
  const ht = new T.CanvasTexture(hc); ht.colorSpace = T.SRGBColorSpace;
  const hp = new T.Mesh(new T.PlaneGeometry(1.45, .87), new T.MeshBasicMaterial({ map: ht, transparent: true, alphaTest: .4, side: T.DoubleSide })); hp.position.set(0, 5.95, .05); g.add(hp);
  g.position.set(HX, 0, HZ); sc.add(g);
  let key = '';
  const api = {
    g, lamps,
    set(r, y, gr) { [r, y, gr].forEach((v, i) => { lamps[i].m.emissiveIntensity = v * 1.35; lamps[i].m.color.setHex(v > .5 ? lampC[i] : lamps[i].off); lamps[i].pl.intensity = v * 2.5; }); },
    face(f) { const k = JSON.stringify(f); if (k === key) return; key = k; const c = heroFace(f); ft.image = c; ft.needsUpdate = true; },
    lookAt(cam) { g.rotation.y = Math.atan2(cam.position.x - HX, cam.position.z - HZ); },
  };
  return api;
}
function signalBox(sc) {
  const g = new T.Group(); g.add(sm(new T.CylinderGeometry(.11, .14, 3.3, 16), smat(0x2c2f3c, { metalness: .3, roughness: .5 }), 0, 1.65, 0));
  g.add(sm(new T.BoxGeometry(1.0, 1.0, .5), smat(0x2c2f3c), 0, 3.0, 0));
  const c = cv(400, 400), t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace;
  const p = new T.Mesh(new T.PlaneGeometry(.86, .86), new T.MeshBasicMaterial({ map: t })); p.position.set(0, 3.0, .26); g.add(p);
  g.position.set(SX, 0, SZ); sc.add(g);
  let key = '';
  return { g, show(txt, walk) { const k = txt + walk; if (k === key) return; key = k; const x = c.getContext('2d'); x.fillStyle = '#0b0b10'; x.fillRect(0, 0, 400, 400);
      x.fillStyle = walk ? '#f4f4f4' : '#ff7a20'; x.strokeStyle = x.fillStyle;
      if (walk) { x.beginPath(); x.arc(110, 95, 28, 0, 7); x.fill(); x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(110, 135); x.lineTo(100, 235); x.moveTo(100, 235); x.lineTo(60, 320); x.moveTo(100, 235); x.lineTo(150, 315); x.moveTo(108, 160); x.lineTo(60, 210); x.moveTo(108, 160); x.lineTo(160, 200); x.stroke(); }
      else { x.beginPath(); x.roundRect(55, 110, 110, 150, 30); x.fill(); for (let i = 0; i < 4; i++) { x.beginPath(); x.roundRect(58 + i * 27, 50, 22, 90, 11); x.fill(); } x.beginPath(); x.roundRect(10, 170, 70, 26, 13); x.fill(); }
      x.font = '800 170px Inter, Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#ff8a30'; x.fillText(txt, 285, 215); t.needsUpdate = true; } };
}
// grandma: grey bun, glasses, pink cardigan, cane
function grandma(o = {}) {
  const arms = o.wave ? { L: [2.6, 3.0], R: [.25, .2] } : { L: [.3, .15], R: [.25, .2] };
  const c = person({ shirt: '#e88fa8', pants: '#7a6a9a', skin: '#fbf6f0', hair: 'mom', hairCol: '#d6d6e0', collar: '#fff6f0', face: o.face || { eyes: 'happy', mouth: 'smile' }, arms, legs: o.legs || [0, 0], shoe: '#6a4a3a' });
  const g = c.getContext('2d'); g.translate(0, 60);
  g.beginPath(); g.arc(350, 50, 70, 0, 7); fs(g, '#d6d6e0', 14);
  for (const s of [-1, 1]) { g.beginPath(); g.arc(350 + s * 80, 268, 50, 0, 7); g.lineWidth = 11; g.strokeStyle = '#6a4a3a'; g.stroke(); }
  g.beginPath(); g.moveTo(300, 268); g.lineTo(400, 268); g.lineWidth = 9; g.stroke();
  g.beginPath(); g.moveTo(540, 812); g.lineTo(566, 1270); g.lineWidth = 22; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); g.lineWidth = 12; g.strokeStyle = '#8a5a32'; g.stroke();
  g.beginPath(); g.arc(520, 812, 24, Math.PI, 0); g.lineWidth = 22; g.strokeStyle = INK; g.stroke(); g.lineWidth = 12; g.strokeStyle = '#8a5a32'; g.stroke();
  return c;
}
// driver head+shoulders card (sits in a convertible)
function driver(o) { return person(Object.assign({ legs: [0, 0] }, o)); }
function swapTex(mesh, canvas) { const t = mesh.material.map; t.image = canvas; t.needsUpdate = true; }

// world: the intersection
function world(mood, cam) {
  const M = moodOf(mood);
  const sc = new T.Scene(); sc.background = skyGrad(M.top, M.bot); sc.fog = new T.Fog(M.fog, 45, 170);
  sc.add(new T.HemisphereLight(M.hemi[0], M.hemi[1], M.hemi[2])); sc.add(new T.AmbientLight(M.amb, M.ambI));
  const d = new T.DirectionalLight(M.sun, M.sunI); d.position.set(...M.sunPos); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); const c = d.shadow.camera; c.left = c.bottom = -30; c.right = c.top = 30; c.far = 90; c.near = .5; d.shadow.radius = 5; d.shadow.bias = -.0004; d.shadow.normalBias = .03; sc.add(d, d.target);
  ground(sc, { grass: '#5fa83e', len: 260 });
  // cross street along x
  const at = noiseTex(512, 512, '#4a4a54', [['#2e2e36', .9], ['#6a6a76', .6]], [30, 1], { lines: 4, seed: 6 });
  const cr = new T.Mesh(new T.PlaneGeometry(240, 7), smat(0xffffff, { map: at, roughness: .9 })); cr.rotation.x = -Math.PI / 2; cr.position.set(0, .021, -3.5); cr.receiveShadow = true; sc.add(cr);
  // sidewalks gap at the cross street: cover sidewalk boxes there with asphalt
  for (const s of [-1, 1]) { const pa = new T.Mesh(new T.PlaneGeometry(2.4, 7), smat(0xffffff, { map: at })); pa.rotation.x = -Math.PI / 2; pa.position.set(s * 4.6, .175, -3.5); sc.add(pa); }
  // crosswalk stripes
  for (let i = 0; i < 7; i++) { const st = new T.Mesh(new T.PlaneGeometry(.55, 2.2), smat(0xf6f2e6, { roughness: .8 })); st.rotation.x = -Math.PI / 2; st.position.set(-3 + i * 1.0, .035, CWZ); st.receiveShadow = true; sc.add(st); }
  const sl = new T.Mesh(new T.PlaneGeometry(3.4, .35), smat(0xf6f2e6)); sl.rotation.x = -Math.PI / 2; sl.position.set(-1.7, .035, CWZ + 1.9); sc.add(sl);
  // houses + trees down the street (away from the corner)
  const walls = [0xf0d9b5, 0xc9d6ea, 0xe8c4b8, 0xd8e3c6, 0xe6d0ef, 0xf6e3a8], roofs = [0x5b3a6e, 0x2f4f7a, 0x7a3a3a, 0x355a46, 0x4a4a5a];
  for (let i = 0; i < 7; i++) for (const side of [-1, 1]) {
    const z = 14 + i * 11; sc.add(house2(side * 10, z, { wall: walls[(i + (side > 0 ? 3 : 0)) % 6], roof: roofs[(i * 2 + side + 5) % 5], rot: side > 0 ? -Math.PI / 2 : Math.PI / 2, lit: mood === 'sunset' ? 1.6 : .7, seed: i * 2 + side }));
    const z2 = -14 - i * 11; sc.add(house2(side * 10, z2, { wall: walls[(i + 1 + (side > 0 ? 2 : 0)) % 6], roof: roofs[(i + side + 5) % 5], rot: side > 0 ? -Math.PI / 2 : Math.PI / 2, lit: mood === 'sunset' ? 1.6 : .7, seed: 30 + i * 2 + side }));
    sc.add(tree2(side * 6.6, z + 5, 1 + (i % 3) * .15, i * 3 + side)); sc.add(tree2(side * 6.6, z2 - 5, 1 + (i % 2) * .2, 40 + i * 3 + side));
  }
  // corner shop on the hero's side + café on the other side (warm, detailed)
  sc.add(house2(11, 4, { wall: 0xf2b8a0, roof: 0x7a3a3a, rot: -Math.PI / 2, lit: 1.0, seed: 77 }));
  sc.add(house2(-11, 4, { wall: 0xb8d8e8, roof: 0x2f4f7a, rot: Math.PI / 2, lit: 1.0, seed: 78 }));
  for (const s of [-1, 1]) for (let i = 0; i < 3; i++) sc.add(bush(s * 6.2, 7 + i * 1.3, .45, i + (s > 0 ? 5 : 9)));
  // street lamps
  for (const [x, z] of [[-4.8, 10], [4.8, 18], [-4.8, -12], [4.8, -20]]) { sc.add(sm(new T.CylinderGeometry(.07, .1, 5, 12), smat(0x2c2f3c), x, 2.5, z)); sc.add(sm(new T.SphereGeometry(.28, 16, 12), smat(0xfff1c4, { emissive: 0xffd08a, emissiveIntensity: mood === 'sunset' ? 2.5 : .4 }), x, 5.1, z)); }
  // clouds
  for (let i = 0; i < 7; i++) { const cl = sm(lumpy(4 + i % 3, 60 + i, .2), smat(0xffffff, { emissive: new T.Color(M.bot), emissiveIntensity: .35, roughness: 1 }), -40 + i * 14, 34 + (i % 3) * 6, -110 + (i % 2) * 30); cl.scale.y = .42; cl.castShadow = false; sc.add(cl); }
  return sc;
}
function skyGrad(top, bot) { const c = cv(4, 512), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, top); gr.addColorStop(.75, bot); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, 4, 512); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; }
const E = K.smooth, L = K.lerp;
function camMove(cam, t, dur, from, to, look0, look1, { fov0, fov1, shake = 0, ease = E } = {}) {
  const k = ease(Math.min(1, t / dur));
  cam.position.set(L(from[0], to[0], k), L(from[1], to[1], k), L(from[2], to[2], k));
  const lk = [L(look0[0], look1[0], k), L(look0[1], look1[1], k), L(look0[2], look1[2], k)];
  const dr = .02; cam.position.x += Math.sin(t * 1.3) * dr; cam.position.y += Math.sin(t * 1.7 + 1) * dr;
  if (shake) { cam.position.x += Math.sin(t * 53) * shake; cam.position.y += Math.cos(t * 47) * shake; }
  cam.lookAt(...lk);
  if (fov0) { cam.fov = L(fov0, fov1 ?? fov0, k); cam.updateProjectionMatrix(); }
}
const blink = t => (t % 3.1) < .12;
// lamp patterns
const R = [1, 0, 0], Yw = [0, 1, 0], G = [0, 0, 1], OFF = [0, 0, 0];

// ---------- SHOTS ----------
const HEROFACE = [HX, 4.35, HZ], AIM = [HX, 3.8, HZ];
function S(dur, mood, build) { K.shot({ dur, hud: false, vignette: false, setup() { const cam = K.camera(50); const sc = world(mood, cam); const st = build(sc, cam) || {}; return { scene: sc, camera: cam, update: (t, k) => st.u && st.u(t, k) }; } }); }

// 1 hook 0-2.85: already the traffic light, eyes pop open, fast push-in
S(2.85, 'morning', (sc, cam) => { const h = makeHero(sc), car = car2(0x4a7ad0); car.position.set(1.6, 0, -9); car.rotation.y = Math.PI; sc.add(car);
  return { u(t) { camMove(cam, t, 2.85, [1.7, 3.9, 7.0], [2.2, 4.0, 6.0], AIM, AIM, { fov0: 54, fov1: 52 }); h.lookAt(cam);
    h.face(t < .15 ? { eyes: 'closed', mouth: 'smile' } : t < 1.4 ? { eyes: 'wide', brow: 'up', mouth: 'o', look: [0, 0] } : { eyes: blink(t) ? 'closed' : 'wide', brow: 'up', mouth: 'grin', look: [-.3, .2] });
    h.set(...(t < .15 ? OFF : t < .45 ? R : t < .75 ? Yw : G)); } }; });
// 2 "No arms." 2.85-4.4: tries to move, wobble; orbit
S(1.55, 'morning', (sc, cam) => { const h = makeHero(sc);
  return { u(t) { camMove(cam, t, 1.55, [HX - 2.2, 3.4, HZ + 3.6], [HX - 3.0, 3.6, HZ + 2.4], [HX, 4.2, HZ], [HX, 4.3, HZ]); h.lookAt(cam); h.g.rotation.z = Math.sin(t * 22) * .03 * (t > .3 ? 1 : 0);
    h.face({ eyes: 'wide', brow: 'worry', mouth: 'wobble', look: [t % .6 < .3 ? -1 : 1, .9], sweat: t > .7 }); h.set(...G); } }; });
// 3 "Three colors." 4.4-5.95: ECU on lamps, tilt down, each lights up on the beat
S(1.55, 'morning', (sc, cam) => { const h = makeHero(sc);
  return { u(t) { camMove(cam, t, 1.55, [HX - .3, 5.0, HZ + 2.4], [HX - .5, 3.7, HZ + 2.2], [HX, 4.8, HZ], [HX, 3.7, HZ], { fov0: 40, fov1: 40 }); h.lookAt(cam);
    h.face({ eyes: 'happy', mouth: 'grin' }); h.set(...(t < .35 ? R : t < .8 ? Yw : G)); } }; });
// 4 "a whole street that does whatever I say" 5.95-8.75: crane up over the intersection, cars go on green
S(2.8, 'morning', (sc, cam) => { const h = makeHero(sc); const cars = [];
  [[1.6, -8, 0xd04a5a], [1.6, -15, 0x4aa05a], [-1.6, 12, 0x4a7ad0], [-1.6, 19, 0xf0a030]].forEach(([x, z, c]) => { const ca = car2(c); ca.position.set(x, 0, z); ca.rotation.y = x > 0 ? 0 : Math.PI; sc.add(ca); cars.push([ca, z, x > 0 ? 1 : -1]); });
  for (let i = 0; i < 5; i++) { const p = stand(sc, person({ shirt: ['#7fd08a', '#f0a07a', '#8fb0f0', '#e0d070', '#c08fe0'][i], pants: '#3e3a5a', hair: i % 2 ? 'mom' : 'boy', hairCol: '#3a2a1e', face: { eyes: 'normal', mouth: 'smile' } }), 1.6, -5 + (i % 2) * 9.6, .17, 9 + i * 3, cam, { lit: .45 }); }
  return { u(t) { camMove(cam, t, 2.8, [HX - 1, 2.0, HZ + 6], [-2, 13, 16], [HX, 4.3, HZ], [0, 0, -2], { fov0: 50, fov1: 56 }); h.lookAt(cam); h.face({ eyes: 'happy', brow: 'up', mouth: 'grin' }); h.set(...G);
    cars.forEach(([c, z, d]) => c.position.z = z + d * Math.max(0, t - .4) * 5.5); } }; });
// 5 green for the ice cream truck 8.75-11.5: tracking with the truck
S(2.75, 'morning', (sc, cam) => { const h = makeHero(sc), tr = iceTruck(); tr.position.set(1.7, 0, -16); sc.add(tr);
  const kid = stand(sc, person({ shirt: '#7fb6e8', pants: '#f3ece0', hair: 'mom', hairCol: '#7a3f22', face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [2.6, 3.0], R: [2.6, 3.0] } }), 1.3, 5.4, .17, 6.5, cam, { lit: .45 });
  return { u(t) { const z = -16 + t * 7.5; tr.position.z = z; camMove(cam, t, 2.75, [-1.2, 1.4, z + 9], [-1.8, 1.8, z + 7.5 + 7.5 * 2.75 - t * 7.5], [1.7, 2.2, z], [HX, 4.3, HZ]);
    cam.position.z = L(z + 9, 9.5, E(t / 2.75)); cam.lookAt(L(1.7, HX, E(t / 2.75)), L(2.2, 4.0, E(t / 2.75)), L(z, HZ, E(t / 2.75)));
    h.lookAt(cam); h.face({ eyes: 'happy', mouth: 'grin', blush: true }); h.set(...G); } }; });
// 6 red for Dad's car 11.5-13.65: Dad's convertible brakes hard, Dad frowns
S(2.15, 'morning', (sc, cam) => { const h = makeHero(sc), c = car2(0x6a8a5a); sc.add(c);
  const dadA = driver({ shirt: '#5f9e6f', pants: '#3e3a5a', hair: 'boy', hairCol: '#2a1e16', face: { eyes: 'normal', mouth: 'smile', look: [.5, 0] }, arms: { L: [1.3, 2.0], R: [1.3, 2.0] } });
  const dadB = driver({ shirt: '#5f9e6f', pants: '#3e3a5a', hair: 'boy', hairCol: '#2a1e16', face: { eyes: 'wide', brow: 'angry', mouth: 'o', look: [1, -.6] }, arms: { L: [1.3, 2.0], R: [1.3, 2.0] } });
  const dad = stand(sc, dadA, 1.5, 0, 0, 0, cam, { lit: .45 }); dad.removeFromParent(); c.add(dad); dad.position.set(0, .45, -.3);
  return { u(t) { const stop = 1.0, zz = t < stop ? -14 + t * 8 : -14 + stop * 8 + Math.min(.5, (t - stop) * 3) ; c.position.set(1.6, 0, zz); c.rotation.x = t > stop && t < stop + .35 ? -Math.sin((t - stop) / .35 * Math.PI) * .06 : 0;
    camMove(cam, t, 2.15, [5.2, 1.3, -1.5], [4.6, 1.6, -3.0], [1.6, 1.2, -9], [1.6, 1.5, -6.2], { fov0: 44 }); dad.lookAt(cam.position.x, dad.getWorldPosition(new T.Vector3()).y, cam.position.z);
    if (t > stop) swapTex(dad, dadB); h.lookAt(cam); h.face({ eyes: 'happy', mouth: 'grin', brow: 'angry' }); h.set(...(t > stop - .2 ? R : G)); } }; });
// 7 "Twice." 13.65-14.8: punch-in on hero smirk with red, Dad honks in the background
S(1.15, 'morning', (sc, cam) => { const h = makeHero(sc);
  return { u(t) { camMove(cam, t, 1.15, [HX - 1.4, 4.0, HZ + 5.6], [HX - 1.2, 4.0, HZ + 4.8], AIM, AIM, { fov0: 56, fov1: 52, ease: x => 1 - Math.pow(1 - x, 4) }); h.lookAt(cam); h.face({ eyes: 'wink', brow: 'angry', mouth: 'grin' }); h.set(...R); } }; });
// 8 school bus honked 14.8-16.55: worm's-eye, bus looms
S(1.75, 'chaos', (sc, cam) => { const h = makeHero(sc), b = schoolBus(); sc.add(b);
  return { u(t) { b.position.set(1.7, 0, -15 + t * 3.2); b.position.y = t > .4 && t < .9 ? Math.abs(Math.sin(t * 40)) * .04 : 0; camMove(cam, t, 1.75, [1.1, .35, -.6], [1.0, .3, -1.6], [1.6, 2.4, -9], [1.6, 2.8, -9], { fov0: 70, fov1: 76, shake: t > .4 && t < .9 ? .03 : 0 }); h.lookAt(cam); h.face({ eyes: 'wide', brow: 'up', mouth: 'o' }); h.set(...R); } }; });
// 9 panicked, every color at once 16.55-19.45: strobe, shake, circling camera
S(2.9, 'chaos', (sc, cam) => { const h = makeHero(sc);
  return { u(t) { const a = .4 + t * .55; const p = [HX + Math.sin(a) * 5.1, 3.8 + Math.sin(t * 2) * .3, HZ + Math.cos(a) * 5.1]; cam.position.set(...p); cam.position.x += Math.sin(t * 61) * .03; cam.position.y += Math.cos(t * 53) * .03; cam.lookAt(...AIM); cam.fov = 52; cam.updateProjectionMatrix();
    h.lookAt(cam); h.g.rotation.z = Math.sin(t * 30) * .025; const ph = Math.floor(t * 12) % 4; h.set(...(t < .35 ? R : ph === 0 ? [1, 1, 1] : ph === 1 ? R : ph === 2 ? Yw : G));
    h.face({ eyes: 'wide', brow: 'worry', mouth: 'open', sweat: true, look: [Math.sin(t * 9), Math.cos(t * 7) * .5] }); } }; });
// 10 "Cars stopped." 19.45-21.05: wide, every car brakes at once
S(1.6, 'chaos', (sc, cam) => { const h = makeHero(sc), cars = [];
  [[1.6, -7, 0xd04a5a], [1.6, -13, 0x4aa05a], [1.6, -19, 0xf6c21a], [-1.6, 8, 0x4a7ad0], [-1.6, 14, 0xf0a030], [-1.6, 20, 0x9a6ad0]].forEach(([x, z, c]) => { const ca = car2(c); ca.position.set(x, 0, z); ca.rotation.y = x > 0 ? 0 : Math.PI; sc.add(ca); cars.push([ca, z, x > 0 ? 1 : -1]); });
  return { u(t) { camMove(cam, t, 1.6, [-6.5, 6.5, 13], [-6.0, 5.6, 11], [0, 0, -2], [0, .5, -2], { fov0: 52 }); h.lookAt(cam); h.face({ eyes: 'wide', mouth: 'o' }); const ph = Math.floor(t * 12) % 3; h.set(...[R, Yw, G][ph]);
    cars.forEach(([c, z, d]) => { const k = Math.min(t, .45); c.position.z = z + d * (k * 6 - (k * k) * 4); c.rotation.x = t > .45 && t < .8 ? -d * Math.sin((t - .45) / .35 * Math.PI) * .05 : 0; }); } }; });
// 11 "Even the pigeons stopped." 21.05-23.1: ground-level, pigeons frozen mid-step, one turns to camera
S(2.05, 'chaos', (sc, cam) => { const h = makeHero(sc), ps = []; for (let i = 0; i < 7; i++) { const p = pigeon(i + 3); p.position.set(-1.8 + (i % 4) * 1.1, .02, 3.2 + Math.floor(i / 4) * .9); sc.add(p); ps.push(p); }
  return { u(t) { camMove(cam, t, 2.05, [-.2, .45, 8.6], [0, .45, 7.8], [-.2, .3, 3.6], [-.2, .45, 3.4], { fov0: 30 }); h.lookAt(cam); h.face({ eyes: 'wide', mouth: 'o' }); h.set(...[R, Yw, G][Math.floor(t * 10) % 3]);
    ps.forEach((p, i) => { p.position.y = t < .5 ? Math.abs(Math.sin(t * 18 + i)) * .03 : .02; }); ps[1].rotation.y = t > 1.0 ? L(ps[1].rotation.y, Math.atan2(cam.position.x - ps[1].position.x, cam.position.z - ps[1].position.z), .2) : ps[1].rotation.y; } }; });
// 12 Grandma starts crossing 23.1-25.5: golden, low tracking from the curb
const GA = grandma({ legs: [-.18, .18] }), GB = grandma({ legs: [.18, -.18] }), GW = grandma({ wave: true, face: { eyes: 'happy', mouth: 'grin' } });
S(2.4, 'golden', (sc, cam) => { const h = makeHero(sc), sig = signalBox(sc); const gm = stand(sc, GA, 1.55, -4.6, .17, CWZ, cam, { lit: .5 });
  return { u(t) { const x = -4.6 + Math.max(0, t - .6) * .18; gm.position.set(x, x < -3.5 ? .17 : 0, CWZ); swapTex(gm, Math.floor(t * 2.5) % 2 ? GB : GA);
    camMove(cam, t, 2.4, [-2.2, .8, CWZ + 4.2], [-2.8, 1.0, CWZ + 3.4], [-4.6, 1.0, CWZ], [-4.0, 1.0, CWZ]); gm.lookAt(cam.position.x, gm.position.y, cam.position.z); sig.show('', true); h.lookAt(cam); h.face({ eyes: 'normal', mouth: 'smile' }); h.set(...R); } }; });
// 13 "Slowly. Very slowly." 25.5-28.4: long lens side view, a snail overtakes her, drivers wait
S(2.9, 'golden', (sc, cam) => { const h = makeHero(sc); const gm = stand(sc, GA, 1.55, -3.0, 0, CWZ, cam, { lit: .5 });
  const sn = new T.Group(); sn.add(sm(new T.SphereGeometry(.09, 14, 10), smat(0xc88a4a), 0, .12, 0)); const sb = sm(new T.CapsuleGeometry(.04, .16, 6, 10), smat(0x9ad06a), 0, .04, .05); sb.rotation.x = Math.PI / 2; sn.add(sb); sn.position.set(-3.4, 0, CWZ - .6); sn.rotation.y = Math.PI / 2; sc.add(sn);
  return { u(t) { gm.position.x = -3.0 + t * .07; swapTex(gm, Math.floor(t * 1.2) % 2 ? GB : GA); sn.position.x = -3.4 + t * .32;
    camMove(cam, t, 2.9, [-3.0, .55, CWZ + 6.5], [-2.4, .55, CWZ + 6.4], [-3.0, .7, CWZ], [-2.6, .7, CWZ], { fov0: 24, fov1: 22 }); gm.lookAt(cam.position.x, gm.position.y, cam.position.z); h.set(...R); } }; });
// 14 countdown said three seconds 28.4-30.8: push in on the signal box: 3, red hand blinking, Grandma mid-road
S(2.4, 'golden', (sc, cam) => { const h = makeHero(sc), sig = signalBox(sc); const gm = stand(sc, GA, 1.55, -1.6, 0, CWZ, cam, { lit: .5 });
  return { u(t) { camMove(cam, t, 2.4, [SX + 1.4, 2.6, SZ + 3.4], [SX + .5, 2.95, SZ + 1.6], [SX, 3.0, SZ], [SX, 3.0, SZ], { fov0: 46, fov1: 40 }); sig.show('3', false); sig.g.children[2].material.color.setScalar(t % .5 < .32 ? 1 : .45); gm.lookAt(cam.position.x, 0, cam.position.z); h.set(...Yw); } }; });
// 15 "So I broke the rules. I held the green." 30.8-34.5: heroic low angle, light rays, green floods the street
S(3.7, 'golden', (sc, cam) => { const h = makeHero(sc);
  const ray = new T.Mesh(new T.ConeGeometry(2.6, 9, 32, 1, true), new T.MeshBasicMaterial({ color: 0x60ff90, transparent: true, opacity: 0, side: T.DoubleSide, depthWrite: false, blending: T.AdditiveBlending })); ray.position.set(HX - 2.2, 2.0, HZ + 2.2); ray.rotation.z = .9; ray.rotation.y = -.6; sc.add(ray);
  return { u(t) { camMove(cam, t, 3.7, [HX - 3.2, 1.1, HZ + 3.2], [HX - 2.0, 1.6, HZ + 2.4], [HX, 4.6, HZ], [HX, 4.4, HZ], { fov0: 56, fov1: 50 }); h.lookAt(cam);
    h.face(t < 1.9 ? { eyes: 'normal', brow: 'angry', mouth: 'grit', look: [0, 0] } : { eyes: 'normal', brow: 'angry', mouth: 'grin' });
    const gOn = t > 1.9 ? 1 : 0; h.set(t < 1.9 ? 1 : 0, 0, gOn); if (gOn) { h.lamps[2].m.emissiveIntensity = 2.0 + Math.sin(t * 9) * .3; h.lamps[2].pl.intensity = 6; } ray.material.opacity = gOn * .05 * Math.min(1, (t - 1.9) * 3); } }; });
// 16 "Ten seconds. A whole minute." 34.5-37.55: signal shows 10 then 60, hero straining, sweat; Grandma halfway
S(3.05, 'golden', (sc, cam) => { const h = makeHero(sc), sig = signalBox(sc); const gm = stand(sc, GA, 1.55, -.3, 0, CWZ, cam, { lit: .5 });
  return { u(t) { const kk = t < 1.5; sig.show(kk ? '10' : '60', false);
    if (kk) camMove(cam, t, 1.5, [SX + 1.2, 2.8, SZ + 2.6], [SX + .7, 2.95, SZ + 1.8], [SX, 3.0, SZ], [SX, 3.0, SZ], { fov0: 42 });
    else camMove(cam, t - 1.5, 1.55, [HX - 1.6, 4.0, HZ + 5.4], [HX - 1.3, 4.0, HZ + 4.7], AIM, AIM, { fov0: 52 });
    h.lookAt(cam); h.face({ eyes: 'normal', brow: 'angry', mouth: 'grit', sweat: true }); h.set(0, 0, 1); h.g.rotation.z = kk ? 0 : Math.sin(t * 35) * .012; gm.position.x = -.3 + t * .1; swapTex(gm, Math.floor(t * 1.4) % 2 ? GB : GA); gm.lookAt(cam.position.x, 0, cam.position.z); } }; });
// 17 every car waited... and every driver waved 37.55-41.5: crane along the queue, drivers wave (Dad too)
S(3.95, 'golden', (sc, cam) => { const h = makeHero(sc); const gm = stand(sc, GA, 1.55, 1.2, 0, CWZ, cam, { lit: .5 }); const ds = [];
  const looks = [['#5f9e6f', 'boy', '#2a1e16'], ['#f0a07a', 'mom', '#6a3a1e'], ['#8fb0f0', 'boy', '#3a2a1e'], ['#e0d070', 'mom', '#2a1e16']];
  looks.forEach(([sh, hr, hc], i) => { const c = car2([0x6a8a5a, 0xd04a5a, 0x4a7ad0, 0xf0a030][i]); c.position.set(1.6, 0, -1.5 - i * 5.2); sc.add(c);
    const A = driver({ shirt: sh, pants: '#3e3a5a', hair: hr, hairCol: hc, face: { eyes: 'normal', mouth: 'smile' }, arms: { L: [1.3, 2.0], R: [1.3, 2.0] } });
    const B = driver({ shirt: sh, pants: '#3e3a5a', hair: hr, hairCol: hc, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [1.3, 2.0], R: [2.5, 3.0] } });
    const Cc = driver({ shirt: sh, pants: '#3e3a5a', hair: hr, hairCol: hc, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [1.3, 2.0], R: [2.2, 2.3] } });
    const d = stand(sc, A, 1.5, 0, 0, 0, cam, { lit: .45 }); d.removeFromParent(); c.add(d); d.position.set(0, .45, -.3); ds.push([d, A, B, Cc, i]); });
  return { u(t) { { const z = L(-17, -1, E(t / 3.95)); cam.position.set(4.9, 2.0, z + 2.5); cam.lookAt(1.6, 1.3, z - 1.5); cam.fov = 50; cam.updateProjectionMatrix(); } gm.position.x = 1.2 + t * .1; swapTex(gm, Math.floor(t * 1.4) % 2 ? GB : GA); gm.lookAt(cam.position.x, 0, cam.position.z);
    ds.forEach(([d, A, B, Cc, i]) => { const w = t > 1.4 + i * .15; swapTex(d, w ? (Math.floor(t * 4 + i) % 2 ? B : Cc) : A); const p = d.getWorldPosition(new T.Vector3()); d.lookAt(cam.position.x, p.y, cam.position.z); }); h.lookAt(cam); h.set(0, 0, 1); } }; });
// 18 Grandma made it across and waved back 41.5-44.8: she steps on the curb, turns, waves; hero blushes
S(3.3, 'sunset', (sc, cam) => { const h = makeHero(sc); const gm = stand(sc, GA, 1.55, 3.4, 0, CWZ, cam, { lit: .5 });
  return { u(t) { const up = t > .9; gm.position.set(up ? 4.0 : 3.4 + t * .65, up ? .17 : 0, CWZ); swapTex(gm, t > 1.5 ? GW : (Math.floor(t * 2.5) % 2 ? GB : GA));
    if (t < 1.9) camMove(cam, t, 1.9, [1.2, 1.0, CWZ + 4.6], [1.8, 1.1, CWZ + 3.6], [3.6, 1.0, CWZ], [4.0, 1.1, CWZ], { fov0: 40 });
    else camMove(cam, t - 1.9, 1.4, [2.4, 3.7, HZ + 5.4], [2.6, 3.9, HZ + 4.7], AIM, AIM, { fov0: 52 });
    gm.lookAt(cam.position.x, gm.position.y, cam.position.z); h.lookAt(cam); h.face(t < 1.9 ? { eyes: 'normal', mouth: 'smile', look: [.4, .6] } : { eyes: 'happy', mouth: 'grin', blush: true }); h.set(0, 0, 1); } }; });
// 19 "Best day of my life." 44.8-46.65: pull back to the sunset street, hero glowing
S(1.85, 'sunset', (sc, cam) => { const h = makeHero(sc); const gm = stand(sc, GW, 1.55, 5.6, .17, CWZ + .6, cam, { lit: .5 });
  return { u(t) { camMove(cam, t, 1.85, [HX - 1.4, 4.0, HZ + 4.8], [HX - 5.5, 3.0, HZ + 11], AIM, [HX - 1, 3.4, HZ - 2], { fov0: 46, fov1: 52 }); h.lookAt(cam); gm.lookAt(cam.position.x, gm.position.y, cam.position.z);
    h.face({ eyes: 'happy', mouth: 'grin', blush: true }); h.set(0, 0, 1); } }; });
// 20 "Comment what I should wake up as next!" 46.65-49.5: back in close, wink, lights blink like the hook (loop)
S(2.85, 'sunset', (sc, cam) => { const h = makeHero(sc);
  return { u(t) { camMove(cam, t, 2.85, [1.6, 3.9, 7.2], [2.1, 4.0, 6.1], AIM, AIM, { fov0: 54, fov1: 52 }); h.lookAt(cam);
    h.face(t > 1.2 && t < 1.6 ? { eyes: 'wink', mouth: 'grin' } : { eyes: 'happy', mouth: 'grin', look: [0, 0] }); h.set(...(t < 2.2 ? [[1, 0, 0], [0, 1, 0], [0, 0, 1]][Math.floor(t * 3) % 3] : OFF)); } }; });
