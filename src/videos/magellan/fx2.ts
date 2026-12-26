// Magellan short: the drawn inserts (our own drawings). Every function draws one frame onto a Pen canvas.
import { Pen, INK } from "../bridge/toon";
const rnd = (s: number) => () => ((s = (s * 16807) % 2147483647) / 2147483647);
const lines = (g: CanvasRenderingContext2D, x0: number, y0: number, w: number, n: number, gap: number, seed: number, col = "#5a3a20") => {
  const r = rnd(seed); g.strokeStyle = col; g.lineWidth = 3; g.lineCap = "round";
  for (let i = 0; i < n; i++) { const y = y0 + i * gap, ww = w * (0.6 + 0.4 * r()); g.beginPath(); g.moveTo(x0, y); for (let x = x0; x < x0 + ww; x += 8) g.lineTo(x, y + Math.sin(x * 0.35 + i) * 2.2); g.stroke(); }
};
const outlineText = (g: CanvasRenderingContext2D, txt: string, x: number, y: number, size: number, fill: string) => {
  g.font = `900 ${size}px "Arial Black", "Helvetica Neue", sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round";
  g.lineWidth = size * 0.16; g.strokeStyle = INK; g.strokeText(txt, x, y); g.fillStyle = fill; g.fillText(txt, x, y);
};
/** Pigafetta's diary, open, 512 x 384; optional big day word on the right page */
/** round fists gripping a held prop, drawn over its edges */
const fists = (g: CanvasRenderingContext2D, at: [number, number][], r: number, skin: string) => { for (const [x, y] of at) { g.fillStyle = skin; g.strokeStyle = INK; g.lineWidth = r * 0.26; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.stroke(); g.lineWidth = r * 0.12; g.beginPath(); g.moveTo(x - r * 0.35, y - r * 0.15); g.lineTo(x + r * 0.35, y - r * 0.15); g.stroke(); } };
export const fxBook = (p: Pen, word?: string, skin = "#ffe2c2", hands = true) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = "#6a2a1a"; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.roundRect(14, 40, 484, 320, 22); g.fill(); g.stroke();
  for (const s of [-1, 1]) { g.fillStyle = "#f3e6c4"; g.beginPath(); g.moveTo(256, 66); g.quadraticCurveTo(256 + s * 120, 40, 256 + s * 226, 58); g.lineTo(256 + s * 226, 334); g.quadraticCurveTo(256 + s * 120, 318, 256, 344); g.closePath(); g.fill(); g.lineWidth = 6; g.stroke(); }
  g.strokeStyle = "rgba(90,58,32,0.5)"; g.lineWidth = 4; g.beginPath(); g.moveTo(256, 66); g.lineTo(256, 344); g.stroke();
  lines(g, 60, 104, 170, 10, 22, 3);
  if (word) { g.save(); g.translate(374, 196); g.rotate(-0.08); g.font = `italic 700 50px Georgia, serif`; g.textAlign = "center"; g.fillStyle = "#2a1a10"; g.fillText(word, 0, 0); g.restore(); lines(g, 290, 250, 170, 3, 22, 7); }
  else lines(g, 290, 104, 170, 10, 22, 5);
  if (hands) fists(g, [[22, 250], [490, 250]], 34, skin);
};
/** the diary seen from in front: only the leather cover, the pages face the reader */
export const fxBookCover = (p: Pen, skin = "#ffe2c2") => {
  const g = p.g; g.lineJoin = "round";
  for (const s of [-1, 1]) { g.fillStyle = s < 0 ? "#7a3320" : "#6a2a1a"; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.moveTo(256, 60); g.lineTo(256 + s * 236, 40); g.lineTo(256 + s * 236, 346); g.lineTo(256, 366); g.closePath(); g.fill(); g.stroke(); }
  g.strokeStyle = "#e0b04a"; g.lineWidth = 9; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(256 + s * 26, 88); g.lineTo(256 + s * 206, 72); g.lineTo(256 + s * 206, 316); g.lineTo(256 + s * 26, 338); g.closePath(); g.stroke(); }
  g.fillStyle = "#e0b04a"; g.strokeStyle = INK; g.lineWidth = 6; g.beginPath(); g.arc(374, 196, 44, 0, Math.PI * 2); g.fill(); g.stroke();
  g.fillStyle = "#6a2a1a"; g.beginPath(); for (let i = 0; i < 8; i++) { const a = (i * Math.PI) / 4, r = i % 2 ? 12 : 38; g.lineTo(374 + Math.sin(a) * r, 196 - Math.cos(a) * r); } g.closePath(); g.fill();
  fists(g, [[22, 250], [490, 250]], 34, skin);
};
/** a torn diary page tumbling away, 256 x 320; k = 0..1 flight */
export const fxPage = (p: Pen, k: number) => {
  const g = p.g, r = rnd(11);
  g.fillStyle = "#f3e6c4"; g.strokeStyle = INK; g.lineWidth = 7; g.beginPath(); g.moveTo(14, 16);
  for (let x = 14; x <= 242; x += 19) g.lineTo(x, 16 + (r() - 0.5) * 12);
  g.lineTo(242, 304); g.lineTo(14, 304); g.closePath(); g.fill(); g.stroke();
  lines(g, 34, 60, 180, 10, 22, 9);
  g.save(); g.translate(128, 190); g.rotate(-0.1); g.font = `italic 700 38px Georgia, serif`; g.textAlign = "center"; g.fillStyle = "#2a1a10"; g.globalAlpha = 0.9; g.fillText("Day ?", 0, 0); g.restore();
  void k;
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
/** sparkle burst, 256 x 256 */
export const fxSparkle = (p: Pen, t: number) => {
  const g = p.g; g.globalAlpha = 1 - t;
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2, r1 = 30 + t * 80, r2 = r1 + 26; g.strokeStyle = i % 2 ? "#ffd23a" : "#ffffff"; g.lineWidth = 10; g.lineCap = "round";
    g.beginPath(); g.moveTo(128 + Math.cos(a) * r1, 128 + Math.sin(a) * r1); g.lineTo(128 + Math.cos(a) * r2, 128 + Math.sin(a) * r2); g.stroke(); }
  g.globalAlpha = 1;
};
/** the explanation card, 900 x 1300: the Earth seen from above the North Pole, the ship sailing west around it while the
 *  sun stays put; a clock shows noon arriving a little later each day (about 80 seconds) */
export const fxGlobe = (p: Pen, k: number) => {
  const g = p.g; g.lineJoin = "round"; g.lineCap = "round";
  g.fillStyle = "#fbf4e2"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.roundRect(14, 14, 872, 1272, 46); g.fill(); g.stroke();
  outlineText(g, "SAILING WEST", 450, 92, 64, "#ffd23a");
  const cx = 450, cy = 470, R = 250;
  // sun (left) with rays
  const sx = 110, sy = 470; g.strokeStyle = "#f0a020"; g.lineWidth = 9; for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; g.beginPath(); g.moveTo(sx + Math.cos(a) * 62, sy + Math.sin(a) * 62); g.lineTo(sx + Math.cos(a) * 84, sy + Math.sin(a) * 84); g.stroke(); }
  g.fillStyle = "#ffd23a"; g.strokeStyle = INK; g.lineWidth = 8; g.beginPath(); g.arc(sx, sy, 52, 0, 7); g.fill(); g.stroke();
  // earth: day half facing the sun, night half away
  g.fillStyle = "#3a8fd8"; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
  g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 7); g.clip();
  const r = rnd(21); g.fillStyle = "#6fbf4a"; for (let i = 0; i < 9; i++) { const a = r() * 6.28, d = 60 + r() * 150; g.beginPath(); g.ellipse(cx + Math.cos(a) * d, cy + Math.sin(a) * d, 40 + r() * 60, 26 + r() * 40, r() * 3, 0, 7); g.fill(); }
  g.fillStyle = "rgba(20,30,70,0.42)"; g.fillRect(cx, cy - R, R, 2 * R); g.restore();
  g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.stroke();
  g.fillStyle = "#ffffff"; g.beginPath(); g.arc(cx, cy, 16, 0, 7); g.fill(); g.lineWidth = 5; g.stroke();
  // route ring + the little ship going west (clockwise seen from the North Pole... here drawn going round as k grows)
  g.strokeStyle = "rgba(200,50,46,0.85)"; g.lineWidth = 7; g.setLineDash([16, 14]); g.beginPath(); g.arc(cx, cy, R + 46, Math.PI, Math.PI + k * Math.PI * 2); g.stroke(); g.setLineDash([]);
  const a = Math.PI + k * Math.PI * 2, bx = cx + Math.cos(a) * (R + 46), by = cy + Math.sin(a) * (R + 46);
  g.save(); g.translate(bx, by); g.rotate(a + Math.PI / 2); g.fillStyle = "#8a5a32"; g.strokeStyle = INK; g.lineWidth = 5; g.beginPath(); g.moveTo(-26, 0); g.lineTo(26, 0); g.lineTo(16, 14); g.lineTo(-16, 14); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = "#f3ecda"; g.beginPath(); g.moveTo(0, -4); g.lineTo(0, -40); g.lineTo(20, -10); g.closePath(); g.fill(); g.stroke(); g.restore();
  // arrow "the ship follows the sun"
  outlineText(g, "← following the sun", 450, 845, 44, "#ffffff");
  // clock: noon comes a little later every day
  const kx = 450, ky = 1060, kr = 120, late = Math.min(1, k * 1.25) * 0.11;
  g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.arc(kx, ky, kr, 0, 7); g.fill(); g.stroke();
  for (let i = 0; i < 12; i++) { const a2 = (i / 12) * Math.PI * 2; g.lineWidth = i % 3 ? 4 : 8; g.beginPath(); g.moveTo(kx + Math.sin(a2) * (kr - 14), ky - Math.cos(a2) * (kr - 14)); g.lineTo(kx + Math.sin(a2) * (kr - 30), ky - Math.cos(a2) * (kr - 30)); g.stroke(); }
  const ah = late * 2; g.lineWidth = 9; g.beginPath(); g.moveTo(kx, ky); g.lineTo(kx + Math.sin(ah) * 78, ky - Math.cos(ah) * 78); g.stroke();
  g.strokeStyle = "#c8322e"; g.lineWidth = 6; g.beginPath(); g.moveTo(kx, ky); g.lineTo(kx + Math.sin(late * 24) * 104, ky - Math.cos(late * 24) * 104); g.stroke();
  outlineText(g, "NOON", kx, ky - kr - 34, 44, "#ffd23a");
  if (k > 0.35) outlineText(g, "+80 sec every day", kx, 1235, 48, "#ffffff");
};
/** the payoff card, 900 x 1300: the seconds add up day after day until they make one whole day */
export const fxDays = (p: Pen, k: number) => {
  const g = p.g; g.lineJoin = "round";
  g.fillStyle = "#fbf4e2"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.roundRect(14, 14, 872, 1272, 46); g.fill(); g.stroke();
  const days = Math.round(1080 * Math.min(1, k / 0.72)), secs = days * 80, hh = Math.floor(secs / 3600), mm = Math.floor((secs % 3600) / 60);
  outlineText(g, `DAY ${days.toLocaleString("en-US")}`, 450, 120, 76, "#ffffff");
  outlineText(g, "× 80 seconds", 450, 210, 52, "#ffd23a");
  // the hour bar filling to 24 h
  const fill = Math.min(1, secs / 86400);
  g.fillStyle = "#e9dcc0"; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.roundRect(90, 300, 720, 90, 45); g.fill(); g.stroke();
  g.save(); g.beginPath(); g.roundRect(95, 305, 710, 80, 40); g.clip(); g.fillStyle = fill >= 1 ? "#3fae4a" : "#f0a020"; g.fillRect(95, 305, 710 * fill, 80); g.restore();
  g.beginPath(); g.roundRect(90, 300, 720, 90, 45); g.stroke();
  outlineText(g, fill >= 1 ? "24 HOURS" : `${hh} h ${String(mm).padStart(2, "0")} min`, 450, 460, 64, "#ffffff");
  // two calendar pages: ship WEDNESDAY vs land THURSDAY, appearing at the end
  const show = Math.min(1, Math.max(0, (k - 0.74) / 0.12));
  if (show > 0) {
    g.globalAlpha = show;
    const cal = (x: number, top: string, word: string, col: string) => {
      g.fillStyle = "#ffffff"; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.roundRect(x - 180, 560, 360, 420, 30); g.fill(); g.stroke();
      g.fillStyle = col; g.beginPath(); g.roundRect(x - 180, 560, 360, 110, [30, 30, 0, 0]); g.fill(); g.stroke();
      outlineText(g, top, x, 615, 44, "#ffffff"); g.font = `900 64px "Arial Black", sans-serif`; g.fillStyle = INK; g.textAlign = "center"; g.fillText(word, x, 800);
      g.font = `700 40px "Arial Black", sans-serif`; g.fillText("July 1522", x, 900);
    };
    cal(250, "SHIP", "WED", "#2f5fb8"); cal(650, "LAND", "THU", "#c8322e");
    g.globalAlpha = 1;
  }
  if (k > 0.9) outlineText(g, "ONE DAY LOST!", 450, 1120, 84, "#ffd23a");
};

/** the blazing sun with pulsing rays, 512 x 512 */
export const fxSun = (p: Pen, k: number) => {
  const g = p.g; g.lineCap = "round";
  for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2 + k * 0.45, r1 = 150, r2 = 205 + 22 * Math.sin(k * Math.PI * 2 + i); g.strokeStyle = INK; g.lineWidth = 26; g.beginPath(); g.moveTo(256 + Math.cos(a) * r1, 256 + Math.sin(a) * r1); g.lineTo(256 + Math.cos(a) * r2, 256 + Math.sin(a) * r2); g.stroke();
    g.strokeStyle = "#ffb020"; g.lineWidth = 16; g.stroke(); }
  g.fillStyle = "#ffd23a"; g.strokeStyle = INK; g.lineWidth = 12; g.beginPath(); g.arc(256, 256, 130, 0, 7); g.fill(); g.stroke();
  g.fillStyle = "rgba(255,255,255,0.55)"; g.beginPath(); g.ellipse(215, 210, 40, 26, -0.6, 0, 7); g.fill();
};
