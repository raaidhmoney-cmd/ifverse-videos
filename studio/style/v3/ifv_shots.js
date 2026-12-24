// IFVERSE style frames v3: real 3D worlds + flat 2D characters standing IN the world (cast shadows).
const K = KAZ, T = K.THREE;
K.config({ hud: false });
const INK = '#1b1b24';

// ---------- 2D character painter (canvas) ----------
function cv(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function fs(g, fill, lw = 14) { g.fillStyle = fill; g.fill(); g.lineWidth = lw; g.strokeStyle = INK; g.lineJoin = 'round'; g.stroke(); }
function limb(g, pts, col, w) {
  g.lineCap = 'round'; g.lineJoin = 'round';
  g.beginPath(); g.moveTo(...pts[0]); for (const p of pts.slice(1)) g.lineTo(...p);
  g.strokeStyle = INK; g.lineWidth = w + 16; g.stroke(); g.strokeStyle = col; g.lineWidth = w; g.stroke();
}
function armPts(sx, sy, side, a1, a2, l1 = 150, l2 = 140) {
  const e = [sx + side * Math.sin(a1) * l1, sy + Math.cos(a1) * l1];
  const h = [e[0] + side * Math.sin(a2) * l2, e[1] + Math.cos(a2) * l2];
  return [[sx, sy], e, h];
}
function face(g, x, y, r, f = {}) {
  const lk = f.look || [0, 0], wide = f.eyes === 'wide';
  for (const s of [-1, 1]) {
    const ex = x + s * r * .36, ey = y - r * .02;
    if (f.eyes === 'happy') { g.beginPath(); g.arc(ex, ey + r * .06, r * .14, Math.PI * 1.1, Math.PI * 1.9); g.lineWidth = r * .07; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    else {
      if (wide) { g.beginPath(); g.ellipse(ex, ey, r * .2, r * .25, 0, 0, 7); fs(g, '#ffffff', r * .045); }
      g.beginPath(); g.ellipse(ex + lk[0] * r * .07, ey + lk[1] * r * .08, r * (wide ? .1 : .12), r * (wide ? .13 : .17), 0, 0, 7); g.fillStyle = INK; g.fill();
      g.beginPath(); g.arc(ex + lk[0] * r * .07 - r * .04, ey + lk[1] * r * .08 - r * .05, r * .04, 0, 7); g.fillStyle = '#fff'; g.fill();
    }
    if (f.brow) { const up = f.brow === 'up' ? -1 : 1; g.beginPath(); g.moveTo(ex - r * .17, ey - r * .3 + (f.brow === 'angry' ? -s * r * .06 : 0)); g.lineTo(ex + r * .17, ey - r * .3 + (f.brow === 'angry' ? s * r * .06 : 0) + (up < 0 ? -r * .05 : 0)); g.lineWidth = r * .07; g.strokeStyle = INK; g.lineCap = 'round'; g.stroke(); }
    g.beginPath(); g.ellipse(x + s * r * .6, y + r * .32, r * .15, r * .09, 0, 0, 7); g.fillStyle = 'rgba(255,120,140,.45)'; g.fill();
  }
  const my = y + r * .42; g.lineWidth = r * .06; g.strokeStyle = INK;
  if (f.mouth === 'grin' || f.mouth === 'fang') {
    g.beginPath(); g.moveTo(x - r * .34, my - r * .04); g.quadraticCurveTo(x, my + r * .5, x + r * .34, my - r * .04); g.closePath(); fs(g, '#8a2232', r * .055);
    g.save(); g.clip(); g.beginPath(); g.ellipse(x, my + r * .32, r * .2, r * .12, 0, 0, 7); g.fillStyle = '#ff7a8a'; g.fill(); g.restore();
    if (f.mouth === 'fang') for (const s of [-1, 1]) { g.beginPath(); g.moveTo(x + s * r * .2, my - r * .02); g.lineTo(x + s * r * .13, my + r * .16); g.lineTo(x + s * r * .07, my - r * .01); fs(g, '#fff', r * .03); }
    else { g.beginPath(); g.rect(x - r * .26, my - r * .03, r * .52, r * .08); g.fillStyle = '#fff'; g.fill(); }
  } else if (f.mouth === 'o') { g.beginPath(); g.ellipse(x, my + r * .06, r * .12, r * .16, 0, 0, 7); fs(g, '#8a2232', r * .05); }
  else { g.beginPath(); g.arc(x, my - r * .1, r * .2, Math.PI * .15, Math.PI * .85); g.lineCap = 'round'; g.stroke(); }
}
function hair(g, x, y, r, style, col) {
  g.beginPath();
  if (style === 'boy') {
    g.moveTo(x - r * .98, y - r * .05);
    const tufts = [[-.85, -.75], [-.55, -1.12], [-.15, -1.22], [.25, -1.18], [.62, -1.02], [.92, -.62]];
    let px = -.98, py = -.05;
    for (const [tx, ty] of tufts) { g.quadraticCurveTo(x + (px + tx) / 2 * r - r * .12, y + (py + ty) / 2 * r - r * .25, x + tx * r, y + ty * r); px = tx; py = ty; }
    g.quadraticCurveTo(x + r * 1.05, y - r * .35, x + r * .98, y - r * .02);
    g.quadraticCurveTo(x + r * .7, y - r * .55, x + r * .15, y - r * .5); g.quadraticCurveTo(x - r * .3, y - r * .32, x - r * .5, y - r * .58);
    g.quadraticCurveTo(x - r * .75, y - r * .3, x - r * .98, y - r * .05);
  } else if (style === 'mom') {
    g.moveTo(x - r * 1.12, y + r * .85); g.quadraticCurveTo(x - r * 1.35, y - r * 1.2, x, y - r * 1.12); g.quadraticCurveTo(x + r * 1.35, y - r * 1.2, x + r * 1.12, y + r * .85);
    g.quadraticCurveTo(x + r * .95, y - r * .1, x + r * .5, y - r * .55); g.quadraticCurveTo(x, y - r * .35, x - r * .55, y - r * .55); g.quadraticCurveTo(x - r * .95, y - r * .1, x - r * 1.12, y + r * .85);
  } else if (style === 'slick') {
    g.moveTo(x - r * .99, y - r * .02); g.quadraticCurveTo(x - r * 1.05, y - r * 1.1, x, y - r * 1.08); g.quadraticCurveTo(x + r * 1.05, y - r * 1.1, x + r * .99, y - r * .02);
    g.quadraticCurveTo(x + r * .7, y - r * .5, x + r * .12, y - r * .55); g.lineTo(x, y - r * .25); g.lineTo(x - r * .12, y - r * .55); g.quadraticCurveTo(x - r * .7, y - r * .5, x - r * .99, y - r * .02);
  }
  g.closePath(); fs(g, col, r * .065);
}
/** Kid/adult in the IFVERSE look. Canvas 700x1300, feet at the bottom. */
function person(o) {
  const c = cv(700, 1360), g = c.getContext('2d'), X = 350, OY = 60; g.translate(0, OY);
  const shirt = o.shirt || '#7fb6e8', pants = o.pants || '#f3ece0', skin = o.skin || '#fbf8f2';
  if (o.cape) { g.beginPath(); g.moveTo(X - 150, 470); g.lineTo(X - 330, 1060 + (o.capeLift || 0)); g.quadraticCurveTo(X, 1010, X + 330, 1060 - (o.capeLift || 0)); g.lineTo(X + 150, 470); g.closePath(); fs(g, '#7a1020', 14);
    g.beginPath(); g.moveTo(X - 170, 470); g.lineTo(X - 290, 330); g.lineTo(X - 120, 440); g.moveTo(X + 170, 470); g.lineTo(X + 290, 330); g.lineTo(X + 120, 440); fs(g, '#2a0a12', 12); }
  const leg = o.legs || [0, 0];
  for (const s of [-1, 1]) { const lx = X + s * 55, a = s < 0 ? leg[0] : leg[1];
    const fx = lx + s * 40 + Math.sin(a) * 300, fy = 1215 - (1 - Math.cos(a)) * 300;
    limb(g, [[lx, 860], [lx + s * 18 + Math.sin(a) * 160, 1040 - (1 - Math.cos(a)) * 160], [fx, fy]], pants, 58);
    g.beginPath(); g.ellipse(fx + s * 28, fy + 30, 62, 34, 0, 0, 7); fs(g, o.shoe || '#2b2b36', 12); }
  const arm = o.arms || { L: [.35, .1], R: [.35, .1] };
  const drawArm = (s, a) => { const p = armPts(X + s * 125, 530, s, a[0], a[1]); limb(g, p, shirt, 46); g.beginPath(); g.arc(p[2][0], p[2][1], 30, 0, 7); fs(g, skin, 12); };
  if (o.armsBehind) { drawArm(-1, arm.L); drawArm(1, arm.R); }
  g.beginPath(); g.roundRect(X - 150, 470, 300, 420, [90, 90, 40, 40]); fs(g, shirt, 15);
  if (o.collar) { g.beginPath(); g.moveTo(X - 70, 475); g.lineTo(X, 600); g.lineTo(X + 70, 475); fs(g, o.collar, 10); }
  if (o.pocket) { g.beginPath(); g.roundRect(X - 85, 700, 170, 90, 24); g.lineWidth = 9; g.strokeStyle = 'rgba(27,27,36,.55)'; g.stroke(); }
  if (o.belt) { g.fillStyle = INK; g.fillRect(X - 147, 820, 294, 34); }
  if (!o.armsBehind) { drawArm(-1, arm.L); drawArm(1, arm.R); }
  const r = 225, hx = X + (o.tilt || 0) * 40, hy = 265;
  if (o.hair === 'mom') hair(g, hx, hy, r, 'mom', o.hairCol);
  g.beginPath(); g.arc(hx, hy, r, 0, 7); fs(g, skin, 15);
  g.save(); g.beginPath(); g.arc(hx, hy, r - 8, 0, 7); g.clip(); g.beginPath(); g.ellipse(hx + r * .35, hy + r * .55, r * .9, r * .7, 0, 0, 7); g.fillStyle = 'rgba(120,110,150,.10)'; g.fill(); g.restore();
  if (o.hair && o.hair !== 'mom') hair(g, hx, hy, r, o.hair, o.hairCol);
  if (o.hair === 'mom') { g.beginPath(); g.moveTo(hx - r * .9, hy - r * .3); g.quadraticCurveTo(hx - r * .2, hy - r * 1.05, hx + r * .85, hy - r * .35); g.quadraticCurveTo(hx + r * .3, hy - r * .75, hx - r * .9, hy - r * .3); fs(g, o.hairCol, r * .05); }
  face(g, hx, hy + 10, r, o.face || {});
  return c;
}
function giraffe() {
  const c = cv(1800, 1600), g = c.getContext('2d'), Y = '#f2c14e', S = '#b8642a';
  const spots = (clip) => { g.save(); clip(); g.clip(); const r = K.rng(9); for (let i = 0; i < 70; i++) { const x = r() * 1800, y = r() * 1600, s = 30 + r() * 45; g.beginPath(); for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283 + r() * .4, rr = s * (.75 + r() * .4); g[k ? 'lineTo' : 'moveTo'](x + Math.cos(a) * rr, y + Math.sin(a) * rr * .85); } g.closePath(); g.fillStyle = S; g.fill(); } g.restore(); };
  // legs
  for (const [x, a] of [[420, -.05], [560, .08], [880, -.08], [1020, .05]]) { limb(g, [[x, 1050], [x + a * 300, 1330], [x + a * 420, 1540]], Y, 62); g.beginPath(); g.ellipse(x + a * 420, 1555, 46, 30, 0, 0, 7); fs(g, '#4a2a18', 12); }
  // body + neck (neck runs up, bends under the ceiling, head ducks down toward camera)
  const bodyP = () => { g.beginPath(); g.ellipse(720, 960, 430, 230, -.05, 0, 7); };
  const neckP = () => { g.beginPath(); g.moveTo(980, 900); g.bezierCurveTo(1080, 500, 1120, 120, 1260, 70); g.lineTo(1430, 70); g.bezierCurveTo(1300, 160, 1230, 520, 1180, 940); g.closePath(); };
  neckP(); fs(g, Y, 16); spots(neckP); neckP(); g.lineWidth = 16; g.strokeStyle = INK; g.stroke();
  bodyP(); fs(g, Y, 16); spots(bodyP); bodyP(); g.lineWidth = 16; g.strokeStyle = INK; g.stroke();
  // our hero's blue hoodie, stretched to bursting
  g.beginPath(); g.moveTo(820, 760); g.quadraticCurveTo(1010, 720, 1120, 840); g.lineTo(1100, 1120); g.quadraticCurveTo(960, 1180, 800, 1140); g.closePath(); fs(g, '#7fb6e8', 14);
  g.beginPath(); g.moveTo(860, 1000); g.lineTo(890, 1060); g.moveTo(1040, 980); g.lineTo(1010, 1050); g.lineWidth = 8; g.strokeStyle = INK; g.stroke();
  // tail
  g.beginPath(); g.moveTo(300, 900); g.quadraticCurveTo(220, 1000, 250, 1120); g.lineWidth = 16; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.ellipse(250, 1150, 26, 44, 0, 0, 7); fs(g, '#4a2a18', 10);
  // head hanging down from the ceiling bend
  const hx = 1450, hy = 300;
  for (const s of [-1, 1]) { g.beginPath(); g.moveTo(hx + s * 70, hy - 150); g.lineTo(hx + s * 90, hy - 250); g.lineWidth = 26; g.strokeStyle = INK; g.stroke(); g.lineWidth = 16; g.strokeStyle = Y; g.stroke(); g.beginPath(); g.arc(hx + s * 92, hy - 262, 30, 0, 7); fs(g, '#7a4422', 12);
    g.beginPath(); g.ellipse(hx + s * 175, hy - 110, 70, 30, s * .5, 0, 7); fs(g, Y, 12); }
  g.beginPath(); g.ellipse(hx, hy, 195, 210, 0, 0, 7); fs(g, Y, 16);
  g.beginPath(); g.ellipse(hx, hy + 120, 130, 95, 0, 0, 7); fs(g, '#f6dc9a', 12);
  for (const s of [-1, 1]) { g.beginPath(); g.ellipse(hx + s * 40, hy + 120, 12, 9, 0, 0, 7); g.fillStyle = INK; g.fill(); }
  hair(g, hx, hy - 30, 150, 'boy', '#5a3420');
  face(g, hx, hy - 25, 150, { eyes: 'wide', brow: 'up', mouth: 'grin', look: [-.6, .3] });
  return c;
}
// billboard standing in the world: bottom-centre at (x,y,z), height h
function stand(sc, canvas, h, x, y, z, cam, { yaw = 0, shadow = true, lit = .5 } = {}) {
  const tx = new T.CanvasTexture(canvas); tx.colorSpace = T.SRGBColorSpace; tx.anisotropy = 8;
  const w = h * canvas.width / canvas.height, geo = new T.PlaneGeometry(w, h); geo.translate(0, h / 2, 0);
  const m = new T.MeshStandardMaterial({ map: tx, alphaTest: .5, side: T.DoubleSide, roughness: 1, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: lit });
  const p = new T.Mesh(geo, m); p.position.set(x, y, z); p.castShadow = shadow; p.receiveShadow = false;
  p.customDepthMaterial = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking, map: tx, alphaTest: .5 });
  p.lookAt(cam.position.x, y, cam.position.z); p.rotateY(yaw); sc.add(p); return p;
}
function lamp(sc, x, z, dir = 1) {
  sc.add(K.cyl(.08, .11, 5, 0x262838, x, 2.5, z));
  sc.add(K.box(.9, .2, .45, 0xfff1c4, x - dir * .4, 5.05, z, { emissive: 0xffd08a, emissiveIntensity: 3 }));
  const l = new T.PointLight(0xffb868, 14, 12, 1.5); l.position.set(x - dir * .5, 4.6, z); sc.add(l);
}
function street(sc, { walls, roofs, windowsLit = 1.4, n = 7, gap = 10, seed = 1, grass }) {
  ground(sc, { grass });
  for (let i = 0; i < n; i++) for (const side of [-1, 1]) {
    const z = -3 - i * gap, x = side * 9.6;
    sc.add(house2(x, z, { wall: walls[(i * 2 + (side > 0)) % walls.length], roof: roofs[(i + side + 4) % roofs.length], rot: side > 0 ? -Math.PI / 2 : Math.PI / 2, lit: windowsLit, seed: i * 2 + side }));
    sc.add(tree2(side * 6.4, z - 5, 1 + (i % 3) * .15, i * 3 + side + seed));
    sc.add(bush(side * 6.2, z + 2, .45, i + seed));
  }
}
function birds(sc, n, cx, cy, cz, seed) { const r = K.rng(seed); for (let i = 0; i < n; i++) { const b = new T.Mesh(new T.BufferGeometry().setFromPoints([new T.Vector3(-.5, .25, 0), new T.Vector3(0, 0, 0), new T.Vector3(.5, .25, 0)]), new T.MeshBasicMaterial({ color: 0x2a1e3a, side: T.DoubleSide, fog: false })); b.geometry.setIndex([0, 1, 1, 1, 2, 1]); const l = new T.Line(b.geometry, new T.LineBasicMaterial({ color: 0x2a1e3a, fog: false })); l.position.set(cx + (r() - .5) * 14, cy + r() * 5, cz + r() * 4); l.scale.setScalar(.6 + r() * .8); sc.add(l); } }


// ---------- v4 quality kit: textures, smooth trees, detailed houses ----------
function noiseTex(w, h, base, specks, rep, { lines = 0, seed = 1 } = {}) {
  const c = cv(w, h), g = c.getContext('2d'); g.fillStyle = base; g.fillRect(0, 0, w, h); const r = K.rng(seed);
  for (let i = 0; i < w * h / 18; i++) { const [col, a] = specks[i % specks.length]; g.globalAlpha = a * r(); g.fillStyle = col; const s = 1 + r() * 3; g.fillRect(r() * w, r() * h, s, s); }
  g.globalAlpha = 1; for (let i = 0; i < lines; i++) { g.strokeStyle = 'rgba(0,0,0,.08)'; g.lineWidth = 1 + r() * 2; g.beginPath(); const y = r() * h; g.moveTo(0, y); g.bezierCurveTo(w * .3, y + (r() - .5) * 40, w * .6, y + (r() - .5) * 40, w, y); g.stroke(); }
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...rep); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t;
}
const smat = (c, o = {}) => new T.MeshStandardMaterial(Object.assign({ color: c, roughness: .85, metalness: 0 }, o));
function sm(geo, m, x = 0, y = 0, z = 0) { const o = new T.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; }
function lumpy(r, seed, amp = .12) { const g = new T.IcosahedronGeometry(r, 4), p = g.attributes.position, rr = K.rng(seed), v = new T.Vector3(); const ph = [rr() * 9, rr() * 9, rr() * 9];
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const n = Math.sin(v.x * 3.1 + ph[0]) * Math.sin(v.y * 2.7 + ph[1]) * Math.sin(v.z * 3.3 + ph[2]); v.multiplyScalar(1 + n * amp); p.setXYZ(i, v.x, v.y, v.z); } g.computeVertexNormals(); return g; }
function tree2(x, z, s = 1, seed = 1, cols = [0x3f8f3a, 0x55a845, 0x6cbf52]) {
  const g = new T.Group(), r = K.rng(seed);
  const tr = sm(new T.CylinderGeometry(.13 * s, .22 * s, 1.9 * s, 14), smat(0x6b4a2f), 0, .95 * s, 0); g.add(tr);
  for (let i = 0; i < 5; i++) { const rr = (.55 + r() * .4) * s; g.add(sm(lumpy(rr, seed * 7 + i), smat(cols[i % 3], { roughness: .9 }), (r() - .5) * 1.1 * s, (2 + r() * 1.1) * s, (r() - .5) * 1.1 * s)); }
  g.position.set(x, 0, z); return g;
}
function bush(x, z, s = .5, seed = 1) { return sm(lumpy(s, seed, .18), smat([0x3f8f3a, 0x4f9e40][seed % 2]), x, s * .6, z); }
const SIDING = {}, ROOFT = {};
function sidingTex(hex) { if (SIDING[hex]) return SIDING[hex]; const c = cv(256, 256), g = c.getContext('2d'); g.fillStyle = '#' + hex.toString(16).padStart(6, '0'); g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 16) { g.fillStyle = 'rgba(0,0,0,.10)'; g.fillRect(0, y + 13, 256, 3); g.fillStyle = 'rgba(255,255,255,.08)'; g.fillRect(0, y, 256, 2); }
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(2, 1.5); t.colorSpace = T.SRGBColorSpace; return SIDING[hex] = t; }
function roofTex(hex) { if (ROOFT[hex]) return ROOFT[hex]; const c = cv(256, 256), g = c.getContext('2d'); g.fillStyle = '#' + hex.toString(16).padStart(6, '0'); g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 21) for (let x = (y / 21 % 2) * 16; x < 256; x += 32) { g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x, y + 18, 30, 3); g.fillRect(x + 29, y, 3, 21); g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(x + 2, y + 2, 26, 6); }
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(3, 3); t.colorSpace = T.SRGBColorSpace; return ROOFT[hex] = t; }
function house2(x, z, { wall = 0xe9dcc0, roof = 0x4a4a5a, trim = 0xffffff, door = 0x2f5e86, rot = 0, lit = 1.2, seed = 1 } = {}) {
  const g = new T.Group(), W = 6.4, D = 5.2, H = 3.2;
  g.add(sm(new T.BoxGeometry(W, H, D), smat(0xffffff, { map: sidingTex(wall) }), 0, H / 2, 0));
  const shape = new T.Shape(); shape.moveTo(-W / 2 - .35, 0); shape.lineTo(0, 2.3); shape.lineTo(W / 2 + .35, 0); shape.lineTo(-W / 2 - .35, 0);
  const rg = new T.ExtrudeGeometry(shape, { depth: D + .7, bevelEnabled: false }); rg.translate(0, 0, -(D + .7) / 2);
  g.add(sm(rg, smat(0xffffff, { map: roofTex(roof), roughness: .95 }), 0, H, 0));
  g.add(sm(new T.BoxGeometry(.7, 1.6, .7), smat(0x9a5a44), W * .25, H + 1.7, -.6));
  const wm = smat(0xffd890, { emissive: 0xffb84a, emissiveIntensity: lit, roughness: .3 }), tm = smat(trim);
  for (const wx of [-1.9, 1.9]) { g.add(sm(new T.BoxGeometry(1.25, 1.05, .08), wm, wx, 1.85, D / 2 + .02)); for (const [w, h, dx, dy] of [[1.45, .12, 0, .58], [1.55, .14, 0, -.6], [.12, 1.2, -.68, 0], [.12, 1.2, .68, 0], [.07, 1.05, 0, 0]]) g.add(sm(new T.BoxGeometry(w, h, .14), tm, wx + dx, 1.85 + dy, D / 2 + .05));
    for (const s of [-1, 1]) g.add(sm(new T.BoxGeometry(.35, 1.15, .06), smat(roof), wx + s * .92, 1.85, D / 2 + .04)); }
  g.add(sm(new T.BoxGeometry(.95, 1.95, .1), smat(door), 0, 1.0, D / 2 + .04)); g.add(sm(new T.SphereGeometry(.05, 12, 8), smat(0xd8b040, { metalness: .8, roughness: .3 }), .3, 1, D / 2 + .12));
  g.add(sm(new T.BoxGeometry(1.25, .1, .12), tm, 0, 2.02, D / 2 + .06));
  g.add(sm(new T.BoxGeometry(2.4, .18, 1.2), smat(0xc9bfae), 0, .09, D / 2 + .6));
  const pl = new T.PointLight(0xffb060, 3.5 * lit, 6, 1.6); pl.position.set(0, 2, D / 2 + 1.2); g.add(pl);
  g.add(bush(-2.6, D / 2 + .6, .55, seed)); g.add(bush(2.6, D / 2 + .6, .5, seed + 1));
  g.position.set(x, 0, z); g.rotation.y = rot; return g;
}
function ground(sc, { grass = '#5a9e3a', asphalt = true, len = 240 } = {}) {
  const gt = noiseTex(512, 512, grass, [['#3f7f2a', .9], ['#7fc05a', .7], ['#4f8f30', .8]], [60, 60], { seed: 3 });
  const gp = new T.Mesh(new T.PlaneGeometry(400, 400), smat(0xffffff, { map: gt, roughness: 1 })); gp.rotation.x = -Math.PI / 2; gp.position.y = .004; gp.receiveShadow = true; sc.add(gp);
  if (!asphalt) return;
  const at = noiseTex(512, 512, '#4a4a54', [['#2e2e36', .9], ['#6a6a76', .6], ['#3a3a44', .8]], [2, len / 7], { lines: 6, seed: 5 });
  const rd = new T.Mesh(new T.PlaneGeometry(7, len), smat(0xffffff, { map: at, roughness: .9 })); rd.rotation.x = -Math.PI / 2; rd.position.set(0, .02, -len / 2 + 20); rd.receiveShadow = true; sc.add(rd);
  for (let z = 15; z > -len + 20; z -= 4) { const ln = new T.Mesh(new T.PlaneGeometry(.16, 2), smat(0xf3ecd8)); ln.rotation.x = -Math.PI / 2; ln.position.set(0, .03, z); ln.receiveShadow = true; sc.add(ln); }
  const st = noiseTex(256, 256, '#cfc7b8', [['#a89f90', .6], ['#e8e0d0', .5]], [1, len / 2], { seed: 8 });
  for (const s of [-1, 1]) { const sw = sm(new T.BoxGeometry(2.2, .16, len), smat(0xffffff, { map: st })); sw.position.set(s * 4.6, .08, -len / 2 + 20); sc.add(sw); sc.add(sm(new T.BoxGeometry(.18, .2, len), smat(0xe6dfd0), s * 3.55, .1, -len / 2 + 20)); }
}

// ---------- 1. GIANT: golden dusk suburb, worm's-eye ----------
K.shot({ dur: 1, hud: false, vignette: false, setup(K) {
  const sc = K.outdoor({ skyTop: '#33306e', skyBottom: '#ffab61', fog: 0xf0a070, fogNear: 30, fogFar: 140, grass: 0x5f9e3e, sunPos: [-10, 9, -30], range: 40 });
  street(sc, { walls: [0xf0d9b5, 0xc9d6ea, 0xe8c4b8, 0xd8e3c6, 0xe6d0ef], roofs: [0x5b3a6e, 0x2f4f7a, 0x7a3a3a, 0x355a46], windowsLit: 1.2 });
  for (let i = 0; i < 4; i++) lamp(sc, 4.2, -6 - i * 13, 1);
  for (let i = 0; i < 6; i++) { const cl = sm(lumpy(3 + i % 3, 60 + i, .2), smat(0xffc8b0, { emissive: 0xff9a7a, emissiveIntensity: .35, roughness: 1 }), -30 + i * 12, 30 + (i % 3) * 5, -90 - (i % 2) * 20); cl.scale.y = .45; sc.add(cl); }
  const sun = new T.Sprite(new T.SpriteMaterial({ color: 0xfff0c0, fog: false })); const sv = cv(256, 256), sg = sv.getContext('2d'); const gr = sg.createRadialGradient(128, 128, 20, 128, 128, 128); gr.addColorStop(0, 'rgba(255,250,220,1)'); gr.addColorStop(.25, 'rgba(255,230,160,.95)'); gr.addColorStop(1, 'rgba(255,170,90,0)'); sg.fillStyle = gr; sg.fillRect(0, 0, 256, 256);
  sun.material.map = new T.CanvasTexture(sv); sun.material.transparent = true; sun.scale.set(60, 60, 1); sun.position.set(-30, 18, -130); sc.add(sun);
  birds(sc, 7, -6, 26, -40, 4);
  sc.add(new T.AmbientLight(0xffc8a0, .6));
  const cam = K.camera(72); cam.position.set(.6, 1.0, 3.2); cam.lookAt(-1.6, 8.2, -14);
  stand(sc, person({ hair: 'boy', hairCol: '#5a3420', pocket: 1, face: { eyes: 'wide', mouth: 'grin', brow: 'up', look: [-.3, .7] }, arms: { L: [2.6, 3.0], R: [.5, -.4] }, legs: [-.12, .12] }), 20, -3.4, 0, -16, cam, { lit: .55 });
  const car = K.car(0xd04a5a); car.position.set(2.2, 0, -9); car.rotation.y = .3; sc.add(car);
  stand(sc, person({ shirt: '#a77fd6', pants: '#3e3a5a', hair: 'mom', hairCol: '#5a3420', collar: '#f3ece0', face: { eyes: 'wide', mouth: 'o', brow: 'up', look: [.2, -1] }, arms: { L: [2.4, 2.9], R: [2.4, 2.9] } }), 1.5, .95, 0, -.2, cam, { lit: .5 });
  return { scene: sc, camera: cam, update() {} };
}});

// ---------- 2. VIDEO GAME: kart race in a toy-bright world, drone high angle ----------
K.shot({ dur: 1, hud: false, vignette: false, setup(K) {
  const sc = K.outdoor({ skyTop: '#2f8ff0', skyBottom: '#c9f0ff', fog: 0xbfe8ff, fogNear: 40, fogFar: 160, grass: 0x58c23a, sunPos: [12, 20, 10], range: 30 });
  ground(sc, { grass: '#58c23a', asphalt: false }); const r = K.rng(7), path = z => Math.sin(z * .06) * 9;
  { const P = [], I = []; let n = 0; for (let z = 22; z > -140; z -= .6, n++) { const x = path(z), a = Math.atan(Math.cos(z * .06) * .54), cx = Math.cos(a) * 4.5, cz = -Math.sin(a) * 4.5; P.push(x - cx, .08, z - cz, x + cx, .08, z + cz); if (n) { const b = (n - 1) * 2; I.push(b, b + 2, b + 1, b + 1, b + 2, b + 3); } }
    const tg = new T.BufferGeometry(); tg.setAttribute('position', new T.Float32BufferAttribute(P, 3)); tg.setIndex(I); tg.computeVertexNormals();
    const tr = new T.Mesh(tg, new T.MeshStandardMaterial({ color: 0xffffff, map: noiseTex(512, 512, '#44444f', [['#2e2e36', .9], ['#6a6a76', .6]], [3, 40], { seed: 9 }), roughness: .85, side: T.DoubleSide })); tr.receiveShadow = true; sc.add(tr); }
  for (let z = 20; z > -140; z -= 1.2) {
    const x = path(z), a = Math.atan(Math.cos(z * .06) * .54);
    for (const s of [-1, 1]) { const curb = K.box(.6, .22, 1.25, (Math.floor(-z / 1.2) % 2) ? 0xf04040 : 0xffffff, x + s * 4.75 * Math.cos(a), .11, z - s * 4.75 * Math.sin(a)); curb.rotation.y = a; sc.add(curb); }
  }
  for (let i = 0; i < 8; i++) { const sq = K.box(1.1, .02, 1.1, i % 2 ? 0x111111 : 0xffffff, path(-2) - 3.85 + i * 1.1, .14, -2); sc.add(sq); }
  for (const z of [-14, -38, -62]) { const ar = K.box(2.4, .03, 3, 0xff8a1a, path(z), .14, z, { emissive: 0xff7a00, emissiveIntensity: 1.6 }); ar.rotation.y = Math.atan(Math.cos(z * .06) * .54); sc.add(ar); }
  const gems = [0xff4fa8, 0x3fe0ff, 0xffe04a, 0x8a5cff];
  for (let i = 0; i < 14; i++) { const z = 6 - i * 7, gm = new T.Mesh(new T.OctahedronGeometry(.45), new T.MeshStandardMaterial({ color: gems[i % 4], emissive: gems[i % 4], emissiveIntensity: .9, roughness: .3, metalness: .2, flatShading: true })); gm.position.set(path(z) + (i % 3 - 1) * 2.5, 1.3, z); gm.rotation.set(.3, i, .2); gm.castShadow = true; sc.add(gm); }
  for (let i = 0; i < 9; i++) { const side = i % 2 ? 1 : -1, z = -10 - i * 14; const isl = sm(new T.CylinderGeometry(2 + r() * 2, .6, 2, 24), smat(0x8a6a44)); isl.position.set( path(z) + side * (16 + r() * 8), 8 + r() * 6, z); sc.add(isl); const top = sm(new T.CylinderGeometry(isl.geometry.parameters.radiusTop + .2, isl.geometry.parameters.radiusTop, .5, 24), smat(0x5fd04a)); top.position.set(isl.position.x, isl.position.y + 1.1, z); sc.add(top); { const tt = tree2(isl.position.x, z, .8, i); tt.position.y = isl.position.y + 1.2; sc.add(tt); } }
  for (let i = 0; i < 10; i++) { const side = i % 2 ? 1 : -1, z = 10 - i * 15; { const hm = sm(lumpy(9 + r() * 6, 40 + i, .08), smat([0x7fcf8a, 0x8fbfe8, 0xe8b0d0][i % 3], { roughness: 1 }), path(z) + side * (48 + r() * 12), -4, z - 30); hm.scale.y = 1.2; sc.add(hm); } }
  for (let i = 0; i < 12; i++) { const side = i % 2 ? 1 : -1, z = 14 - i * 9; sc.add(tree2(path(z) + side * (7 + r() * 3), z, .9 + r() * .4, 30 + i, [0x3fb04a, 0x57c84a, 0x2f9a3e])); }
  sc.add(new T.AmbientLight(0xffffff, .5));
  function kart(col) { const k = new T.Group(); k.add(K.box(1.7, .45, 2.6, col, 0, .45, 0)); k.add(K.box(1.3, .3, .9, 0x222230, 0, .82, -.2)); k.add(K.box(1.9, .1, .5, col, 0, 1.25, 1.15)); k.add(K.box(.12, .55, .12, 0x222230, -.7, .95, 1.15)); k.add(K.box(.12, .55, .12, 0x222230, .7, .95, 1.15));
    for (const [x, z] of [[-.95, -.85], [.95, -.85], [-.95, .9], [.95, .9]]) { const w = K.cyl(.38, .38, .35, 0x1a1a22, x, .38, z, 16); w.rotation.z = Math.PI / 2; k.add(w); } k.traverse(o => { o.castShadow = true; }); return k; }
  const cam = K.camera(60); cam.position.set(path(1) + 2.4, 2.9, 5.0); cam.lookAt(path(-1) - .9, 1.0, -2.0);
  const k1 = kart(0xff4a3a); k1.position.set(path(1) - 1.2, 0, 1); k1.rotation.y = Math.PI + .25; sc.add(k1);
  stand(sc, person({ hair: 'boy', hairCol: '#5a3420', pocket: 1, face: { eyes: 'wide', mouth: 'grin', brow: 'up', look: [.6, .2] }, arms: { L: [2.6, 3.0], R: [1.2, 1.6] } }), 2.1, path(1) - 1.2, .2, 1.25, cam, { lit: .45 });
  const k2 = kart(0x3a7aff); k2.position.set(path(-3) + 2, 0, -3.2); k2.rotation.y = Math.PI + .3; sc.add(k2);
  stand(sc, person({ shirt: '#ff7fb0', pants: '#6a4a8a', hair: 'mom', hairCol: '#7a3f22', face: { eyes: 'normal', mouth: 'o', brow: 'angry', look: [-.8, 0] }, arms: { L: [1.2, 1.6], R: [1.2, 1.6] } }), 1.8, path(-3) + 2, .2, -2.95, cam, { lit: .45 });
  return { scene: sc, camera: cam, update() {} };
}});

// ---------- 3. VAMPIRE: night street in the rain, Dutch angle, moon behind ----------
K.shot({ dur: 1, hud: false, vignette: false, setup(K) {
  const sc = K.outdoor({ mood: 'night', fogNear: 14, fogFar: 70, sunPos: [-8, 14, -20], range: 25 });
  street(sc, { walls: [0x8f84b8, 0x7f95c0, 0xb89a86, 0x9a8aa8], roofs: [0x2a2240, 0x1f2a48, 0x3a2030], windowsLit: 2.2, seed: 5 });
  for (let i = 0; i < 5; i++) lamp(sc, (i % 2 ? 1 : -1) * 4.2, -1 - i * 11, i % 2 ? 1 : -1);
  const wet = new T.Mesh(new T.PlaneGeometry(7, 120), new T.MeshStandardMaterial({ color: 0x14182a, roughness: .15, metalness: .6, transparent: true, opacity: .55 })); wet.rotation.x = -Math.PI / 2; wet.position.set(0, .02, -50); sc.add(wet);
  const mv = cv(512, 512), mg = mv.getContext('2d'); const gr = mg.createRadialGradient(256, 256, 60, 256, 256, 256); gr.addColorStop(0, 'rgba(250,246,230,1)'); gr.addColorStop(.38, 'rgba(250,246,230,1)'); gr.addColorStop(.42, 'rgba(190,200,255,.35)'); gr.addColorStop(1, 'rgba(160,170,255,0)'); mg.fillStyle = gr; mg.fillRect(0, 0, 512, 512);
  mg.fillStyle = 'rgba(200,195,180,.5)'; for (const [x, y, s] of [[220, 220, 30], [290, 280, 22], [240, 300, 14]]) { mg.beginPath(); mg.arc(x, y, s, 0, 7); mg.fill(); }
  const moon = new T.Sprite(new T.SpriteMaterial({ map: new T.CanvasTexture(mv), transparent: true, fog: false })); moon.scale.set(30, 30, 1); moon.position.set(3, 22, -80); sc.add(moon);
  const r = K.rng(11), pts = []; for (let i = 0; i < 2600; i++) { const x = (r() - .5) * 30, y = r() * 16, z = 4 - r() * 40; pts.push(x, y, z, x - .05, y - .7, z); }
  const rg = new T.BufferGeometry(); rg.setAttribute('position', new T.Float32BufferAttribute(pts, 3)); sc.add(new T.LineSegments(rg, new T.LineBasicMaterial({ color: 0x9fb4ff, transparent: true, opacity: .45 })));
  const st = []; for (let i = 0; i < 500; i++) st.push((r() - .5) * 300, 30 + r() * 80, -120 - r() * 30); const sg = new T.BufferGeometry(); sg.setAttribute('position', new T.Float32BufferAttribute(st, 3)); sc.add(new T.Points(sg, new T.PointsMaterial({ color: 0xffffff, size: .5, fog: false })));
  sc.add(new T.AmbientLight(0x6070b0, 1.1));
  const rim = new T.DirectionalLight(0x9fb4ff, 2.2); rim.position.set(0, 8, -20); sc.add(rim);
  const cam = K.camera(64); cam.position.set(1.0, .6, 2.6); cam.lookAt(-.2, 2.3, -1.5);
  { const v = new T.Vector3(-.05, 3.5, -.6).sub(cam.position).normalize(); moon.position.copy(cam.position).addScaledVector(v, 75); moon.position.x += 6; }
  stand(sc, person({ shirt: '#1d1f30', pants: '#1d1f30', skin: '#eef0fa', hair: 'slick', hairCol: '#12101c', collar: '#f3ece0', cape: 1, capeLift: 60, face: { eyes: 'wide', mouth: 'fang', brow: 'angry', look: [.3, .3] }, arms: { L: [1.7, 2.5], R: [1.7, 2.5] }, legs: [-.15, .15] }), 2.9, -.3, 0, -.6, cam, { lit: .55 });
  const cat = K.box(.5, .3, .25, 0x141420, 2.9, .4, -6); sc.add(cat);
  return { scene: sc, camera: cam, update() {} };
}});

// ---------- 4. GIRAFFE: warm morning living room, wide lens from the floor ----------
K.shot({ dur: 1, hud: false, vignette: false, setup(K) {
  const sc = new T.Scene(); sc.background = new T.Color(0xfff2dc);
  const wood = cv(512, 512), wg = wood.getContext('2d'); for (let i = 0; i < 16; i++) { wg.fillStyle = ['#b9783f', '#c7864a', '#a86c38', '#c27f44'][i % 4]; wg.fillRect(0, i * 32, 512, 32); wg.fillStyle = 'rgba(60,30,10,.35)'; wg.fillRect(0, i * 32, 512, 2); wg.fillRect((i * 137) % 512, i * 32, 2, 32); }
  const wt = new T.CanvasTexture(wood); wt.wrapS = wt.wrapT = T.RepeatWrapping; wt.repeat.set(3, 3); wt.colorSpace = T.SRGBColorSpace;
  const floor = new T.Mesh(new T.PlaneGeometry(14, 14), new T.MeshStandardMaterial({ map: wt, roughness: .6 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; sc.add(floor);
  const wallM = new T.MeshStandardMaterial({ color: 0xf4e3c8, roughness: .95 });
  const back = new T.Mesh(new T.PlaneGeometry(14, 3.4), wallM); back.position.set(0, 1.7, -4); back.receiveShadow = true; sc.add(back);
  const left = new T.Mesh(new T.PlaneGeometry(14, 3.4), new T.MeshStandardMaterial({ color: 0xe9cfb0 })); left.rotation.y = Math.PI / 2; left.position.set(-4.5, 1.7, 0); left.receiveShadow = true; sc.add(left);
  const ceil = new T.Mesh(new T.PlaneGeometry(14, 14), new T.MeshStandardMaterial({ color: 0xfff6e6, side: T.DoubleSide })); ceil.rotation.x = Math.PI / 2; ceil.position.y = 3.4; sc.add(ceil);
  sc.add(K.box(8, .1, .3, 0xffffff, 0, 3.3, -3.85));
  // window with morning light
  const win = K.box(2.4, 1.6, .05, 0xdff3ff, 2, 1.9, -3.97, { emissive: 0xfff2c8, emissiveIntensity: 1.6 }); sc.add(win);
  for (const [w, h, x, y] of [[2.6, .12, 2, 2.75], [2.6, .12, 2, 1.05], [.12, 1.8, .75, 1.9], [.12, 1.8, 3.25, 1.9], [.08, 1.6, 2, 1.9]]) sc.add(K.box(w, h, .12, 0xffffff, x, y, -3.92));
  const sunL = new T.DirectionalLight(0xffe2b0, 3.2); sunL.position.set(4, 6, -9); sunL.target.position.set(-1, 0, 1); sunL.castShadow = true; sunL.shadow.mapSize.set(2048, 2048); const c = sunL.shadow.camera; c.left = c.bottom = -8; c.right = c.top = 8; c.far = 30; sunL.shadow.radius = 5; sc.add(sunL, sunL.target);
  sc.add(new T.HemisphereLight(0xfff0dd, 0x9a6a40, 1.3));
  const lampL = new T.PointLight(0xffc070, 6, 6, 1.4); lampL.position.set(-3.4, 1.9, -2.6); sc.add(lampL);
  sc.add(K.cyl(.05, .05, 1.5, 0x333344, -3.4, .75, -2.6)); sc.add(K.cyl(.22, .38, .45, 0xffe0a8, -3.4, 1.7, -2.6, 16, { emissive: 0xffc070, emissiveIntensity: 1.2 }));
  const sofa = K.sofa(0x4f7fae); sofa.position.set(-2.4, 0, -3.2); sc.add(sofa);
  const tb = K.table({ w: 1.4, d: .8, h: .45, color: 0x8a5a32 }); tb.position.set(-1.2, 0, -1.6); sc.add(tb);
  sc.add(K.cyl(.09, .07, .16, 0xffffff, -1.4, .53, -1.5, 12)); sc.add(K.cyl(.09, .07, .16, 0xff8a5a, -1, .53, -1.7, 12));
  // picture frames + plant
  for (const [x, col] of [[-1.6, 0xff9a7a], [-.6, 0x7ab0ff]]) { sc.add(K.box(.7, .55, .04, 0x5a3a22, x, 2.2, -3.97)); sc.add(K.box(.56, .41, .05, col, x, 2.2, -3.95)); }
  sc.add(K.cyl(.25, .2, .45, 0xd0603a, 3.6, .22, -3.4, 12)); sc.add(K.ball(.5, 0x3f9a4a, 3.6, .8, -3.4, 1));
  const rug = new T.Mesh(new T.CircleGeometry(1.8, 40), new T.MeshStandardMaterial({ color: 0xd86a5a, roughness: 1 })); rug.rotation.x = -Math.PI / 2; rug.position.set(.3, .01, -1); rug.receiveShadow = true; sc.add(rug);
  const cam = K.camera(70); cam.position.set(-.5, .95, 2.4); cam.lookAt(.5, 1.35, -2.2);
  const cl = new T.PointLight(0xffe8c0, 3, 7, 1.2); cl.position.set(0, 2.1, .5); sc.add(cl);
  stand(sc, giraffe(), 3.5, .95, 0, -2.6, cam, { lit: .5, yaw: -.15 });
  stand(sc, person({ shirt: '#a77fd6', pants: '#3e3a5a', hair: 'mom', hairCol: '#5a3420', collar: '#f3ece0', face: { eyes: 'wide', mouth: 'o', brow: 'up', look: [.8, -.6] }, arms: { L: [2.5, 2.9], R: [.9, 1.9] }, legs: [-.1, .2] }), 1.55, -.5, 0, -.5, cam, { lit: .45 });
  return { scene: sc, camera: cam, update() {} };
}});
