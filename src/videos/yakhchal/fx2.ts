// Magellan short: the drawn inserts (our own drawings). Every function draws one frame onto a Pen canvas.
import { Pen, INK } from "../bridge/toon";
/** round fists gripping a held prop, drawn over its edges so hands never vanish into it */
const fists = (g: CanvasRenderingContext2D, at: [number, number][], r: number, skin: string) => { for (const [x, y] of at) { g.fillStyle = skin; g.strokeStyle = INK; g.lineWidth = r * 0.26; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.stroke(); g.lineWidth = r * 0.12; g.beginPath(); g.moveTo(x - r * 0.35, y - r * 0.15); g.lineTo(x + r * 0.35, y - r * 0.15); g.stroke(); } };
const rnd = (s: number) => () => ((s = (s * 16807) % 2147483647) / 2147483647);
const lines = (g: CanvasRenderingContext2D, x0: number, y0: number, w: number, n: number, gap: number, seed: number, col = "#5a3a20") => {
  const r = rnd(seed); g.strokeStyle = col; g.lineWidth = 3; g.lineCap = "round";
  for (let i = 0; i < n; i++) { const y = y0 + i * gap, ww = w * (0.6 + 0.4 * r()); g.beginPath(); g.moveTo(x0, y); for (let x = x0; x < x0 + ww; x += 8) g.lineTo(x, y + Math.sin(x * 0.35 + i) * 2.2); g.stroke(); }
};
const outlineText = (g: CanvasRenderingContext2D, txt: string, x: number, y: number, size: number, fill: string) => {
  g.font = `900 ${size}px "Arial Black", "Helvetica Neue", sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round";
  g.lineWidth = size * 0.16; g.strokeStyle = INK; g.strokeText(txt, x, y); g.fillStyle = fill; g.fillText(txt, x, y);
};
/** a speech bubble with a big word, 512 x 320; tail -1 = left, 1 = right */
export const fxBubble = (p: Pen, txt: string, fill: string, tail: number) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = fill; g.strokeStyle = INK; g.lineWidth = 12;
  g.beginPath(); g.roundRect(20, 20, 472, 220, 90); g.fill(); g.stroke();
  const tx = 256 + tail * 110; g.beginPath(); g.moveTo(tx - 34, 228); g.lineTo(tx + tail * 46, 304); g.lineTo(tx + 28, 228); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = fill; g.fillRect(tx - 28, 214, 52, 22);
  const size = txt.length > 12 ? 52 : 70; outlineText(g, txt, 256, 132, size, txt.includes("?") && !txt.includes("!") ? "#ffffff" : "#ffd23a");
};
/** a block of ice held in two hands: cool blue faces, highlights, drips and rising steam, 384 x 384; s = 0..1 steam phase */
export const fxIce = (p: Pen, s: number, skin = "#ffe2c2") => {
  const g = p.g; g.lineJoin = "round";
  for (let i = 0; i < 3; i++) { const k = (s + i / 3) % 1, x = 140 + i * 52 + Math.sin(k * 6 + i) * 14, y = 120 - k * 110; g.globalAlpha = 0.55 * (1 - k); g.strokeStyle = "#ffffff"; g.lineWidth = 12; g.lineCap = "round";
    g.beginPath(); g.moveTo(x, y + 40); g.quadraticCurveTo(x + 18, y + 20, x, y); g.quadraticCurveTo(x - 18, y - 20, x, y - 40); g.stroke(); }
  g.globalAlpha = 1; g.strokeStyle = INK; g.lineWidth = 10;
  g.fillStyle = "#e6f7ff"; g.beginPath(); g.moveTo(70, 170); g.lineTo(250, 140); g.lineTo(320, 175); g.lineTo(140, 208); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#9fd8f4"; g.beginPath(); g.moveTo(70, 170); g.lineTo(140, 208); g.lineTo(140, 330); g.lineTo(70, 290); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#bfe8fb"; g.beginPath(); g.moveTo(140, 208); g.lineTo(320, 175); g.lineTo(320, 295); g.lineTo(140, 330); g.closePath(); g.fill(); g.stroke();
  g.strokeStyle = "rgba(255,255,255,0.9)"; g.lineWidth = 8; g.beginPath(); g.moveTo(165, 235); g.lineTo(210, 226); g.moveTo(165, 255); g.lineTo(190, 250); g.stroke();
  fists(g, [[62, 236], [326, 230]], 34, skin);
  const dk = (s * 2) % 1; g.fillStyle = "#7cc4ff"; g.strokeStyle = INK; g.lineWidth = 4; for (const [x, o] of [[180, 0], [270, 0.5]]) { const kk = (dk + o) % 1; g.beginPath(); g.ellipse(x, 335 + kk * 40, 8, 11, 0, 0, 7); g.fill(); g.stroke(); }
};
/** "no electricity": a lightning bolt in a red no-sign, 384 x 384 */
export const fxNoPower = (p: Pen) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.arc(192, 192, 160, 0, 7); g.fill(); g.stroke();
  g.fillStyle = "#ffd23a"; g.beginPath(); g.moveTo(205, 60); g.lineTo(120, 210); g.lineTo(185, 210); g.lineTo(165, 330); g.lineTo(265, 165); g.lineTo(200, 165); g.closePath(); g.fill(); g.lineWidth = 9; g.stroke();
  g.strokeStyle = "#d8322e"; g.lineWidth = 30; g.beginPath(); g.arc(192, 192, 140, 0, 7); g.stroke(); g.beginPath(); g.moveTo(93, 93); g.lineTo(291, 291); g.stroke();
};
/** step title card, 900 x 1300 */
export const fxStep = (p: Pen, n: number, title: string, sub: string) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = n === 1 ? "#1f2c5c" : "#c98a4e"; g.strokeStyle = INK; g.lineWidth = 14; g.beginPath(); g.roundRect(14, 14, 872, 1272, 50); g.fill(); g.stroke();
  g.fillStyle = "#ffd23a"; g.beginPath(); g.arc(450, 470, 210, 0, 7); g.fill(); g.stroke();
  g.font = `900 300px "Arial Black", sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = INK; g.fillText(String(n), 450, 490);
  outlineText(g, "STEP " + n, 450, 140, 90, "#ffffff"); outlineText(g, title, 450, 820, 118, "#ffd23a"); outlineText(g, sub, 450, 990, 64, "#ffffff");
  if (n === 1) { g.fillStyle = "#ffffff"; for (const [x, y] of [[120, 300], [780, 260], [700, 1150], [160, 1120], [820, 700], [90, 720]]) { g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); } }
};
/** cross-section of the dome wall next to a person, 900 x 1300; k = 0..1 reveal */
export const fxSection = (p: Pen, k: number) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = "#fbf4e2"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.roundRect(14, 14, 872, 1272, 46); g.fill(); g.stroke();
  outlineText(g, "THE WALL", 450, 110, 84, "#ffd23a");
  const w = 330 * Math.min(1, k * 1.6); // wall thickness grows in
  g.fillStyle = "#c99460"; g.beginPath(); g.moveTo(120, 1120); g.lineTo(120, 260); g.quadraticCurveTo(120 + w * 0.5, 230, 120 + w, 300); g.lineTo(120 + w, 1120); g.closePath(); g.fill(); g.lineWidth = 10; g.stroke();
  g.fillStyle = "rgba(120,80,40,0.35)"; for (let y = 300; y < 1110; y += 46) for (let x = 130 + ((y / 46) % 2) * 30; x < 110 + w; x += 62) g.fillRect(x, y, 50, 6);
  // a person standing beside it for scale (about 5 ft 9)
  const px = 650, top = 1120 - 750 * 0.96; g.fillStyle = "#4f8fd8"; g.beginPath(); g.roundRect(px - 70, top + 170, 140, 330, 60); g.fill(); g.stroke();
  g.fillStyle = "#ffe2c2"; g.beginPath(); g.arc(px, top + 90, 85, 0, 7); g.fill(); g.stroke(); g.fillStyle = "#5a3420"; g.beginPath(); g.arc(px, top + 70, 86, Math.PI * 1.05, Math.PI * 1.95); g.fill();
  g.fillStyle = INK; g.beginPath(); g.arc(px - 25, top + 100, 8, 0, 7); g.arc(px + 25, top + 100, 8, 0, 7); g.fill();
  g.strokeStyle = INK; g.lineWidth = 14; g.lineCap = "round"; g.beginPath(); g.moveTo(px - 30, top + 500); g.lineTo(px - 34, 1110); g.moveTo(px + 30, top + 500); g.lineTo(px + 34, 1110); g.stroke();
  g.lineWidth = 6; g.strokeStyle = INK; g.beginPath(); g.moveTo(40, 1180); g.lineTo(860, 1180); g.stroke();
  if (k > 0.55) { g.strokeStyle = "#d8322e"; g.lineWidth = 10; g.beginPath(); g.moveTo(125, 1210); g.lineTo(115 + w, 1210); g.stroke();
    for (const x of [125, 115 + w]) { g.beginPath(); g.moveTo(x, 1190); g.lineTo(x, 1230); g.stroke(); }
    outlineText(g, "6 FEET!", 120 + w / 2, 1250 - 60, 72, "#ffd23a"); }
};
/** the wall recipe, 900 x 1300: six ingredients pop in one by one */
export const fxIngredients = (p: Pen, k: number) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = "#fbf4e2"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.roundRect(14, 14, 872, 1272, 46); g.fill(); g.stroke();
  outlineText(g, "THE RECIPE", 450, 110, 84, "#ffd23a");
  const items: [string, (x: number, y: number) => void][] = [
    ["CLAY", (x, y) => { g.fillStyle = "#b8643a"; g.beginPath(); g.ellipse(x, y + 20, 90, 70, 0, 0, 7); g.fill(); g.stroke(); }],
    ["SAND", (x, y) => { g.fillStyle = "#ebca90"; g.beginPath(); g.moveTo(x - 100, y + 70); g.quadraticCurveTo(x, y - 90, x + 100, y + 70); g.closePath(); g.fill(); g.stroke(); }],
    ["LIME", (x, y) => { g.fillStyle = "#f4f4ee"; g.beginPath(); g.roundRect(x - 80, y - 50, 160, 120, 20); g.fill(); g.stroke(); }],
    ["ASH", (x, y) => { g.fillStyle = "#8a8a90"; g.beginPath(); g.moveTo(x - 100, y + 70); g.quadraticCurveTo(x, y - 70, x + 100, y + 70); g.closePath(); g.fill(); g.stroke(); }],
    ["EGG WHITES", (x, y) => { for (const dx of [-45, 45]) { g.fillStyle = "#fbf7ee"; g.beginPath(); g.ellipse(x + dx, y + 10, 42, 56, 0, 0, 7); g.fill(); g.stroke(); } }],
    ["GOAT HAIR", (x, y) => { g.fillStyle = "#f2eee4"; g.beginPath(); g.ellipse(x, y + 10, 80, 56, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = "#f2eee4"; g.beginPath(); g.ellipse(x + 70, y - 25, 34, 30, 0, 0, 7); g.fill(); g.stroke();
      g.fillStyle = INK; g.beginPath(); g.arc(x + 78, y - 30, 6, 0, 7); g.fill(); g.strokeStyle = INK; g.lineWidth = 8; g.beginPath(); g.moveTo(x + 62, y - 52); g.lineTo(x + 50, y - 78); g.moveTo(x + 84, y - 52); g.lineTo(x + 92, y - 78); g.stroke(); g.lineWidth = 10; }],
  ];
  items.forEach(([name, draw], i) => { const appear = Math.min(1, Math.max(0, (k * 6.6 - i) / 0.6)); if (appear <= 0) return;
    const x = 240 + (i % 2) * 420, y = 330 + Math.floor(i / 2) * 330; g.save(); g.translate(x, y); g.scale(appear, appear); g.translate(-x, -y); g.strokeStyle = INK; g.lineWidth = 10; draw(x, y); g.restore();
    if (appear > 0.6) outlineText(g, name, x, y + 130, name.length > 6 ? 50 : 60, "#ffffff"); });
};
/** a heat arrow that comes in, hits the dome and bounces away, 512 x 512; k = 0..1 */
export const fxHeat = (p: Pen, k: number) => {
  const g = p.g; g.lineCap = "round"; g.lineJoin = "round";
  const A = [40, 70], H = [300, 300], B = [468, 140], head = Math.min(1, k * 1.5);
  const at = (t: number): [number, number] => { const [s, e, u] = t < 0.6 ? [A, H, t / 0.6] : [H, B, (t - 0.6) / 0.4];
    const dx = e[0] - s[0], dy = e[1] - s[1], l = Math.hypot(dx, dy), w = Math.sin(u * Math.PI * 4) * 11 * Math.sin(u * Math.PI);
    return [s[0] + dx * u - (dy / l) * w, s[1] + dy * u + (dx / l) * w]; };
  const path = () => { g.beginPath(); for (let i = 0; i <= 60; i++) { const [x, y] = at((i / 60) * head); if (i) g.lineTo(x, y); else g.moveTo(x, y); } g.stroke(); };
  g.globalAlpha = Math.min(1, 2.2 * Math.sin(Math.PI * k));
  g.strokeStyle = INK; g.lineWidth = 34; path(); g.strokeStyle = "#ff6a1f"; g.lineWidth = 22; path(); g.strokeStyle = "#ffd23a"; g.lineWidth = 8; path();
  const [x, y] = at(head), [px, py] = at(Math.max(0, head - 0.05)), a = Math.atan2(y - py, x - px);
  g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = "#ff6a1f"; g.strokeStyle = INK; g.lineWidth = 9; g.beginPath(); g.moveTo(42, 0); g.lineTo(-16, -34); g.lineTo(-6, 0); g.lineTo(-16, 34); g.closePath(); g.fill(); g.stroke(); g.restore();
  const hit = (head - 0.6) / 0.25;
  if (hit > 0 && hit < 1) { g.strokeStyle = "#ffffff"; g.lineWidth = 10; for (let i = 0; i < 5; i++) { const b = 0.35 + i * 0.6, r = 28 + hit * 34; g.beginPath(); g.moveTo(H[0] + Math.cos(b) * r, H[1] + Math.sin(b) * r); g.lineTo(H[0] + Math.cos(b) * (r + 24 * (1 - hit)), H[1] + Math.sin(b) * (r + 24 * (1 - hit))); g.stroke(); } }
  g.globalAlpha = 1;
};
/** a bowl of frozen dessert (0 white, 1 rose) or a cup of iced drink (2), 256 x 256 */
export const fxBowl = (p: Pen, kind: number, skin = "#ffe2c2") => {
  const g = p.g; g.lineJoin = "round"; g.strokeStyle = INK; g.lineWidth = 9;
  if (kind === 2) { g.fillStyle = "#bfe8fb"; g.beginPath(); g.moveTo(70, 60); g.lineTo(186, 60); g.lineTo(170, 220); g.lineTo(86, 220); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = "#ffffff"; for (const [x, y] of [[105, 110], [150, 130], [120, 160]]) { g.beginPath(); g.roundRect(x - 18, y - 16, 36, 32, 6); g.fill(); g.stroke(); } fists(g, [[72, 170], [184, 170]], 26, skin); return; }
  g.fillStyle = kind ? "#f08aa0" : "#fbf7ee"; g.beginPath(); g.arc(128, 120, 78, Math.PI, 0); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#2f6fb8"; g.beginPath(); g.moveTo(30, 120); g.lineTo(226, 120); g.quadraticCurveTo(210, 220, 128, 222); g.quadraticCurveTo(46, 220, 30, 120); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#ffd23a"; g.beginPath(); g.arc(150, 80, 12, 0, 7); g.fill(); g.lineWidth = 5; g.stroke();
  fists(g, [[36, 150], [220, 150]], 26, skin);
};
/** the blazing sun with pulsing rays, 512 x 512 */
export const fxSun = (p: Pen, k: number) => {
  const g = p.g; g.lineCap = "round";
  for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2 + k * 0.45, r1 = 150, r2 = 205 + 22 * Math.sin(k * Math.PI * 2 + i); g.strokeStyle = INK; g.lineWidth = 26; g.beginPath(); g.moveTo(256 + Math.cos(a) * r1, 256 + Math.sin(a) * r1); g.lineTo(256 + Math.cos(a) * r2, 256 + Math.sin(a) * r2); g.stroke();
    g.strokeStyle = "#ffb020"; g.lineWidth = 16; g.stroke(); }
  g.fillStyle = "#ffd23a"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.arc(256, 256, 130, 0, 7); g.fill(); g.stroke();
  g.fillStyle = "rgba(255,255,255,0.55)"; g.beginPath(); g.ellipse(215, 210, 40, 26, -0.6, 0, 7); g.fill();
};
/** a July calendar page with a blazing sun (in-world prop, one short word), 384 x 384 */
export const fxCalendar = (p: Pen, skin = "#ffe2c2") => {
  const g = p.g; g.lineJoin = "round"; g.strokeStyle = INK; g.lineWidth = 10;
  g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(40, 50, 304, 300, 26); g.fill(); g.stroke();
  g.fillStyle = "#d8322e"; g.beginPath(); g.roundRect(40, 50, 304, 90, [26, 26, 0, 0]); g.fill(); g.stroke();
  for (const x of [110, 274]) { g.fillStyle = "#8a8a90"; g.beginPath(); g.roundRect(x - 10, 26, 20, 50, 8); g.fill(); g.stroke(); }
  g.font = `900 64px "Arial Black", sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#ffffff"; g.fillText("JULY", 192, 98);
  g.strokeStyle = "#f0a020"; g.lineWidth = 12; g.lineCap = "round"; for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2; g.beginPath(); g.moveTo(192 + Math.cos(a) * 62, 248 + Math.sin(a) * 62); g.lineTo(192 + Math.cos(a) * 86, 248 + Math.sin(a) * 86); g.stroke(); }
  g.fillStyle = "#ffd23a"; g.strokeStyle = INK; g.lineWidth = 8; g.beginPath(); g.arc(192, 248, 50, 0, 7); g.fill(); g.stroke();
  fists(g, [[44, 250], [340, 250]], 32, skin);
};
/** a measuring arrow across the wall with "6 ft", 768 x 256; k grows the arrow */
export const fxMeasure = (p: Pen, k: number) => {
  const g = p.g; g.lineCap = "round"; g.lineJoin = "round"; const x0 = 80, x1 = 80 + 608 * k, y = 170;
  for (const [w, c] of [[30, INK], [16, "#ffd23a"]] as const) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.moveTo(x0, y - 40); g.lineTo(x0, y + 40); if (k > 0.98) { g.moveTo(x1, y - 40); g.lineTo(x1, y + 40); } g.stroke(); }
  if (k > 0.98) { g.font = `900 92px "Arial Black", sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineWidth = 16; g.strokeStyle = INK; g.strokeText("6 FT", 384, 72); g.fillStyle = "#ffffff"; g.fillText("6 FT", 384, 72); }
};
/** one wall ingredient as a picture (no words), 256 x 256: clay, sand, lime, ash, eggs, goat */
export const fxItem = (p: Pen, i: number) => {
  const g = p.g; g.lineJoin = "round"; g.strokeStyle = INK; g.lineWidth = 10; const x = 128, y = 140;
  { const by = [238, 222, 230, 222, 202, 238][i]; g.fillStyle = "#dcae66"; g.beginPath(); g.ellipse(128, by, i === 4 ? 90 : 108, 11, 0, 0, 7); g.fill(); }
  if (i === 0) { g.fillStyle = "#b8643a"; g.beginPath(); g.moveTo(70, 90); g.quadraticCurveTo(40, 230, 128, 236); g.quadraticCurveTo(216, 230, 186, 90); g.closePath(); g.fill(); g.stroke(); g.fillStyle = "#9a4e2a"; g.beginPath(); g.ellipse(x, 90, 62, 18, 0, 0, 7); g.fill(); g.stroke(); }
  if (i === 1 || i === 3) { g.fillStyle = i === 1 ? "#ebca90" : "#8a8a90"; g.beginPath(); g.moveTo(24, 220); g.quadraticCurveTo(x, 20, 232, 220); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = i === 1 ? "#d8b276" : "#6a6a70"; for (const [a, b] of [[100, 170], [150, 150], [130, 200], [175, 195]]) { g.beginPath(); g.arc(a, b, 7, 0, 7); g.fill(); } }
  if (i === 2) { g.fillStyle = "#f4f4ee"; g.beginPath(); g.moveTo(60, 60); g.lineTo(196, 60); g.lineTo(212, 228); g.lineTo(44, 228); g.closePath(); g.fill(); g.stroke(); g.fillStyle = "#d8d8cc"; g.beginPath(); g.ellipse(x, 60, 68, 20, 0, 0, 7); g.fill(); g.stroke(); }
  if (i === 4) { g.fillStyle = "#c9a46a"; g.beginPath(); g.moveTo(30, 150); g.quadraticCurveTo(x, 250, 226, 150); g.closePath(); g.fill(); g.stroke();
    for (const [a, b] of [[90, 120], [140, 105], [185, 125]]) { g.fillStyle = "#fbf7ee"; g.beginPath(); g.ellipse(a, b, 32, 42, 0, 0, 7); g.fill(); g.stroke(); } }
  if (i === 5) { g.fillStyle = "#f2eee4"; g.beginPath(); g.ellipse(115, 150, 82, 52, 0, 0, 7); g.fill(); g.stroke(); // goat
    g.strokeStyle = INK; g.lineWidth = 12; g.lineCap = "round"; for (const a of [60, 95, 140, 170]) { g.beginPath(); g.moveTo(a, 190); g.lineTo(a, 236); g.stroke(); }
    g.lineWidth = 10; g.fillStyle = "#f2eee4"; g.beginPath(); g.ellipse(196, 96, 40, 34, -0.3, 0, 7); g.fill(); g.stroke();
    g.beginPath(); g.moveTo(186, 64); g.quadraticCurveTo(170, 24, 150, 30); g.moveTo(206, 62); g.quadraticCurveTo(214, 20, 236, 26); g.stroke();
    g.fillStyle = INK; g.beginPath(); g.arc(206, 92, 6, 0, 7); g.fill(); g.fillStyle = "#d8c8b0"; g.beginPath(); g.moveTo(200, 126); g.lineTo(212, 150); g.lineTo(222, 124); g.closePath(); g.fill(); }
};
