// "I Woke Up as a Roman Builder" (Roman concrete self-healing). Timeline locked to the narration (voice_slow, 30 fps).
import * as THREE from "three";
import { fxBurst, fxStars } from "../bridge/toon";
import { FrontOpts, Outfit } from "./toon_e";
import { HERO, BOSS, WORKERS, who, puff, lumps, Cam, Stage } from "./cast2";
import { fxCrack, fxRain, fxChunk, fxSection } from "./fx2";
import { FxPlace } from "../bridge/cast";
export const FPS = 30;
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night" | "overcast";
export type ShotDef = { id: number; a: number; b: number; light: Light; sunAz?: number; sunEl?: number; era?: "build" | "done" | "today" };
const sh = (id: number, a: number, b: number, light: Light, era: ShotDef["era"] = "build", sunAz = 55, sunEl = 32): ShotDef => ({ id, a, b, light, era, sunAz, sunEl });
// v2 (lively voice): shot cut times from the narration; shots 4, 5, 7, 17 are dropped (zero length) so ids keep their meaning
export const CUT = [0.0, 1.8, 3.8, 4.933, 6.8, 8.4, 9.667, 11.5, 13.567, 15.233, 17.133, 20.267, 23.0, 27.567, 30.2, 35.03];
export const ORDER = [1, 6, 2, 3, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20];
export const CTA_AT = 2.0; // shot-20-local seconds where "Comment" starts
const DEF: Record<number, [Light, ShotDef["era"], number, number]> = {
  1: ["day", "build", 145, 32], 2: ["day", "build", 145, 32], 3: ["day", "build", 145, 40], 4: ["day", "build", 145, 26], 5: ["day", "build", 145, 30], 6: ["day", "build", 145, 32],
  7: ["day", "build", 145, 32], 8: ["day", "build", 145, 32], 9: ["day", "build", 145, 32], 10: ["golden", "build", 140, 16], 11: ["golden", "build", 150, 18], 12: ["overcast", "done", 60, 50],
  13: ["night", "done", 55, 32], 14: ["night", "done", 55, 32], 15: ["day", "done", 145, 40], 16: ["day", "done", 145, 40], 17: ["overcast", "today", 40, 45], 18: ["golden", "today", 145, 30],
  19: ["day", "today", 60, 40], 20: ["golden", "done", 140, 16],
};
const SPAN: Record<number, [number, number]> = {};
ORDER.forEach((id, i) => { SPAN[id] = [Math.round(CUT[i] * 30), Math.round(CUT[i + 1] * 30)]; });
export const SHOTS: ShotDef[] = Array.from({ length: 20 }, (_, i) => { const id = i + 1, [l, e, az, el] = DEF[id], [a, b] = SPAN[id] ?? [0, 0]; return sh(id, a, b, l, e, az, el); });
export const TOTAL = Math.round(CUT[CUT.length - 1] * 30);
export const XFADE: Record<number, number> = { 12: 10 };
export const FLASHES = [SHOTS[17].a];
export const FLASH_AT = SHOTS[17].a;
const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
const eo = (u: number) => 1 - (1 - clamp01(u)) ** 3;
const L = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) { const x = XFADE[s.id]; if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }]; }
  return [{ id: shotAt(f).id, alpha: 1 }];
};
/** how much of the dome is built (0..1) */
export const domeAt = (id: number, f: number) => {
  if (id < 11) return 0.45;
  if (id === 11) { const u = clamp01((f - SHOTS[10].a - 10) / Math.max(30, SHOTS[10].b - SHOTS[10].a - 25)); return 0.45 + 0.55 * Math.floor(u * 6) / 6 + (u >= 1 ? 0.0001 : 0); }
  if (id === 20) return 1;
  return 1;
};
export const HERO_AT: V3 = [-1.3, 0, 3.4], BOSS_AT: V3 = [-0.15, 0, 5.3];
const CRACK_AT: V3 = [-14.15, 8.2, -61.1], CRACK_N: V3 = [-0.857, 0, 0.514];
const crackOut = (d: number): V3 => [CRACK_AT[0] + CRACK_N[0] * d, CRACK_AT[1], CRACK_AT[2] + CRACK_N[2] * d];
const SEC: V3 = [60, 3.0, 60];
type CamK = { p0: V3; p1: V3; l0: V3; l1: V3; fov: number; ease?: (u: number) => number };
const CAMS: Record<number, CamK> = {
  1: { p0: [-0.95, 0.98, 8.8], p1: [-1.2, 1.1, 7.1], l0: [-1.0, 1.6, 3.4], l1: [-1.2, 1.46, 3.4], fov: 46, ease: (t: number) => 1 - Math.pow(1 - clamp01(t), 3) },
  2: { p0: [-0.55, 1.3, 10.6], p1: [-0.6, 1.4, 9.6], l0: [-0.15, 1.3, 4.2], l1: [-0.3, 1.35, 4.3], fov: 51 },
  3: { p0: [-0.55, 1.75, 8.8], p1: [-0.45, 1.6, 8.2], l0: [-0.3, 0.9, 3.0], l1: [-0.25, 0.86, 3.0], fov: 42, ease: smooth },
  4: { p0: [-0.9, 1.55, 6.3], p1: [-1.1, 1.6, 5.4], l0: [-1.3, 1.55, 3.4], l1: [-1.3, 1.55, 3.4], fov: 34 },
  5: { p0: [1.0, 0.6, 9.0], p1: [2.0, 7.5, 14.0], l0: [3.0, 5.0, -72], l1: [4.0, 14.0, -72], fov: 44, ease: smooth },
  6: { p0: [0.4, 1.3, 12.5], p1: [0.2, 1.3, 10.8], l0: [0.9, 2.3, 3.4], l1: [0.8, 2.3, 3.4], fov: 48, ease: smooth },
  7: { p0: [0.1, 1.2, 1.4], p1: [0.05, 1.3, 0.4], l0: [0.05, 1.9, -5], l1: [0.05, 2.2, -5], fov: 40 },
  8: { p0: [-1.6, 1.45, 5.0], p1: [-1.45, 1.45, 4.1], l0: [0, 1.35, -1.6], l1: [0, 1.35, -1.6], fov: 44 },
  9: { p0: [0.25, 1.45, 9.8], p1: [0.15, 1.48, 9.2], l0: [-0.15, 1.24, 5.3], l1: [-0.15, 1.28, 5.3], fov: 38, ease: smooth },
  10: { p0: [-1.15, 1.45, 7.6], p1: [-1.25, 1.48, 7.1], l0: [-1.3, 1.24, 3.4], l1: [-1.3, 1.28, 3.4], fov: 40 },
  11: { p0: [-0.4, 1.45, 8.4], p1: [-2.3, 2.2, 12.5], l0: [-1.6, 1.5, 0], l1: [3, 14, -72], fov: 46, ease: smooth },
  12: { p0: [-25, 6.0, -44], p1: crackOut(5.0), l0: [-15.2, 8.1, -60.5], l1: CRACK_AT, fov: 40, ease: smooth },
  13: { p0: [2.6, 1.3, -12.5], p1: [2.7, 1.5, -14.0], l0: [4.2, 3.0, -40], l1: [4.2, 4.6, -40], fov: 50 },
  14: { p0: crackOut(4.2), p1: crackOut(2.9), l0: CRACK_AT, l1: CRACK_AT, fov: 40, ease: smooth },
  15: { p0: [SEC[0], SEC[1], SEC[2] + 6.0], p1: [SEC[0], SEC[1], SEC[2] + 5.4], l0: SEC, l1: SEC, fov: 40, ease: smooth },
  16: { p0: [SEC[0] + 0.05, SEC[1] + 0.1, SEC[2] + 5.3], p1: [SEC[0], SEC[1], SEC[2] + 4.5], l0: [SEC[0], SEC[1] + 0.1, SEC[2]], l1: [SEC[0], SEC[1], SEC[2]], fov: 40, ease: smooth },
  17: { p0: [293, 1.0, 14], p1: [295, 1.3, 11], l0: [300, 5.5, 0], l1: [300, 4.5, 0], fov: 46, ease: smooth },
  18: { p0: [4, 30, -4], p1: [4, 1.7, -12], l0: [4, 20, -72], l1: [4, 11, -72], fov: 46, ease: (t: number) => smooth(clamp01(t * 1.5)) },
  19: { p0: [-299.95, 1.5, 4.3], p1: [-300.0, 1.5, 3.5], l0: [-300, 1.25, -1.0], l1: [-300, 1.3, -1.0], fov: 44 },
  20: { p0: [-1.15, 1.45, 7.7], p1: [-1.25, 1.48, 7.2], l0: [-1.3, 1.24, 3.4], l1: [-1.3, 1.28, 3.4], fov: 40 },
};
export const camAt = (id: number, f: number): { pos: V3; look: V3; fov: number; roll: number } => {
  const s = SHOTS[id - 1], c = CAMS[id], u = clamp01((f - s.a) / (s.b - s.a));
  // steady glide with soft ends: no lurch after a cut, no dead stop before the next one
  const k = c.ease === smooth ? 0.3 * u + 0.7 * smooth(u) : 0.65 * u + 0.35 * smooth(u);
  return { pos: L(c.p0, c.p1, k), look: L(c.l0, c.l1, k), fov: c.fov, roll: 0 };
};
export type Dof = { f: number; cInf: number; focus?: (f: number) => V3 };
const DOFK: Record<number, [number, (() => V3) | undefined]> = {
  1: [10, () => [-1.3, 1.5, 3.4]], 2: [13, () => [-0.7, 1.5, 4.3]], 3: [16, () => [1.2, 0.4, 3.0]], 6: [0, undefined], 8: [9, () => [0, 1.5, -1.6]], 9: [16, () => [-0.15, 1.6, 5.3]],
  10: [18, () => [-1.3, 1.6, 3.4]], 11: [6, () => [-1.3, 1.5, 3.4]], 12: [6, () => CRACK_AT], 13: [6, () => [4, 1.6, -22]], 14: [12, () => CRACK_AT], 15: [14, () => SEC], 16: [14, () => SEC],
  18: [0, undefined], 19: [14, () => [-300, 1.5, -2.0]], 20: [16, () => [-1.3, 1.5, 3.4]],
};
export const DOF: Dof[] = ORDER.map((id) => ({ f: SHOTS[id - 1].a, cInf: DOFK[id][0], focus: DOFK[id][1] }));
export const dofAt = (f: number) => { let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++; const d = DOF[i]; return { cInf: d.cInf, focus: d.focus }; };

// ---- the cast ----
const TOURISTS: Outfit[] = [
  { jacket: "#e8483c", pants: "#3b5a8a", boots: "#f2f2f2", hat: "cap", cap: "#2a2a2a" },
  { jacket: "#2fa36b", pants: "#2c3e66", boots: "#f2f2f2", hat: "hair", hair: "#e0b04a", skin: "#f5c9a0" },
  { jacket: "#f2c230", pants: "#3b5a8a", boots: "#333333", hat: "hair", hair: "#1b1b24", skin: "#c99067" },
  { jacket: "#7a5cc0", pants: "#c8b89a", boots: "#f2f2f2", hat: "cap", cap: "#e8483c", skin: "#ecd0b6" },
  { jacket: "#ffffff", pants: "#2c3e66", boots: "#333333", hat: "hair", hair: "#6a3a1e" },
  { jacket: "#e07a2c", pants: "#3b5a8a", boots: "#f2f2f2", hat: "hair", hair: "#2a1e16", skin: "#ecd0b6" },
];
const SCIENTIST: Outfit = { jacket: "#f7f7f4", pants: "#3a4a6a", boots: "#2a2a2a", hat: "hair", hair: "#3a2a20", skin: "#c99067", buttons: "#9aa6b8" };
const fo = (o: Partial<FrontOpts>): FrontOpts => ({ mode: "stand", expr: "neutral", look: 0, blink: false, lift: 70, ...o } as FrontOpts);
const fx = (out: Stage, f: FxPlace) => out.fx.push(f);
const tossPhase = (t: number) => (t * 0.9 + 0.3) % 1; // frame 0 already mid-throw: lumps and steam in the air
export const stageAt = (id: number, t: number, cam: Cam): Stage => {
  const out: Stage = { places: [], fx: [] }; const f = Math.round(t * FPS), s = SHOTS[id - 1], lt = (f - s.a) / FPS;
  const [hx, hy, hz] = HERO_AT, blink = (f % 75) < 3;
  const era = s.era ?? "build";
  if (era === "build") {
    WORKERS.forEach((o, i) => who(out, cam, 10 + i, o, -6 + i * 3.2, 0, -12 - (i % 2) * 4, fo({ mode: i % 2 ? "march" : "stand", phase: (t * 0.8 + i * .3) % 1 })));
    WORKERS.forEach((o, i) => who(out, cam, 30 + i, o, -12 + i * 7.5, 0, -30 - (i % 3) * 3, fo({ mode: "march", phase: (t * 0.9 + i * .37) % 1 })));
    for (let i = 0; i < 3; i++) { const p = ((t * 0.35 + i / 3) % 1); puff(out, "s" + i, p, 1.0 + i * .4 - .4, 0.8 + p * 1.6, 3.0, 0.45 + p * 0.7); }
  }
  const toss = (key: string) => {
    const ph = tossPhase(t);
    who(out, cam, 0, HERO, hx, hy, hz, fo({ expr: ph < .5 ? "grin" : "laugh", look: 0.4, blink, lift: ph < .5 ? 60 + ph * 120 : 120, wave: ph < .5 ? ph * 2 : undefined }));
    if (ph > .15) { const k = (ph - .15) / .85; lumps(out, key, hx + .45 + k * 1.6, 1.35 + Math.sin(k * Math.PI) * .8 - k * .9, hz - k * .3, 0.5); puff(out, key + "t", k, hx + .3 + k * 1.4, 1.2 + Math.sin(k * Math.PI) * .7 - k * .8, hz - k * .3 + .05, 0.35 + k * .4); }
  };
  switch (id) {
    case 1: { // hook: worried from frame 0, two workers gaping up at the dome behind him
      who(out, cam, 0, HERO, hx, hy, hz, fo({ expr: lt < 0.9 ? "shock" : "nervous", look: lt < 0.9 ? 0 : 0.5, blink: lt > 1.2 && blink, lift: lt < 0.9 ? 150 : 70 }));
      who(out, cam, 2, WORKERS[1], hx + 0.95, 0, hz - 2.6, fo({ expr: "shock", look: -0.5, lift: 150 }));
      break; }
    case 2: { const k = smooth(lt / 0.3);
      who(out, cam, 0, HERO, hx, hy, hz, fo({ expr: "nervous", look: 0.6, lift: 70 }));
      who(out, cam, 1, BOSS, BOSS_AT[0] + (1 - k) * 1.1, 0, BOSS_AT[2], fo({ mode: k < 1 ? "march" : "stand", phase: (t * 2) % 1, expr: k < 1 ? "stern" : "shock", look: -0.7, lift: k < 1 ? 60 : 150 }));
      break; }
    case 3: { // the hero is SEEN throwing the hot lime into the pit: one lump at a time, leaving his hand
      const c = (lt * 1.25) % 1, x = -1.02, z = 3.0;
      who(out, cam, 0, HERO, x, 0, z, fo({ expr: c < .5 ? "grin" : "laugh", look: 0.7, blink, lift: c < .5 ? 60 + c * 120 : 120, wave: c < .5 ? c * 2 : undefined }));
      const k = Math.max(0, (c - 0.25) / 0.75); lumps(out, "c", x + 0.45 + k * 0.95, 1.15 + Math.sin(k * Math.PI) * 0.45 - k * 0.65, z + 0.1 + k * 0.2, 0.34); if (k > 0.75) puff(out, "b", (k - 0.75) / 0.25, x + 1.4, 0.55, z + 0.35, 0.55);
      break; }
    case 4: who(out, cam, 0, HERO, hx, hy, hz, fo({ expr: lt < 0.4 ? "grin" : "laugh", blink, headTilt: 0.08 })); break;
    case 5: case 11: toss("d"); break;
    case 6: WORKERS.slice(0, 3).forEach((o, i) => who(out, cam, 40 + i, o, -0.22 + i * 0.88, 0, 5.4 - (i % 2) * 0.45, fo({ mode: "stand", expr: "shock", look: 0.2, headTilt: -0.05 }))); break;
    case 7: case 8: {
      const bob = (f % 12) < 6;
      const ppl: [Outfit, number, number][] = id === 7 ? [[WORKERS[0], -0.45, -4.2], [WORKERS[2], 0.55, -4.5]] : [[WORKERS[0], -1.0, -1.2], [WORKERS[1], -0.33, -1.7], [WORKERS[3], 0.36, -1.4], [WORKERS[2], 1.05, -1.9]];
      ppl.forEach(([o, x, z], i) => who(out, cam, 20 + i, o, x, 0, z, fo({ expr: "laugh", look: x > 0 ? -0.3 : 0.3, lift: (bob !== (i % 2 === 0)) ? 150 : 125, headTilt: (bob ? 0.1 : 0.03) * (i % 2 ? -1 : 1) })));
      break; }
    case 9: { const talk = Math.floor(lt * 6) % 2 === 0;
      who(out, cam, 1, BOSS, BOSS_AT[0], 0, BOSS_AT[2], fo({ expr: lt > 1.9 ? (talk ? "laugh" : "grin") : (talk ? "yell" : "stern"), look: -0.6, lift: talk ? 150 : 110 }));
      break; }
    case 10: who(out, cam, 0, HERO, hx, hy, hz, fo({ expr: "stern", look: 0, blink: lt > 0.9 && lt < 1.0 })); break;
    case 12: fx(out, { key: `crack2|${Math.round(clamp01(lt / 1.6) * 20)}`, cw: 512, ch: 512, draw: (p) => fxCrack(p, 0.25 + 0.75 * clamp01(lt / 1.6), 0), x: crackOut(0.15)[0], y: CRACK_AT[1], z: crackOut(0.15)[2], w: 6.0, h: 6.0 }); break;
    case 13: {
      [...WORKERS, BOSS, HERO].forEach((o, i) => who(out, cam, 50 + i, o, 1.6 + i * 0.63, 0, -21.5 - (i % 2) * .8, fo({ expr: i === 5 ? "smile_closed" : "nervous", look: (i - 2.5) * 0.12, lift: 60 })));
      fx(out, { key: "crack|20", cw: 512, ch: 512, draw: (p) => fxCrack(p, 1, 0), x: crackOut(0.15)[0], y: CRACK_AT[1], z: crackOut(0.15)[2], w: 2.2, h: 2.2 });
      break; }
    case 14: { const heal = clamp01((lt - 0.35) / 1.0);
      fx(out, { key: `crack|h${Math.round(heal * 24)}`, cw: 512, ch: 512, draw: (p) => fxCrack(p, 1, heal), x: crackOut(0.15)[0], y: CRACK_AT[1], z: crackOut(0.15)[2], w: 2.2, h: 2.2 });
      break; }
    case 15: case 16: { const u = clamp01((f - SHOTS[14].a) / (SHOTS[15].b - SHOTS[14].a - 20)), q = Math.round(u * 160) / 160;
      fx(out, { key: `sec|${q}`, cw: 720, ch: 1200, draw: (p) => fxSection(p, q), x: SEC[0], y: SEC[1], z: SEC[2], w: 2.7, h: 4.5 });
      break; }
    case 17: for (let i = 0; i < 6; i++) { const k = ((lt * 0.9 + i * 0.17) % 1); fx(out, { key: `chunk|${i % 3}`, cw: 128, ch: 128, draw: (p) => fxChunk(p, i % 3), x: 298.5 + (i % 3) * 1.4, y: 8.5 - k * 8.3, z: 1.4, w: 0.45 + (i % 2) * .2, h: 0.45 + (i % 2) * .2, rot: k * 6 + i });
      if (k > 0.85) puff(out, "dust" + i, (k - .85) / .15, 298.5 + (i % 3) * 1.4, 0.4, 1.5, 1.0); }
      fx(out, { key: "crack|p20", cw: 512, ch: 512, draw: (p) => fxCrack(p, 1, 0), x: 300, y: 5.5, z: 1.32, w: 2.4, h: 4.5 });
      break;
    case 18: TOURISTS.slice(0, 4).forEach((o, i) => who(out, cam, 60 + i, o, 2.2 + i * 1.2, 0, -24 - (i % 3) * 1.5, fo({ expr: i % 2 ? "smile" : "grin", look: (i - 2.5) * 0.1, wave: i % 3 === 0 ? 0.6 : undefined, blink: (f + i * 13) % 90 < 3 }))); break;
    case 19: { const fig = lt > 1.9;
      who(out, cam, 2, SCIENTIST, -299.45, 0, -0.75, fo({ expr: fig ? "laugh" : "nervous", look: fig ? 0 : 0.5, lift: fig ? 150 : 70, blink }));
      break; }
    case 20: { const wv = lt > CTA_AT; who(out, cam, 0, HERO, hx, hy, hz, fo({ expr: lt < 0.8 ? "grin" : "laugh", blink: false, headTilt: 0.06, wave: wv ? 0.5 + 0.5 * Math.sin(lt * 9) : undefined })); break; }
  }
  // rain at night: streak cards in front of the lens
  if (s.light === "night") {
    const fw = new THREE.Vector3(0, 1, 0).cross(cam.right).normalize();
    for (let i = 0; i < 8; i++) { const d = 2.2 + i * 1.3, c = cam.pos.clone().addScaledVector(fw, d).addScaledVector(cam.right, ((i % 3) - 1) * d * 0.25);
      fx(out, { key: `rain|${(f + i) % 4}`, cw: 512, ch: 1024, draw: (p) => fxRain(p, (f + i) % 4), x: c.x, y: c.y + 0.2 - ((f * 0.9 + i * 0.37) % 1) * 0.3, z: c.z, w: d * 0.9, h: d * 1.8, soft: true }); }
  }
  return out;
};
