
// ================= EPISODE 2: I Woke Up as Dad's Phone Battery =================
const SHOT_T0 = []; let _acc = 0;
function S(dur, build) { const t0 = _acc; _acc += dur; SHOT_T0.push(t0);
  K.shot({ dur, hud: false, vignette: false, setup() { const cam = K.camera(45); const r = build(cam) || {}; const post = makePost(K.renderer, { grade: r.grade || {} });
    return { scene: r.scene, camera: cam, update: (t, k) => r.u && r.u(t, k, t0 + t), post: (t) => post.render(r.scene, cam, r.focus ? r.focus(t) : 5, r.aper ?? .9) }; } }); }
const Ez = K.smooth, Lr = K.lerp;
function cm(cam, t, d, a, b, la, lb, fov0, fov1, ease = Ez) { const k = ease(Math.min(1, Math.max(0, t / d)));
  cam.position.set(Lr(a[0], b[0], k), Lr(a[1], b[1], k), Lr(a[2], b[2], k)); cam.position.x += Math.sin(t * 1.3) * .012; cam.position.y += Math.sin(t * 1.9 + 1) * .012;
  cam.lookAt(Lr(la[0], lb[0], k), Lr(la[1], lb[1], k), Lr(la[2], lb[2], k)); if (fov0) { cam.fov = Lr(fov0, fov1 ?? fov0, k); cam.updateProjectionMatrix(); } }
const dist = (cam, p) => cam.position.distanceTo(new T.Vector3(...p));

// ---------- the circuit world (inside the phone) ----------
function pcbTex() { const c = cv(1024, 1024), g = c.getContext('2d'), r = K.rng(5); g.fillStyle = '#0b2a2a'; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 2000; i++) { g.fillStyle = `rgba(20,80,70,${r() * .5})`; g.fillRect(r() * 1024, r() * 1024, 2, 2); }
  const e = cv(1024, 1024), eg = e.getContext('2d'); eg.fillStyle = '#000'; eg.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 70; i++) { let x = Math.round(r() * 32) * 32, y = Math.round(r() * 32) * 32; const col = r() < .7 ? '#29e0c0' : '#ffb040';
    for (const G of [g, eg]) { G.strokeStyle = G === g ? '#c9a24a' : col; G.lineWidth = G === g ? 6 : 4; G.beginPath(); G.moveTo(x, y); }
    let xx = x, yy = y; for (let s = 0; s < 4; s++) { if (r() < .5) xx += (r() < .5 ? -1 : 1) * Math.round(r() * 6) * 32; else yy += (r() < .5 ? -1 : 1) * Math.round(r() * 6) * 32; g.lineTo(xx, yy); eg.lineTo(xx, yy); }
    g.stroke(); eg.stroke(); for (const G of [g, eg]) { G.beginPath(); G.arc(xx, yy, 8, 0, 7); G.fillStyle = G === g ? '#e0c060' : col; G.fill(); } }
  const t = new T.CanvasTexture(c), te = new T.CanvasTexture(e); for (const x of [t, te]) { x.wrapS = x.wrapT = T.RepeatWrapping; x.repeat.set(6, 6); x.colorSpace = T.SRGBColorSpace; x.anisotropy = 16; } return [t, te]; }
let PCB = null;
function circuit(alarm = 0) {
  const sc = new T.Scene(); sc.background = new T.Color(0x041214); sc.fog = new T.Fog(0x062022, 10, 42);
  if (!PCB) PCB = pcbTex();
  const fl = new T.Mesh(new T.PlaneGeometry(80, 80), new T.MeshStandardMaterial({ map: PCB[0], emissiveMap: PCB[1], emissive: 0xffffff, emissiveIntensity: 1.2, roughness: .35, metalness: .4 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; sc.add(fl);
  const r = K.rng(3), chipM = smat(0x15161c, { roughness: .3, metalness: .3 }), pinM = smat(0xd8d8e0, { metalness: .9, roughness: .25 });
  for (let i = 0; i < 26; i++) { const a = r() * 6.28, d = 4 + r() * 16, x = Math.cos(a) * d, z = Math.sin(a) * d - 4; if (Math.abs(x) < 2.5 && z > -3) continue;
    const w = 1 + r() * 2.5, h = .3 + r() * 1.6, dd = 1 + r() * 2.5; const ch = sm(rbox(w, h, dd, .08, 2), chipM, x, h / 2, z); ch.rotation.y = Math.round(r() * 4) * Math.PI / 2; sc.add(ch);
    for (let p = 0; p < Math.floor(w / .3); p++) for (const s of [-1, 1]) { const pin = sm(new T.BoxGeometry(.08, .12, .3), pinM, -w / 2 + .2 + p * .3, .06, s * (dd / 2 + .12)); pin.position.applyEuler(ch.rotation); pin.position.add(new T.Vector3(x, 0, z)); sc.add(pin); }
    if (r() < .5) { const led = sm(new T.SphereGeometry(.09, 12, 8), new T.MeshStandardMaterial({ color: 0x40fff0, emissive: [0x40fff0, 0xff6040, 0x60ff60][i % 3], emissiveIntensity: 3 }), x, h + .1, z); sc.add(led); } }
  for (let i = 0; i < 12; i++) { const a = r() * 6.28, d = 5 + r() * 12; const cp = sm(new T.CylinderGeometry(.35, .35, 1.2 + r(), 24), smat([0x2a4ad0, 0x2a2a30, 0xd09030][i % 3], { roughness: .3, metalness: .2 }), Math.cos(a) * d, .7, Math.sin(a) * d - 5); sc.add(cp); }
  sc.add(new T.HemisphereLight(0x80e0e0, 0x10201e, 1.3)); const key = new T.DirectionalLight(0xdff6ff, 2.6); key.position.set(4, 9, 6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); const c = key.shadow.camera; c.left = c.bottom = -12; c.right = c.top = 12; sc.add(key);
  const rim = new T.PointLight(0x30ffd0, 18, 14, 1.6); rim.position.set(-3, 3, -3); sc.add(rim);
  const al = new T.SpotLight(0xff2020, 0, 30, .5, .6, 1); al.position.set(0, 7, 0); sc.add(al, al.target);
  return { sc, fl, alarm: al, rim };
}
// hero battery: rounded body, glass charge window, face with lip flap, hair tuft
function heroFaceB(f) { const c = cv(600, 560), g = c.getContext('2d');
  for (const s of [-1, 1]) { const x = 300 + s * 120, y = 200;
    if (f.eyes === 'closed' || (f.eyes === 'wink' && s > 0)) { g.beginPath(); g.moveTo(x - 50, y + 4); g.quadraticCurveTo(x, y + 34, x + 50, y + 4); g.lineWidth = 16; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    else if (f.eyes === 'happy') { g.beginPath(); g.arc(x, y + 22, 50, Math.PI * 1.1, Math.PI * 1.9); g.lineWidth = 18; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    else { const b = f.eyes === 'wide' ? 1.2 : f.eyes === 'squint' ? .55 : 1; g.beginPath(); g.ellipse(x, y, 60, 70 * b, 0, 0, 7); g.fillStyle = '#fff'; g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke();
      const lx = (f.look?.[0] || 0) * 20, ly = (f.look?.[1] || 0) * 22; g.beginPath(); g.ellipse(x + lx, y + ly + 6, 28, 34 * Math.min(1, b + .2), 0, 0, 7); g.fillStyle = INK; g.fill(); g.beginPath(); g.arc(x + lx - 10, y + ly - 6, 10, 0, 7); g.fillStyle = '#fff'; g.fill(); }
    if (f.brow) { const a = f.brow === 'angry' ? s * .35 : f.brow === 'worry' ? -s * .3 : 0; g.save(); g.translate(x, y - 100 - (f.brow === 'up' ? 16 : 0)); g.rotate(a); g.beginPath(); g.moveTo(-48, 0); g.lineTo(48, 0); g.lineWidth = 18; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); g.restore(); }
    g.beginPath(); g.ellipse(300 + s * 205, 285, 38, 20, 0, 0, 7); g.fillStyle = 'rgba(255,110,140,.6)'; g.fill(); }
  if (f.sweat) { g.beginPath(); g.moveTo(520, 60); g.quadraticCurveTo(565, 135, 520, 148); g.quadraticCurveTo(476, 135, 520, 60); g.fillStyle = '#8fd0ff'; g.fill(); g.lineWidth = 6; g.strokeStyle = INK; g.stroke(); }
  const o = Math.max(0, Math.min(1, f.open || 0)), mx = 300, my = 400; g.lineWidth = 14; g.strokeStyle = INK; g.lineCap = 'round';
  if (f.mouth === 'grit') { g.beginPath(); g.roundRect(mx - 90, my - 28, 180, 56, 16); g.fillStyle = '#fff'; g.fill(); g.stroke(); g.beginPath(); g.moveTo(mx - 90, my); g.lineTo(mx + 90, my); g.lineWidth = 8; g.stroke(); }
  else if (o > .08 || f.mouth === 'open' || f.mouth === 'o') { const oo = f.mouth === 'o' ? .9 : Math.max(o, f.mouth === 'open' ? .8 : 0), w = f.mouth === 'o' ? 50 : 95;
    g.beginPath(); g.ellipse(mx, my + 10, w, 18 + 70 * oo, 0, 0, 7); g.fillStyle = '#7a1e2c'; g.fill(); g.stroke(); g.save(); g.clip(); g.beginPath(); g.ellipse(mx, my + 20 + 60 * oo, 50, 28, 0, 0, 7); g.fillStyle = '#ff7a8a'; g.fill(); g.fillStyle = '#fff'; g.fillRect(mx - 80, my - 30 - 70 * oo, 160, 26 + 50 * oo); g.restore(); }
  else if (f.mouth === 'frown') { g.beginPath(); g.arc(mx, my + 70, 70, Math.PI * 1.2, Math.PI * 1.8); g.stroke(); }
  else { g.beginPath(); g.arc(mx, my - 40, 80, Math.PI * .2, Math.PI * .8); g.stroke(); }
  return c; }
function makeBattery(sc) {
  const g = new T.Group();
  const body = sm(rbox(1.6, 2.6, .8, .22, 5), smat(0x7fb6e8, { roughness: .38, metalness: .05 }), 0, 1.45, 0); g.add(body);
  g.add(sm(rbox(.6, .26, .45, .08, 3), smat(0xc8ccd8, { metalness: .85, roughness: .25 }), 0, 2.86, 0));
  g.add(sm(rbox(1.62, .16, .82, .06, 3), smat(0xf5c32c, { roughness: .4 }), 0, .55, 0));
  // charge window (glass) + fill
  const win = new T.Mesh(rbox(1.2, .9, .1, .06, 3), new T.MeshStandardMaterial({ color: 0x1c2636, roughness: .08, metalness: .1 })); win.position.set(0, 1.0, .38); g.add(win);
  for (let i = 1; i < 5; i++) g.add(sm(new T.BoxGeometry(.025, .8, .02), smat(0x55657a), -.54 + i * .216, 1.0, .445));
  const fillM = new T.MeshStandardMaterial({ color: 0xff2a2a, emissive: 0xff2a2a, emissiveIntensity: 2.2 }), fill = new T.Mesh(new T.BoxGeometry(1.08, .78, .04), fillM); fill.geometry.translate(.54, 0, 0); fill.position.set(-.54, 1.0, .44); g.add(fill);
  const glow = new T.PointLight(0xff2a2a, 3, 4, 2); glow.position.set(0, 1.0, .9); g.add(glow);
  // face
  const fc = heroFaceB({}), ft = new T.CanvasTexture(fc); ft.colorSpace = T.SRGBColorSpace;
  const fp = new T.Mesh(new T.PlaneGeometry(1.45, 1.35), new T.MeshBasicMaterial({ map: ft, transparent: true, depthWrite: false })); fp.position.set(0, 2.05, .405); g.add(fp);
  const hc = cv(600, 360), hg = hc.getContext('2d'); hair(hg, 300, 360, 270, 'boy', '#5a3420'); const ht = new T.CanvasTexture(hc); ht.colorSpace = T.SRGBColorSpace;
  const hp = new T.Mesh(new T.PlaneGeometry(1.55, .93), new T.MeshBasicMaterial({ map: ht, transparent: true, alphaTest: .4, side: T.DoubleSide })); hp.position.set(-.05, 3.05, .1); g.add(hp);
  // percent readout under the window
  const pc = cv(256, 96), pt = new T.CanvasTexture(pc); pt.colorSpace = T.SRGBColorSpace; const pp = new T.Mesh(new T.PlaneGeometry(.9, .34), new T.MeshBasicMaterial({ map: pt, transparent: true })); pp.position.set(0, 1.0, .47); g.add(pp);
  sc.add(g); let fk = '', pk = '';
  return { g, body, glow,
    level(v, blink = false, t = 0) { fill.scale.x = v > 0 ? Math.max(.07, v) : .001; const on = !blink || (t % .5 < .3); fillM.emissiveIntensity = v > 0 ? (on ? 2.4 : .6) : 0; glow.intensity = v > 0 ? (on ? 4 : 1) : 0;
      const s = Math.round(v * 100) + '%'; if (s !== pk) { pk = s; const x = pc.getContext('2d'); x.clearRect(0, 0, 256, 96); x.font = '800 80px Inter, Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = v > 0 ? '#ff5a4a' : '#5a6070'; x.fillText(v > 0 ? s : '0%', 128, 50); pt.needsUpdate = true; } },
    face(f) { const k = JSON.stringify(f); if (k === fk) return; fk = k; ft.image = heroFaceB(f); ft.needsUpdate = true; },
    look(cam) { g.rotation.y = Math.atan2(cam.position.x - g.position.x, cam.position.z - g.position.z); } };
}
// ---------- the school auditorium ----------
function woodTex() { return noiseTex(512, 512, '#9a6434', [['#7a4a24', .9], ['#b8783e', .6]], [8, 3], { lines: 30, seed: 4 }); }
function curtain(w, h, col) { const g = new T.PlaneGeometry(w, h, 80, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, Math.sin(p.getX(i) * 5.5) * .22); g.computeVertexNormals(); return new T.Mesh(g, smat(col, { roughness: .8, side: T.DoubleSide })); }
function backdrop() { const c = cv(1024, 512), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#6fb4ff'); gr.addColorStop(1, '#cfeaff'); g.fillStyle = gr; g.fillRect(0, 0, 1024, 512);
  g.fillStyle = '#ffd84a'; g.beginPath(); g.arc(820, 120, 70, 0, 7); g.fill(); g.strokeStyle = '#f0a020'; g.lineWidth = 10; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.28; g.beginPath(); g.moveTo(820 + Math.cos(a) * 85, 120 + Math.sin(a) * 85); g.lineTo(820 + Math.cos(a) * 120, 120 + Math.sin(a) * 120); g.stroke(); }
  for (const [x, col] of [[180, '#6ac04a'], [520, '#58b040'], [900, '#6ac04a']]) { g.fillStyle = col; g.beginPath(); g.ellipse(x, 520, 330, 170, 0, 0, 7); g.fill(); }
  g.fillStyle = '#ffffff'; for (const [x, y] of [[200, 110], [420, 70]]) { for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(x + k * 34, y + (k % 2) * 10, 34, 0, 7); g.fill(); } }
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; }
function backOf(o) { const c = person(Object.assign({ face: { eyes: 'closed' } }, o)); const g = c.getContext('2d'); g.translate(0, 60); g.beginPath(); g.arc(350, 265, 215, 0, 7); g.fillStyle = o.hairCol || '#3a2a1e'; g.fill(); g.lineWidth = 14; g.strokeStyle = INK; g.stroke(); return c; }
function sisterDraw(p) { const c = person({ shirt: '#5fc06a', pants: '#3f8a4a', hair: 'mom', hairCol: '#7a3f22', face: p.face, arms: p.arms || { L: [.3, .1], R: [.3, .1] }, legs: [0, 0], shoe: '#2f6a3a' });
  const out = cv(700, 1360), g = out.getContext('2d'); g.translate(0, 60);
  for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; g.save(); g.translate(350 + Math.cos(a) * 250, 265 + Math.sin(a) * 250); g.rotate(a + Math.PI / 2); g.beginPath(); g.ellipse(0, 0, 62, 100, 0, 0, 7); g.fillStyle = i % 2 ? '#ffd84a' : '#ffc23a'; g.fill(); g.lineWidth = 12; g.strokeStyle = INK; g.stroke(); g.restore(); }
  g.translate(0, -60); g.drawImage(c, 0, 0); return out; }
const DADC = { shirt: '#5f9e6f', pants: '#3e3a5a', hair: 'boy', hairCol: '#2a1e16' }, MOMC = { shirt: '#a77fd6', pants: '#3e3a5a', hair: 'mom', hairCol: '#5a3420', collar: '#f3ece0' };
const DADPOS = [1.0, 0, 4.0], MOMPOS = [-.1, 0, 4.0];
function auditorium({ curtainsOpen = 1, stageLight = 1, phoneGlow = 1, houseDim = 1 } = {}) {
  const sc = new T.Scene(); sc.background = new T.Color(0x07060e); sc.fog = new T.Fog(0x0b0a18, 14, 40);
  const fl = new T.Mesh(new T.PlaneGeometry(40, 40), smat(0x241a2a, { roughness: .9 })); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; sc.add(fl);
  // stage
  const wt = woodTex(); const st = sm(new T.BoxGeometry(14, 1.1, 6), smat(0xffffff, { map: wt, roughness: .55 }), 0, .55, -9); sc.add(st);
  sc.add(sm(new T.BoxGeometry(14.2, .12, .2), smat(0x3a2418), 0, 1.1, -5.95));
  const bd = new T.Mesh(new T.PlaneGeometry(12, 6.5), new T.MeshStandardMaterial({ map: backdrop(), roughness: 1 })); bd.position.set(0, 4.3, -11.9); sc.add(bd);
  // cardboard props on stage
  for (const [x, s] of [[-3.8, 1.1], [4.2, .9]]) { const tr = sm(new T.CylinderGeometry(.12, .16, 1.6 * s, 10), smat(0x8a5a32), x, 1.1 + .8 * s, -10); sc.add(tr); sc.add(sm(lumpy(.8 * s, x > 0 ? 3 : 7, .15), smat(0x4fa848), x, 1.1 + 1.9 * s, -10)); }
  // proscenium + curtains
  const red = 0x9a1424;
  const L = curtain(4.2, 7.5, red), R = curtain(4.2, 7.5, red); L.position.set(-5 + (1 - curtainsOpen) * 2.9, 4.85, -6.3); R.position.set(5 - (1 - curtainsOpen) * 2.9, 4.85, -6.3); sc.add(L, R);
  const top = curtain(15, 1.6, red); top.position.set(0, 8.0, -6.2); sc.add(top);
  sc.add(sm(new T.BoxGeometry(16, 1.2, .5), smat(0x2a1a2a), 0, 9.2, -6.1));
  for (const s of [-1, 1]) sc.add(sm(new T.BoxGeometry(1.2, 9.5, .6), smat(0x2a1a2a), s * 7.6, 4.75, -6.1));
  // spotlight on centre stage + visible beam
  const sp = new T.SpotLight(0xffe2b0, 160 * stageLight, 30, .28, .45, 1.4); sp.position.set(0, 11, 2); sp.target.position.set(0, 1.1, -8.5); sp.castShadow = true; sp.shadow.mapSize.set(1024, 1024); sc.add(sp, sp.target);
  const beamG = new T.ConeGeometry(2.2, 13, 40, 1, true); beamG.translate(0, -6.5, 0); const beam = new T.Mesh(beamG, new T.MeshBasicMaterial({ color: 0xffe2b0, transparent: true, opacity: .07 * stageLight, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide, fog: false }));
  beam.position.copy(sp.position); beam.lookAt(sp.target.position); beam.rotateX(-Math.PI / 2); sc.add(beam);
  const wash = new T.PointLight(0xff9a5a, 14 * stageLight, 18, 1.6); wash.position.set(0, 3, -5); sc.add(wash);
  sc.add(new T.HemisphereLight(0x7a6ac0, 0x1a1020, .8 * houseDim + .2)); sc.add(new T.AmbientLight(0x4a4080, .6));
  // seats: rows facing the stage
  const seatM = smat(0x8a1a2a, { roughness: .7 }), armM = smat(0x1b1b24);
  for (let row = 0; row < 7; row++) for (let i = -5; i <= 5; i++) { const x = i * 1.0, z = 1 + row * 1.5; if (row === 2 && (i === 1 || i === 0)) { /* Dad & Mom seats below */ }
    const g = new T.Group(); g.add(sm(rbox(.82, .9, .14, .05, 2), seatM, 0, .9, .3)); g.add(sm(rbox(.82, .14, .7, .05, 2), seatM, 0, .5, 0)); g.add(sm(new T.BoxGeometry(.08, .55, .7), armM, .45, .45, 0)); g.position.set(x, 0, z); sc.add(g); }
  // audience: backs of heads in rows in front of Dad (rows 0-1), faces turned to stage
  const r = K.rng(12); const hairs = ['#2a1e16', '#6a3a1e', '#c9a070', '#1b1b24', '#8a5a32'];
  for (let row = 0; row < 2; row++) for (let i = -5; i <= 5; i++) { if (r() < .25) continue; const o = { shirt: ['#7fd08a', '#f0a07a', '#8fb0f0', '#e0d070', '#c08fe0'][Math.floor(r() * 5)], pants: '#3e3a5a', hair: r() < .5 ? 'mom' : 'boy', hairCol: hairs[Math.floor(r() * 5)] };
    const p = stand(sc, backOf(o), 1.35, i * 1.0 + (r() - .5) * .1, .35, 1 + row * 1.5 + .05, { position: new T.Vector3(0, 0, 20) }, { lit: .25, shadow: false }); p.rotation.set(0, 0, 0); }
  // Dad's phone (3D) + screen glow
  const phone = new T.Group(); phone.add(sm(rbox(.36, .7, .05, .05, 3), smat(0x15161c, { metalness: .4, roughness: .3 }), 0, 0, 0));
  const scr = cv(360, 700), scrT = new T.CanvasTexture(scr); scrT.colorSpace = T.SRGBColorSpace; const scrM = new T.MeshBasicMaterial({ map: scrT, toneMapped: false }); const sp2 = new T.Mesh(new T.PlaneGeometry(.32, .64), scrM); sp2.position.z = .028; phone.add(sp2);
  const pg = new T.PointLight(0x7ab8ff, 2.2 * phoneGlow, 2.5, 1.5); pg.position.set(0, .2, .5); phone.add(pg);
  phone.position.set(DADPOS[0] + .05, 1.12, DADPOS[2] - .38); phone.rotation.x = -.75; sc.add(phone);
  return { sc, phone, scr, scrT, scrM, pglow: pg, spot: sp, beam, wash, curtL: L, curtR: R };
}
function drawScreen(c, mode, pct, bright = 1, t = 0) { const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, 360, 700); if (mode === 'off') return;
  g.globalAlpha = bright;
  if (mode === 'feed') { g.fillStyle = '#f4f4f8'; g.fillRect(0, 0, 360, 700); for (let i = 0; i < 4; i++) { const y = ((i * 190 - t * 120) % 760 + 760) % 760 - 60; g.fillStyle = ['#ffb0a0', '#a0d0ff', '#c0f0a0', '#ffe090'][i]; g.fillRect(20, y, 320, 150); g.fillStyle = '#ccc'; g.fillRect(20, y + 158, 200, 12); } }
  if (mode === 'game') { const cols = ['#ff4f7a', '#4fd0ff', '#ffd84a', '#7aff6a', '#c07aff']; g.fillStyle = '#2a1650'; g.fillRect(0, 0, 360, 700); for (let y = 0; y < 8; y++) for (let x = 0; x < 6; x++) { const k = (x * 7 + y * 3 + Math.floor(t * 4) * (x === 2 ? 1 : 0)) % 5; g.fillStyle = cols[k]; g.beginPath(); g.arc(40 + x * 56, 150 + y * 62, 22 + (x === 2 && y === 4 ? Math.sin(t * 10) * 4 : 0), 0, 7); g.fill(); }
    g.fillStyle = '#fff'; g.font = '800 40px Inter, Arial'; g.textAlign = 'center'; g.fillText('LEVEL 12', 180, 90); }
  if (mode === 'fish') { const gr = g.createLinearGradient(0, 0, 0, 700); gr.addColorStop(0, '#5fd0ff'); gr.addColorStop(1, '#0a4a8a'); g.fillStyle = gr; g.fillRect(0, 0, 360, 700);
    for (let i = 0; i < 3; i++) { const x = (t * 90 + i * 140) % 440 - 40, y = 260 + i * 140 + Math.sin(t * 3 + i) * 20; g.fillStyle = ['#ff9a3a', '#ffd84a', '#ff6a8a'][i]; g.beginPath(); g.ellipse(x, y, 46, 26, 0, 0, 7); g.fill(); g.beginPath(); g.moveTo(x - 40, y); g.lineTo(x - 80, y - 26); g.lineTo(x - 80, y + 26); g.fill(); g.fillStyle = '#111'; g.beginPath(); g.arc(x + 22, y - 6, 6, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(0,0,0,.5)'; g.fillRect(0, 610, 360, 90); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(30, 635); g.lineTo(30, 675); g.lineTo(62, 655); g.fill(); g.fillStyle = '#ff3a3a'; g.fillRect(80, 650, 160, 8); }
  g.globalAlpha = 1; g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, 0, 360, 44); g.fillStyle = pct <= 4 ? '#ff4a3a' : '#fff'; g.font = '700 26px Inter, Arial'; g.textAlign = 'right'; g.fillText(pct + '%', 300, 32);
  g.strokeStyle = g.fillStyle; g.lineWidth = 3; g.strokeRect(308, 14, 36, 20); g.fillRect(310, 16, 32 * pct / 100 + 2, 16);
  if (bright < 1) { g.fillStyle = `rgba(0,0,0,${(1 - bright) * .75})`; g.fillRect(0, 0, 360, 700); }
}
function dadDraw(p) { return person(Object.assign({}, DADC, { face: p.face, arms: p.arms || { L: [1.2, 2.2], R: [1.2, 2.2] }, legs: [0, 0] })); }
function momDraw(p) { return person(Object.assign({}, MOMC, { face: p.face, arms: p.arms || { L: [.3, .1], R: [.3, .1] }, legs: [0, 0] })); }
const AUD_GRADE = { lift: [.03, .01, .06], gain: [1.06, .98, 1.0], sat: 1.15, con: 1.06, vig: .4, exp: 1.6 };
const PCB_GRADE = { lift: [.0, .03, .04], gain: [.98, 1.04, 1.06], sat: 1.18, con: 1.08, vig: .4, exp: 1.3 };
const HERO_AT = [0, 2.0, 0], HEAD = [DADPOS[0], 1.6, DADPOS[2]], MHEAD = [MOMPOS[0], 1.57, MOMPOS[2]];
const talk = gt => ampAt(gt);

// ============ SHOTS ============
// 1 hook (0-2.95): circuit world, hero wakes, push in
S(2.95, cam => { const W = circuit(), h = makeBattery(W.sc);
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: .7,
    u(t, k, gt) { cm(cam, t, 2.95, [1.4, 2.4, 7.0], [.6, 2.2, 4.6], HERO_AT, HERO_AT, 40, 38); h.look(cam); h.level(.04, true, t);
      h.face(t < .15 ? { eyes: 'closed' } : { eyes: t < 1.2 ? 'wide' : 'normal', brow: 'up', open: talk(gt), look: [0, 0] }); h.g.scale.y = 1 + (t > .15 && t < .45 ? Math.sin((t - .15) / .3 * Math.PI) * .06 : 0); } }; });
// 2 "Four percent." ECU on the charge window
S(1.6, cam => { const W = circuit(), h = makeBattery(W.sc);
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, [0, 1, .4]), aper: 1.4,
    u(t, k, gt) { cm(cam, t, 1.6, [-.6, 1.4, 3.4], [.2, 1.2, 2.9], [0, 1.2, 0], [0, 1.05, 0], 36, 32); h.look(cam); h.g.rotation.y += .3; h.level(.04, true, t); h.face({ eyes: 'normal', brow: 'worry', open: talk(gt), look: [0, 1] }); } }; });
// 3 "And Dad never charges his phone." phone-POV up at Dad's face, blue glow
S(2.5, cam => { const A = auditorium({ curtainsOpen: 0, stageLight: .3 }), dad = puppet(A.sc, dadDraw, 1.75, DADPOS[0], .25, DADPOS[2]);
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, HEAD), aper: 1.1,
    u(t, k, gt) { cm(cam, t, 2.5, [DADPOS[0] + .7, .98, DADPOS[2] - .75], [DADPOS[0] + .58, 1.02, DADPOS[2] - .6], HEAD, HEAD, 56, 52); dad.face(cam);
      dad.draw({ face: { eyes: 'normal', mouth: 'smile', look: [0, 1] }, arms: { L: [1.2, 2.4], R: [1.2, 2.2 + Math.sin(t * 6) * .1] } }); drawScreen(A.scr, 'feed', 4, 1, t); A.scrT.needsUpdate = true; } }; });
// 4 "So I went low-power." hero squeezes, the board dims
S(2.4, cam => { const W = circuit(), h = makeBattery(W.sc);
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: .8,
    u(t, k, gt) { cm(cam, t, 2.4, [-3.0, 1.6, 4.2], [-1.6, 2.0, 4.6], HERO_AT, HERO_AT, 42); h.look(cam); h.level(.04, false); const d = 1 - Ez(Math.min(1, t / 1.2)) * .8; W.fl.material.emissiveIntensity = 1.2 * d; W.rim.intensity = 18 * d;
      h.face({ eyes: 'squint', brow: 'angry', open: talk(gt), mouth: t > 1.2 ? 'grit' : undefined }); } }; });
// 7 "Then Dad opened a game." push into the bright game screen
S(2.2, cam => { const A = auditorium({ curtainsOpen: 0, stageLight: .3 }), dad = puppet(A.sc, dadDraw, 1.75, DADPOS[0], .25, DADPOS[2]); 
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, A.phone.position.toArray()), aper: 1.5,
    u(t) { const P = A.phone.position.toArray(); cm(cam, t, 2.2, [P[0] + .25, P[1] + .7, P[2] + .5], [P[0] + .02, P[1] + .4, P[2] + .28], P, P, 42, 34); dad.mesh.visible = false; drawScreen(A.scr, 'game', 4, 1, t); A.scrT.needsUpdate = true; A.pglow.color.setHex(0xc07aff); A.pglow.intensity = 3; dad.draw({ face: { eyes: 'wide', mouth: 'grin', look: [0, 1] } }); } }; });
// 8 "Three percent." hero gasps, bar drops
S(1.6, cam => { const W = circuit(), h = makeBattery(W.sc);
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: .8,
    u(t, k, gt) { cm(cam, t, 1.6, [.0, 2.0, 3.6], [.0, 2.0, 3.0], HERO_AT, HERO_AT, 42, 38, x => 1 - Math.pow(1 - x, 3)); h.look(cam); h.level(t < .4 ? .04 : .03, true, t); h.face({ eyes: 'wide', brow: 'worry', open: Math.max(talk(gt), t < .5 ? .7 : 0), sweat: true }); } }; });
// 9 "Then fishing videos." Dad grins at the fish
S(1.95, cam => { const A = auditorium({ curtainsOpen: 0, stageLight: .3 }), dad = puppet(A.sc, dadDraw, 1.75, DADPOS[0], .25, DADPOS[2]); 
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, A.phone.position.toArray()), aper: 1.2,
    u(t) { const P = A.phone.position.toArray(); cm(cam, t, 1.95, [P[0] - .3, P[1] + .62, P[2] + .5], [P[0] - .1, P[1] + .45, P[2] + .32], P, P, 44, 38); dad.mesh.visible = false; drawScreen(A.scr, 'fish', 3, 1, t); A.scrT.needsUpdate = true; A.pglow.color.setHex(0x5fd0ff); A.pglow.intensity = 3; dad.draw({ face: { eyes: 'happy', mouth: 'grin', look: [0, 1] } }); } }; });
// 10 "Two percent." alarm light sweeps, hero sweating
S(1.55, cam => { const W = circuit(), h = makeBattery(W.sc); W.fl.material.emissiveIntensity = .4;
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: .9,
    u(t, k, gt) { cm(cam, t, 1.55, [2.2, 1.4, 4.0], [1.4, 1.6, 3.6], HERO_AT, HERO_AT, 44); h.look(cam); h.level(.02, true, t); W.alarm.intensity = 220; W.alarm.target.position.set(Math.cos(t * 7) * 5, 0, Math.sin(t * 7) * 5 - 1); h.face({ eyes: 'wide', brow: 'worry', open: talk(gt), sweat: true, look: [Math.sin(t * 8), 0] }); } }; });
// 11 Mom: "The school play is starting!" curtains open, crane over the seats
S(2.75, cam => { const A = auditorium({ curtainsOpen: 0, stageLight: 0 }), dad = puppet(A.sc, dadDraw, 1.75, DADPOS[0], .25, DADPOS[2]), mom = puppet(A.sc, momDraw, 1.7, MOMPOS[0], .25, MOMPOS[2]);
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, MHEAD), aper: .8,
    u(t, k, gt) { cm(cam, t, 2.75, [-1.6, 1.9, 1.3], [-1.0, 1.75, 1.9], [.45, 1.45, 4], [.45, 1.5, 4], 46, 42); dad.face(cam); mom.face(cam);
      const o = Ez(Math.min(1, t / 2)); A.curtL.position.x = -5 + (1 - o) * 2.9; A.curtR.position.x = 5 - (1 - o) * 2.9; A.spot.intensity = 160 * o; A.beam.material.opacity = .07 * o; A.wash.intensity = 14 * o;
      mom.draw({ face: { eyes: 'happy', mouth: talk(gt) > .25 ? 'grin' : 'smile', look: [1, 0], brow: 'up' }, arms: { L: [.3, .1], R: [1.5, 1.2 + Math.sin(t * 9) * .2] } }); dad.draw({ face: { eyes: 'normal', mouth: 'smile', look: [0, 1] } }); drawScreen(A.scr, 'fish', 2, 1, t); A.scrT.needsUpdate = true; } }; });
// 12 "Dad didn't even look up." profile, Mom exasperated, Dad in focus
S(1.95, cam => { const A = auditorium({ curtainsOpen: 1, stageLight: 1 }), dad = puppet(A.sc, dadDraw, 1.75, DADPOS[0], .25, DADPOS[2]), mom = puppet(A.sc, momDraw, 1.7, MOMPOS[0], .25, MOMPOS[2]);
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, HEAD), aper: 1.2,
    u(t) { cm(cam, t, 1.95, [DADPOS[0] + 1.9, 1.55, DADPOS[2] - 1.2], [DADPOS[0] + 1.5, 1.6, DADPOS[2] - 1.0], HEAD, [DADPOS[0] - .4, 1.55, DADPOS[2]], 40); dad.face(cam); mom.face(cam);
      dad.draw({ face: { eyes: 'normal', mouth: 'smile', look: [0, 1] } }); mom.draw({ face: { eyes: 'normal', brow: 'angry', mouth: 'frown', look: [1, 0] }, arms: { L: [.3, .1], R: [2.0, 2.6] } }); drawScreen(A.scr, 'fish', 1, 1, t); A.scrT.needsUpdate = true; } }; });
// 13 "One percent." everything red, heartbeat zoom
S(1.55, cam => { const W = circuit(), h = makeBattery(W.sc); W.fl.material.emissiveIntensity = .25; W.rim.color.setHex(0xff3030);
  return { scene: W.sc, grade: { lift: [.05, 0, 0], gain: [1.1, .92, .92], sat: 1.2, con: 1.15, vig: .6 }, focus: () => dist(cam, HERO_AT), aper: .9,
    u(t, k, gt) { const beat = Math.max(0, Math.sin(t * 9)) ** 8; cm(cam, t, 1.55, [0, 2.0, 4.0], [0, 2.0, 3.6], HERO_AT, HERO_AT, 40 - beat * 3); h.look(cam); h.level(.01, true, t); W.alarm.intensity = 260; W.alarm.target.position.set(Math.cos(t * 8) * 5, 0, Math.sin(t * 8) * 5);
      h.face({ eyes: 'wide', brow: 'worry', open: talk(gt), sweat: true }); } }; });
// 14 "So I did the only thing I could." calm, slow push, lights low
S(2.4, cam => { const W = circuit(), h = makeBattery(W.sc); W.fl.material.emissiveIntensity = .2;
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: 1.0,
    u(t, k, gt) { cm(cam, t, 2.4, [-.8, 2.1, 5.4], [-.3, 2.1, 3.8], HERO_AT, HERO_AT, 40, 36, x => x); h.look(cam); h.level(.01, false); h.face({ eyes: 'normal', brow: 'angry', open: talk(gt), look: [.3, -.2] }); } }; });
// 15 "I died." eyes close, fill drains, lights out to black
S(1.35, cam => { const W = circuit(), h = makeBattery(W.sc); W.fl.material.emissiveIntensity = .2;
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: 1.0,
    u(t, k, gt) { cm(cam, t, 1.35, [-.3, 2.1, 3.8], [-.25, 2.1, 3.6], HERO_AT, HERO_AT, 36); h.look(cam); const d = Math.max(0, 1 - t / .5); h.level(.01 * d, false); h.face({ eyes: t > .25 ? 'closed' : 'normal', mouth: 'smile', open: t < .3 ? talk(gt) : 0 });
      const off = t > .55; W.fl.material.emissiveIntensity = off ? 0 : .2; W.rim.intensity = off ? 0 : 18 * d; W.sc.children.forEach(o => { if (o.isLight && off) o.intensity = 0; }); } }; });
// 16 "Dad finally looked up," warm stage light on his face, phone dark
S(1.3, cam => { const A = auditorium({ curtainsOpen: 1, stageLight: 1, phoneGlow: 0 }), dad = puppet(A.sc, dadDraw, 1.75, DADPOS[0], .25, DADPOS[2]); drawScreen(A.scr, 'off', 0); A.scrT.needsUpdate = true;
  const warm = new T.PointLight(0xffb070, 5, 6, 1.5); warm.position.set(DADPOS[0], 2.4, DADPOS[2] - 2); A.sc.add(warm);
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, HEAD), aper: 1.2,
    u(t) { cm(cam, t, 1.3, [DADPOS[0] - .25, 1.6, DADPOS[2] - 1.0], [DADPOS[0] - .2, 1.6, DADPOS[2] - .85], HEAD, HEAD, 46); dad.face(cam);
      dad.draw({ face: { eyes: t > .35 ? 'wide' : 'normal', brow: t > .35 ? 'up' : undefined, mouth: t > .5 ? 'o' : 'smile', look: [0, t > .35 ? -1 : 1] } }); } }; });
// 17 "...and saw my sister on stage, forgetting her lines." over Dad's shoulder (blurred) to the spotlight
S(3.1, cam => { const A = auditorium({ curtainsOpen: 1, stageLight: 1, phoneGlow: 0 }), dad = puppet(A.sc, p => backOf(DADC), 1.75, DADPOS[0], .25, DADPOS[2]), sis = puppet(A.sc, sisterDraw, 1.6, 0, 1.1, -8.2); drawScreen(A.scr, 'off', 0); A.scrT.needsUpdate = true;
  dad.mesh.material.emissiveIntensity = .15;
  return { scene: A.sc, grade: AUD_GRADE, focus: (t) => dist(cam, [0, 2.0, -8.2]), aper: 1.1,
    u(t) { cm(cam, t, 3.1, [DADPOS[0] + 1.0, 1.85, DADPOS[2] + 1.2], [DADPOS[0] + .8, 1.85, DADPOS[2] + .8], [0, 2.1, -8.2], [0, 2.2, -8.2], 30, 13); dad.face(cam); sis.face(cam);
      dad.draw({ b: 1 }); sis.draw({ face: { eyes: 'wide', brow: 'worry', mouth: 'wobble' === 'x' ? 'o' : 'o', look: [Math.sin(t * 5) > 0 ? .8 : -.8, 0] }, arms: { L: [.25, .1], R: [.25, .1] } }); } }; });
// 18 "He cheered louder than anyone." low from the stage: Dad up, arms high; Sister beams
S(2.4, cam => { const A = auditorium({ curtainsOpen: 1, stageLight: 1, phoneGlow: 0 }), dad = puppet(A.sc, dadDraw, 1.85, DADPOS[0], .25, DADPOS[2]), mom = puppet(A.sc, momDraw, 1.7, MOMPOS[0], .25, MOMPOS[2]), sis = puppet(A.sc, sisterDraw, 1.6, -.6, 1.1, -7.0);
  const warm = new T.PointLight(0xffb070, 7, 8, 1.4); warm.position.set(DADPOS[0], 3, DADPOS[2] - 2); A.sc.add(warm);
  return { scene: A.sc, grade: AUD_GRADE, focus: () => dist(cam, [DADPOS[0], 2.1, DADPOS[2]]), aper: .9,
    u(t) { cm(cam, t, 2.4, [-.4, 1.5, 1.2], [.0, 1.6, 1.7], [DADPOS[0], 1.8, DADPOS[2]], [DADPOS[0], 2.0, DADPOS[2]], 48, 44); dad.face(cam); mom.face(cam); sis.face(cam);
      const up = Ez(Math.min(1, t / .3)); dad.mesh.position.y = .25 + up * .55; const w = Math.sin(t * 14) * .15;
      dad.draw({ face: { eyes: 'happy', mouth: 'grin', brow: 'up' }, arms: { L: [2.7 + w, 3.0], R: [2.7 - w, 3.0] } }); mom.draw({ face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [1.9, 2.8], R: [1.9, 2.8] } }); sis.draw({ face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [2.5, 3.0], R: [.3, .1] } }); } }; });
// NEW "...and she remembered every line." the spotlight widens, Sister opens her arms and performs, crane up over the audience
S(2.3, cam => { const A = auditorium({ curtainsOpen: 1, stageLight: 1, phoneGlow: 0 }), sis = puppet(A.sc, sisterDraw, 1.6, 0, 1.1, -8.2);
  return { scene: A.sc, grade: Object.assign({}, AUD_GRADE, { exp: 1.15 }), focus: () => dist(cam, [0, 2.3, -8.2]), aper: .8,
    u(t) { cm(cam, t, 2.3, [.4, 1.9, -3.2], [0, 2.5, -4.9], [0, 2.2, -8.2], [0, 2.3, -8.2], 36, 44); sis.face(cam); const o = Ez(Math.min(1, t / .6)); A.spot.intensity = 160 + 40 * o; A.beam.material.opacity = .07 + .03 * o; A.spot.angle = .28 + .1 * o;
      const w = Math.sin(t * 6) * .2; sis.draw({ face: { eyes: t > .3 ? 'happy' : 'wide', mouth: t > .3 ? (Math.floor(t * 6) % 2 ? 'grin' : 'o') : 'o', brow: 'up' }, arms: t > .3 ? { L: [2.2 + w, 2.6], R: [2.2 - w, 2.6] } : { L: [.25, .1], R: [.25, .1] } }); } }; });
// 19 "Best dead battery ever." dark board, hero asleep and happy
S(2.05, cam => { const W = circuit(), h = makeBattery(W.sc); W.fl.material.emissiveIntensity = .12; W.rim.intensity = 4;
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: .9,
    u(t, k, gt) { cm(cam, t, 2.05, [.3, 2.0, 3.6], [1.2, 2.6, 6.0], HERO_AT, HERO_AT, 38, 42); h.look(cam); h.level(0, false); h.face({ eyes: 'closed', mouth: 'smile', open: talk(gt) * .6 }); } }; });
// 20 "Comment what I should wake up as next!" one eye opens, wink, 1% flickers back (loops to the hook)
S(3.0, cam => { const W = circuit(), h = makeBattery(W.sc); W.fl.material.emissiveIntensity = .5;
  return { scene: W.sc, grade: PCB_GRADE, focus: () => dist(cam, HERO_AT), aper: .7,
    u(t, k, gt) { cm(cam, t, 3.0, [1.0, 2.3, 5.6], [1.4, 2.4, 7.0], HERO_AT, HERO_AT, 38, 40); h.look(cam); h.level(t > 1.8 ? .04 : 0, true, t); h.face({ eyes: t < 1.0 ? 'wink' : 'happy', mouth: 'grin', open: talk(gt) }); } }; });
