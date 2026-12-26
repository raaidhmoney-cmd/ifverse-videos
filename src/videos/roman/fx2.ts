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
  { const v = g.createRadialGradient(W / 2, H * 0.55, 80, W / 2, H * 0.55, H * 0.75); v.addColorStop(0, "#bdb5a6"); v.addColorStop(1, "#8b8377"); g.fillStyle = v; g.fillRect(0, 0, W, H); }
  const q = rnd(77); for (let i = 0; i < 2600; i++) { g.fillStyle = ["rgba(70,62,52,0.35)", "rgba(240,232,214,0.45)", "rgba(120,108,92,0.35)"][i % 3]; const s = 2 + q() * 5; g.fillRect(q() * W, q() * H, s, s); }
  // aggregate stones
  for (let i = 0; i < 70; i++) { const x = r() * W, y = r() * H, a = 14 + r() * 34, k = 0.6 + r() * 0.4, rot = r() * 180, col = ["#8a8378", "#b7afa2", "#7d766b", "#c2b8a6", "#968c7d"][i % 5];
    p.ell(x + 6, y + 9, a, a * k, "rgba(50,40,32,0.35)", 0, 0, 360, rot); p.ell(x, y, a, a * k, col, 3, 0, 360, rot);
    p.ell(x - a * 0.22, y - a * k * 0.28, a * 0.45, a * k * 0.3, "rgba(255,248,230,0.32)", 0, 0, 360, rot); }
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
    p.ell(x + 7, y + 11, rr * k, rr * 0.85 * k, "rgba(50,40,32,0.35)", 0); p.ell(x, y, rr * k, rr * 0.85 * k, "#e4dccb", 5); p.ell(x - rr * 0.08 * k, y - rr * 0.1 * k, rr * 0.82 * k, rr * 0.66 * k, "#f8f4ea", 0);
    for (let j = 0; j < 7; j++) p.ell(x + Math.cos(j * 2.4 + i) * rr * 0.5 * k, y + Math.sin(j * 2.4 + i) * rr * 0.4 * k, 4, 3, "rgba(160,148,128,0.45)", 0); p.ell(x - rr * 0.3 * k, y - rr * 0.3 * k, rr * 0.25 * k, rr * 0.2 * k, "#ffffff", 0);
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
