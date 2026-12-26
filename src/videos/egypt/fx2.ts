// Our own effect drawings for the Roman episode: wall crack (opens / heals), rain streaks, falling chunks,
// and the animated concrete cross-section that explains self-healing (lime lumps + water -> new stone).
import { Pen, INK } from "../bridge/toon";
type P2 = [number, number];
const rnd = (s: number) => { let x = s; return () => { x = (x * 16807) % 2147483647; return x / 2147483647; }; };
const crackPts = (seed: number, x0: number, y0: number, len: number, n: number): P2[] => {
  const r = rnd(seed), pts: P2[] = [[x0, y0]];
  for (let i = 1; i <= n; i++) pts.push([x0 + (r() - 0.5) * len * 0.35, y0 + (len * i) / n]);
  return pts;
};
const path = (g: CanvasRenderingContext2D, pts: P2[]) => { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) g.lineTo(p[0], p[1]); };
/** a crack on a wall, 512 x 512; open 0..1 = how far it has spread, heal 0..1 = filled with new pale stone */
export const fxCrack = (p: Pen, open: number, heal: number) => {
  const g = p.g, main = crackPts(11, 256, 40, 430, 9).slice(0, 2 + Math.round(8 * open));
  const branches = [crackPts(5, 260, 170, 140, 4), crackPts(9, 240, 300, 120, 4)];
  const draw = (pts: P2[], w: number) => {
    if (pts.length < 2) return;
    g.lineJoin = "round"; g.lineCap = "round";
    path(g, pts); g.strokeStyle = INK; g.lineWidth = w * (1 - heal) + 3; g.stroke();
    if (heal > 0) { path(g, pts); g.strokeStyle = "#f4ecd8"; g.lineWidth = Math.max(0, w * heal * 1.3 - 1); g.stroke(); }
  };
  draw(main, 16);
  if (open > 0.5) branches.forEach((b, i) => draw(b.slice(0, 1 + Math.round(4 * Math.min(1, (open - 0.5) * 2 - i * 0.2))), 9));
};
/** rain: thin slanted streaks, 512 x 1024, variant v */
export const fxRain = (p: Pen, v: number) => {
  const g = p.g, r = rnd(100 + v); g.strokeStyle = "rgba(200,220,255,0.55)"; g.lineCap = "round";
  for (let i = 0; i < 70; i++) { const x = r() * 560 - 20, y = r() * 1024, l = 40 + r() * 60; g.lineWidth = 1.5 + r() * 2; g.beginPath(); g.moveTo(x, y); g.lineTo(x - l * 0.18, y + l); g.stroke(); }
};
/** a grey concrete chunk, 128 x 128 */
export const fxChunk = (p: Pen, v: number) => {
  const r = rnd(7 + v), pts: P2[] = [];
  for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2, rr = 38 + r() * 22; pts.push([64 + Math.cos(a) * rr, 64 + Math.sin(a) * rr]); }
  p.poly(pts, ["#8d8d8b", "#a2a2a0", "#7c7c7a"][v % 3], 6);
};
/** the cross-section, 720 x 1200. u = 0..1 over the explanation:
 *  0-.26 lumps glow | .26-.53 water runs down the crack | .53-.72 water reaches the lump, crystals grow | .72-.95 crack seals */
export const fxSection = (p: Pen, u: number) => {
  const g = p.g, W = 720, H = 1200, r = rnd(42);
  g.fillStyle = "#a59e92"; g.fillRect(0, 0, W, H);
  // aggregate stones
  for (let i = 0; i < 70; i++) { const x = r() * W, y = r() * H, a = 14 + r() * 34; p.ell(x, y, a, a * (0.6 + r() * 0.4), ["#8a8378", "#b7afa2", "#7d766b", "#c2b8a6", "#968c7d"][i % 5], 3, 0, 360, r() * 180); }
  // the crack: a zigzag band from the top down to the lump
  const crack: P2[] = [[350, -10], [390, 120], [330, 250], [385, 380], [340, 520], [372, 640]];
  const lump: P2 = [365, 760];
  const seal = Math.min(1, Math.max(0, (u - 0.72) / 0.23));
  g.lineJoin = "round"; g.lineCap = "round";
  path(g, crack); g.strokeStyle = INK; g.lineWidth = 44 * (1 - seal) + 6; g.stroke();
  path(g, crack); g.strokeStyle = "#3a3330"; g.lineWidth = 34 * (1 - seal); if (seal < 1) g.stroke();
  // water running down
  const wu = Math.min(1, Math.max(0, (u - 0.26) / 0.27));
  if (wu > 0 && seal < 1) {
    const yEnd = -10 + wu * 660; const pts = crack.filter((q) => q[1] <= yEnd);
    const last = crack[pts.length] ?? crack[crack.length - 1], prev = pts[pts.length - 1];
    if (prev && last[1] > prev[1]) pts.push([prev[0] + (last[0] - prev[0]) * ((yEnd - prev[1]) / (last[1] - prev[1])), yEnd]);
    if (pts.length > 1) { path(g, pts); g.strokeStyle = "#3d8fe0"; g.lineWidth = 22 * (1 - seal); g.stroke(); path(g, pts); g.strokeStyle = "#9fd2ff"; g.lineWidth = 7 * (1 - seal); g.stroke(); }
  }
  // white lime lumps (the big one at the crack's end + others); glow while they are introduced
  const glow = u < 0.3 ? 0.5 + 0.5 * Math.sin(u * 60) : 0;
  const lumps: [number, number, number][] = [[lump[0], lump[1], 70], [150, 330, 46], [570, 520, 52], [190, 940, 40], [560, 1020, 44]];
  const eaten = Math.min(1, Math.max(0, (u - 0.53) / 0.2));
  lumps.forEach(([x, y, rr], i) => {
    const k = i === 0 ? 1 - 0.35 * eaten : 1;
    if (glow > 0) p.ell(x, y, rr * 1.5, rr * 1.4, `rgba(255,240,170,${0.35 * glow})`, 0);
    p.ell(x, y, rr * k, rr * 0.85 * k, "#f8f4ea", 5); p.ell(x - rr * 0.3 * k, y - rr * 0.3 * k, rr * 0.25 * k, rr * 0.2 * k, "#ffffff", 0);
  });
  // crystals of new stone growing from the lump up the crack, then the seal
  if (eaten > 0) {
    const n = Math.round(26 * Math.min(1, (u - 0.53) / 0.4));
    for (let i = 0; i < n; i++) { const k = i / 26, q = crack[Math.max(0, crack.length - 1 - Math.floor(k * (crack.length - 1)))]; const x = q[0] + (r() - 0.5) * 50, y = q[1] + 60 - k * 40 + (r() - 0.5) * 40; const s = 10 + r() * 14;
      p.poly([[x, y - s], [x + s * 0.7, y], [x, y + s], [x - s * 0.7, y]], "#fffaf0", 3); }
  }
  if (seal > 0) { path(g, crack.slice(0, 1 + Math.round(seal * (crack.length - 1)))); g.strokeStyle = "#f2ead6"; g.lineWidth = 40; g.globalAlpha = seal; g.stroke(); g.globalAlpha = 1; }
  // frame
  g.strokeStyle = INK; g.lineWidth = 16; g.strokeRect(8, 8, W - 16, H - 16);
};

// ---------------- Egypt ----------------
/** our own flat tomb-wall painting of the scene (2048 x 1024): ochre wall, bands, a seated statue on a sledge,
 *  rows of pullers on ropes, and the small figure at the front pouring water */
export const tombPainting = (g: CanvasRenderingContext2D) => {
  const r = rnd(9);
  g.fillStyle = "#e3c48e"; g.fillRect(0, 0, 2048, 1024);
  for (let i = 0; i < 4000; i++) { g.fillStyle = `rgba(150,110,60,${0.05 + r() * 0.08})`; g.fillRect(r() * 2048, r() * 1024, 2 + r() * 6, 2 + r() * 6); }
  g.fillStyle = "#2f5fb8"; g.fillRect(0, 0, 2048, 40); g.fillStyle = "#c8452c"; g.fillRect(0, 40, 2048, 16); g.fillRect(0, 968, 2048, 16); g.fillStyle = "#2f5fb8"; g.fillRect(0, 984, 2048, 40);
  const ink = "#3a2416", skin = "#b5562e";
  // sledge + statue (right side)
  g.fillStyle = "#8a5a32"; g.fillRect(1250, 820, 620, 34);
  g.fillStyle = "#d9b27a"; g.strokeStyle = ink; g.lineWidth = 6;
  const blk = (x: number, y: number, w: number, h: number) => { g.fillRect(x, y, w, h); g.strokeRect(x, y, w, h); };
  blk(1460, 700, 380, 120); blk(1500, 470, 220, 230); blk(1460, 560, 120, 140); blk(1600, 330, 140, 220);
  g.beginPath(); g.arc(1665, 290, 62, 0, 7); g.fill(); g.stroke();
  g.fillStyle = "#2f5fb8"; g.beginPath(); g.moveTo(1600, 260); g.lineTo(1735, 260); g.lineTo(1760, 380); g.lineTo(1585, 380); g.closePath(); g.fill(); g.stroke();
  // pullers: three rows of small profile figures with ropes
  const man = (x: number, y: number, s: number, lean: number) => { // Egyptian wall-painting figure: profile head, broad shoulders, kilt, striding legs
    const L = (pts: number[][], w: number, col: string) => { g.lineCap = "round"; g.lineJoin = "round"; for (const [ww, cc] of [[w + 6 * s, ink], [w, col]] as const) { g.strokeStyle = cc; g.lineWidth = ww; g.beginPath(); pts.forEach(([px, py], i) => (i ? g.lineTo(px, py) : g.moveTo(px, py))); g.stroke(); } };
    const hx = x - lean * 0.2 * s, hip = [x - lean * 0.6 * s, y - 34 * s];
    L([[hip[0], hip[1]], [hip[0] + 20 * s, y - 16 * s], [hip[0] + 26 * s, y - 2 * s]], 11 * s, skin);   // front leg
    L([[hip[0], hip[1]], [hip[0] - 14 * s, y - 16 * s], [hip[0] - 22 * s, y - 2 * s]], 11 * s, skin);   // back leg
    g.fillStyle = skin; g.strokeStyle = ink; g.lineWidth = 4 * s; g.beginPath(); g.moveTo(hx - 22 * s, y - 84 * s); g.lineTo(hx + 20 * s, y - 84 * s); g.lineTo(hip[0] + 10 * s, hip[1] - 6 * s); g.lineTo(hip[0] - 10 * s, hip[1] - 6 * s); g.closePath(); g.fill(); g.stroke(); // chest
    g.fillStyle = "#f4efe2"; g.beginPath(); g.moveTo(hip[0] - 15 * s, hip[1] - 8 * s); g.lineTo(hip[0] + 15 * s, hip[1] - 8 * s); g.lineTo(hip[0] + 22 * s, y - 14 * s); g.lineTo(hip[0] - 18 * s, y - 14 * s); g.closePath(); g.fill(); g.stroke();      // kilt
    L([[hx - 18 * s, y - 80 * s], [hx - 34 * s, y - 70 * s], [hx - 52 * s, y - 64 * s]], 9 * s, skin);   // both arms forward to the rope
    L([[hx + 16 * s, y - 80 * s], [hx - 10 * s, y - 66 * s], [hx - 40 * s, y - 62 * s]], 9 * s, skin);
    g.fillStyle = skin; g.beginPath(); g.ellipse(hx - 4 * s, y - 104 * s, 17 * s, 19 * s, 0, 0, 7); g.fill(); g.stroke();                                     // head
    g.fillStyle = "#1b1b24"; g.beginPath(); g.ellipse(hx + 2 * s, y - 112 * s, 18 * s, 14 * s, 0.3, Math.PI * 0.9, Math.PI * 2.15); g.fill();          // hair
    g.fillStyle = ink; g.beginPath(); g.ellipse(hx - 12 * s, y - 104 * s, 3.5 * s, 2.5 * s, 0, 0, 7); g.fill();                                            // eye
    g.fillStyle = "#e8b83a"; g.fillRect(hx - 22 * s, y - 88 * s, 40 * s, 6 * s);                                                                                 // collar
  };
  for (let row = 0; row < 3; row++) {
    const y = 470 + row * 160; g.strokeStyle = "#8a5a32"; g.lineWidth = 5; g.beginPath(); g.moveTo(120, y - 66); g.lineTo(1460, y - 50 + row * 40); g.stroke();
    for (let i = 0; i < 13; i++) man(170 + i * 95, y, 1.0, 22);
  }
  // the water pourer at the front of the sledge, and a jar carrier behind
  man(1300, 820, 1.25, -8);
  g.fillStyle = "#c8743e"; g.strokeStyle = ink; g.lineWidth = 5; g.beginPath(); g.ellipse(1222, 722, 24, 31, -0.9, 0, 7); g.fill(); g.stroke();
  g.strokeStyle = "#3d8fe0"; g.lineWidth = 9; g.beginPath(); g.moveTo(1206, 742); g.quadraticCurveTo(1192, 790, 1204, 840); g.stroke();
};
/** pouring water: a curved blue stream with drops, 256 x 512 */
export const fxWater = (p: Pen, t: number) => {
  const g = p.g; g.lineCap = "round";
  g.strokeStyle = INK; g.lineWidth = 20; g.beginPath(); g.moveTo(70, 20); g.quadraticCurveTo(40, 220, 120, 490); g.stroke();
  g.strokeStyle = "#3d8fe0"; g.lineWidth = 13; g.stroke(); g.strokeStyle = "#a8dcff"; g.lineWidth = 4; g.beginPath(); g.moveTo(66, 40); g.quadraticCurveTo(40, 220, 114, 470); g.stroke();
  const r = rnd(3 + Math.floor(t * 8)); for (let i = 0; i < 6; i++) p.ell(100 + r() * 90, 430 + r() * 70, 8, 10, "#7cc4ff", 3);
};
/** dark wet patch on the sand (flat), 256 x 256 */
export const fxWet = (p: Pen) => { const g = p.g; const gr = g.createRadialGradient(128, 128, 20, 128, 128, 126); gr.addColorStop(0, "rgba(120,80,40,0.75)"); gr.addColorStop(0.7, "rgba(130,90,45,0.55)"); gr.addColorStop(1, "rgba(130,90,45,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); };
/** the explanation card, 720 x 1200: top = dry grains rolling into a pile, water drops make bridges, then a
 *  sandcastle; bottom = a pull gauge that drops from 100 to 50. u = 0..1 */
export const fxGrains = (p: Pen, u: number) => {
  const g = p.g, r = rnd(21);
  g.fillStyle = "#f3e3c2"; g.fillRect(0, 0, 720, 1200);
  const wet = Math.min(1, Math.max(0, (u - 0.12) / 0.25));
  const pos: [number, number][] = [];
  for (let y = 0; y < 6; y++) for (let x = 0; x < 7; x++) pos.push([110 + x * 84 + (y % 2) * 42 + (r() - .5) * 12, 160 + y * 74 + (r() - .5) * 10]);
  // water bridges between neighbours
  if (wet > 0) { g.strokeStyle = `rgba(61,143,224,${0.85 * wet})`; g.lineWidth = 16 * wet; g.lineCap = "round";
    for (let i = 0; i < pos.length; i++) for (let j = i + 1; j < pos.length; j++) { const d = Math.hypot(pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]); if (d < 95) { g.beginPath(); g.moveTo(pos[i][0], pos[i][1]); g.lineTo(pos[j][0], pos[j][1]); g.stroke(); } } }
  const jig = 1 - wet;
  pos.forEach(([x, y], i) => p.ell(x + Math.sin(u * 40 + i) * 8 * jig, y + Math.cos(u * 37 + i * 2) * 8 * jig, 34, 30, ["#e2b878", "#d8a868", "#ecc890"][i % 3], 5));
  // sandcastle pops in
  const sc = Math.min(1, Math.max(0, (u - 0.5) / 0.08));
  if (sc > 0) { const cx = 360, by = 700; g.save(); g.translate(cx, by); g.scale(sc, sc);
    p.poly([[-150, 0], [150, 0], [150, -110], [-150, -110]], "#e2b878", 6); p.poly([[-60, -110], [60, -110], [60, -200], [-60, -200]], "#d8a868", 6);
    for (const x of [-150, -90, -30, 30, 90]) p.poly([[x, -110], [x + 30, -110], [x + 30, -140], [x, -140]], "#e2b878", 5);
    p.poly([[0, -200], [0, -260], [50, -240], [0, -225]], "#e8483c", 4); g.restore(); }
  // the pull gauge
  const k = Math.min(1, Math.max(0, (u - 0.72) / 0.21)), val = 100 - 50 * k;
  p.ell(360, 1010, 190, 190, "#ffffff", 8, 180, 360);
  g.strokeStyle = "#e8483c"; g.lineWidth = 28; g.beginPath(); g.arc(360, 1010, 160, Math.PI, Math.PI * 1.5 + 0.5 * Math.PI * 0); g.stroke();
  g.strokeStyle = "#3fae5a"; g.beginPath(); g.arc(360, 1010, 160, Math.PI * 1.5, Math.PI * 2); g.stroke();
  const a = Math.PI + Math.PI * (1 - val / 100); g.strokeStyle = INK; g.lineWidth = 14; g.beginPath(); g.moveTo(360, 1010); g.lineTo(360 + Math.cos(a) * 150, 1010 + Math.sin(a) * 150); g.stroke(); p.dot(360, 1010, 18);
  g.fillStyle = INK; g.font = "bold 92px sans-serif"; g.textAlign = "center"; g.fillText(`${Math.round(val)}%`, 360, 1150);
  g.strokeStyle = INK; g.lineWidth = 16; g.strokeRect(8, 8, 704, 1184);
};
/** the colossus face: calm almond eyes with kohl lines, straight brows, a small smile (256 x 256, transparent) */
export const statueFace = (p: Pen) => {
  const g = p.g; g.strokeStyle = "#3a2416"; g.lineCap = "round"; g.lineWidth = 9;
  for (const s of [-1, 1]) {
    p.ell(128 + s * 52, 112, 30, 15, "#f6efe2", 7); p.ell(128 + s * 52, 112, 11, 12, "#2a1a10", 0);
    g.beginPath(); g.moveTo(128 + s * 82, 112); g.lineTo(128 + s * 104, 120); g.stroke();
    g.beginPath(); g.moveTo(128 + s * 24, 80); g.lineTo(128 + s * 84, 76); g.stroke();
  }
  g.lineWidth = 7; g.beginPath(); g.moveTo(128, 120); g.lineTo(120, 160); g.lineTo(134, 162); g.stroke();
  g.beginPath(); g.arc(128, 176, 26, 0.25 * Math.PI, 0.75 * Math.PI); g.stroke();
};

/** terracotta jar tipped to pour (256 x 256) */
export const fxJar = (p: Pen) => {
  const g = p.g; g.save(); g.translate(128, 128); g.rotate(-0.9);
  p.poly([[-46, -70], [46, -70], [70, 0], [52, 70], [-52, 70], [-70, 0]], "#c8743e", 7);
  p.poly([[-30, -92], [30, -92], [30, -70], [-30, -70]], "#b0622f", 6); p.poly([[-50, -20], [50, -20], [54, -8], [-54, -8]], "#8a4a22", 0);
  g.restore();
};

/** a little wet-sand castle held in two fists (256 x 256): water glues the grains */
export const fxCastle = (p: Pen, skin = "#ffe2c2") => {
  const g = p.g; g.lineJoin = "round"; g.strokeStyle = INK; g.lineWidth = 7;
  const sand = "#b98a52", dark = "#8f6436";
  g.fillStyle = dark; g.beginPath(); g.ellipse(128, 212, 104, 22, 0, 0, 7); g.fill(); g.stroke();
  const tower = (x: number, w: number, h: number) => { g.fillStyle = sand; g.beginPath(); g.moveTo(x - w / 2, 210); g.lineTo(x - w / 2, 210 - h);
    for (let i = 0; i < 3; i++) { const cx = x - w / 2 + (i + 0.5) * (w / 3); g.lineTo(cx - w / 6, 210 - h); g.lineTo(cx - w / 6, 210 - h - 14); g.lineTo(cx + w / 6, 210 - h - 14); g.lineTo(cx + w / 6, 210 - h); }
    g.lineTo(x + w / 2, 210 - h); g.lineTo(x + w / 2, 210); g.closePath(); g.fill(); g.stroke(); };
  tower(70, 52, 92); tower(186, 52, 92); tower(128, 70, 132);
  g.fillStyle = "#5a3a1e"; g.beginPath(); g.arc(128, 196, 16, Math.PI, 0); g.lineTo(144, 210); g.lineTo(112, 210); g.closePath(); g.fill(); g.stroke();
  g.strokeStyle = "rgba(60,40,20,0.35)"; g.lineWidth = 3; for (const [x, y] of [[60, 150], [80, 180], [120, 120], [140, 160], [180, 140], [196, 182]]) { g.beginPath(); g.arc(x, y, 3, 0, 7); g.stroke(); }
  g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.moveTo(128, 64); g.lineTo(128, 26); g.stroke();
  g.fillStyle = "#d8322e"; g.beginPath(); g.moveTo(128, 26); g.lineTo(166, 36); g.lineTo(128, 48); g.closePath(); g.fill(); g.stroke();
  for (const x of [22, 234]) { g.fillStyle = skin; g.lineWidth = 7; g.beginPath(); g.arc(x, 196, 26, 0, 7); g.fill(); g.stroke(); g.lineWidth = 3; g.beginPath(); g.moveTo(x - 9, 192); g.lineTo(x + 9, 192); g.stroke(); }
};

/** the water jar held in both fists, tipped to pour (256 x 256): mouth at about (54,162) */
export const fxJarHeld = (p: Pen, skin = "#ffe2c2") => {
  const g = p.g; g.lineJoin = "round"; g.save(); g.translate(128, 128); g.rotate(-2.0);
  p.poly([[-40, -62], [40, -62], [64, 4], [46, 70], [-46, 70], [-64, 4]], "#c8743e", 7);
  p.poly([[-26, -82], [26, -82], [26, -62], [-26, -62]], "#b0622f", 6); p.poly([[-46, -18], [46, -18], [50, -4], [-50, -4]], "#8a4a22", 0);
  g.restore();
  p.ell(188, 108, 23, 22, skin, 7); p.ell(96, 186, 23, 22, skin, 7);
};
