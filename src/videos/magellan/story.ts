// "I Woke Up as a Sailor Who Lost a Day" (Magellan-Elcano voyage). Timeline locked to the narration (30 fps).
import * as THREE from "three";
import { FrontOpts, Outfit } from "./toon_e";
import { who, Cam, Stage } from "./cast2";
import { fxBook, fxBookCover, fxPage, fxBubble, fxSun } from "./fx2";
import { FxPlace } from "../bridge/cast";
export const FPS = 30;
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night" | "overcast";
export type ShotDef = { id: number; a: number; b: number; light: Light; sunAz?: number; sunEl?: number };
// shot cut times in seconds (set from the narration's word times)
export const CUT = [0.0, 4.88, 6.64, 9.82, 11.24, 13.76, 15.36, 16.58, 18.62, 22.12, 25.72, 27.88, 30.81];
export const TOTAL = Math.round(CUT[CUT.length - 1] * FPS);
const LIGHT: [Light, number, number][] = [["day", 150, 30], ["day", 140, 40], ["day", 140, 40], ["day", 140, 34], ["overcast", 120, 40], ["day", 110, 30],
  ["night", 60, 38], ["day", 200, 14], ["day", 160, 55], ["day", 150, 24], ["day", 20, 14], ["day", 150, 24]];
export const SHOTS: ShotDef[] = LIGHT.map(([light, sunAz, sunEl], i) => ({ id: i + 1, a: Math.round(CUT[i] * FPS), b: Math.round(CUT[i + 1] * FPS), light, sunAz, sunEl }));
export const XFADE: Record<number, number> = {};
export const FLASHES = [Math.round(CUT[10] * FPS)];
/** shot-local seconds of key words (from the voice) */
export const KW = { tear: 3.3, thu: 2.4, puzzled: 0.3 };
const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
const eo = (u: number) => 1 - (1 - clamp01(u)) ** 3;
const eio = (u: number) => { const x = clamp01(u); return x < 0.5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; };
const L = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => [{ id: shotAt(f).id, alpha: 1 }];

// places
export const FLEET: V3 = [200, 0, 0];
export const CAB: V3 = [300, 0, 0];
export const CV: V3 = [-300, 0, 0];
export const SEC: V3 = [60, 30, 60];
const HULL_L = 8.2;
const topY = (z: number) => { const zn = z / HULL_L; return 2.3 + 0.75 * zn * zn; };
const deckY = (z: number) => topY(z) - 0.3;
const CASTLE_Y = 4.05;
const PIER_Y = 1.1;
/** the Victoria's gentle swell (shared by the ship and everyone standing on her) */
export const shipPose = (f: number) => { const t = f / FPS; return { heave: 0.07 * Math.sin(t * 1.15), pitch: 0.008 * Math.sin(t * 0.9 + 1), roll: 0.012 * Math.sin(t * 0.8) }; };
const hv = (f: number) => shipPose(f).heave;

// hero / sailor positions on the Victoria
export const HERO_P: V3 = [0.85, deckY(1.0), 1.0];
type CamK = { p0: V3; p1: V3; l0: V3; l1: V3; fov: number; fov1?: number; ease?: (u: number) => number; roll?: number; m?: V3; ml?: V3; mfov?: number; t0?: number; t1?: number };
const HF: V3 = [HERO_P[0], HERO_P[1] + 1.45, HERO_P[2]]; // hero face height
const CAMS: Record<number, CamK> = {
  // 1 HOOK: frame 0 already close on the hero + diary (the page is tearing), small push, then a crane up that reveals the battered ship at sea
  1: { p0: [HF[0] + 1.09, HF[1] + 0.09, HF[2] - 3.0], l0: [HF[0], HF[1] - 0.3, HF[2]], m: [HF[0] - 0.35, HF[1] - 0.02, HF[2] - 2.85], ml: [HF[0], HF[1] - 0.43, HF[2]], fov: 43, mfov: 41, t0: 0.5, t1: 0.62, p1: [11, 8.5, -16], l1: [0, 4.8, 0.5], fov1: 44 },
  // 2 the diary says Wednesday: close on the hero and the open diary on the pier
  2: { p0: [CV[0] - 0.11, PIER_Y + 1.45, CV[2] - 5.9], p1: [CV[0] - 0.43, PIER_Y + 1.38, CV[2] - 5.35], l0: [CV[0] - 0.75, PIER_Y + 1.02, CV[2] - 2.1], l1: [CV[0] - 0.75, PIER_Y + 1.02, CV[2] - 2.1], fov: 45 },
  // 3 on land everyone laughs: the official shouts Thursday, pan across the laughing locals
  3: { p0: [CV[0] + 2.2, PIER_Y + 1.95, CV[2] - 9.7], p1: [CV[0] + 0.1, PIER_Y + 1.5, CV[2] - 8.7], l0: [CV[0] + 0.95, PIER_Y + 1.4, CV[2] - 2.2], l1: [CV[0] + 0.95, PIER_Y + 1.35, CV[2] - 2.2], fov: 66 },
  // 4 the fleet leaves Spain: low glide over the water toward five ships
  4: { p0: [FLEET[0] + 16, 1.0, -34], p1: [FLEET[0] + 9, 2.4, -22], l0: [FLEET[0] + 1, 5, 8], l1: [FLEET[0] + 1, 5.5, 10], fov: 46 },
  // 5 three years later: the battered Victoria alone, a slow low orbit
  5: { p0: [-27, 1.8, 30], p1: [-34, 2.6, 15], l0: [0, 6.4, 0], l1: [0, 6.4, -1], fov: 50, ease: (u) => u },
  // 6 eighteen men: truck along the deck at eye height past the survivors
  6: { p0: [3.5, 5.3, -5.4], p1: [3.9, 5.6, -5.0], l0: [-0.3, 3.0, -1.8], l1: [-0.3, 3.0, -1.0], fov: 76, ease: (u) => u },
  // 7 where did the day go? Pigafetta's cabin, push in to the diary
  7: { p0: [CAB[0] + 1.9, 1.75, CAB[2] + 2.6], p1: [CAB[0] + 1.0, 1.42, CAB[2] + 1.45], l0: [CAB[0], 1.15, CAB[2] - 0.6], l1: [CAB[0], 1.02, CAB[2] - 0.55], fov: 42 },
  // 8 we sailed west chasing the sun: high behind the stern, the low sun ahead
  8: { p0: [7, 10, 24], p1: [3.5, 7.5, 15], l0: [-7, 3.2, -30], l1: [-4.5, 4.4, -30], fov: 50, ease: (u) => u },
  // 9 noon came a little later: low angle on the hero looking up at the sun sliding behind the rigging
  9: { p0: [HF[0] + 1.3, HF[1] - 0.45, HF[2] - 3.9], p1: [HF[0] + 1.05, HF[1] - 0.5, HF[2] - 3.55], l0: [HF[0] - 0.2, HF[1] + 0.12, HF[2] + 0.4], l1: [HF[0] - 0.25, HF[1] + 0.15, HF[2] + 0.4], fov: 52 },
  // 10 three years add up: close on the diary, pages fly away one after another
  10: { p0: [HF[0] + 1.02, HF[1] - 0.04, HF[2] - 3.0], p1: [HF[0] + 0.84, HF[1] - 0.12, HF[2] - 2.68], l0: [HF[0], HF[1] - 0.3, HF[2]], l1: [HF[0], HF[1] - 0.3, HF[2]], fov: 43 },
  // 11 we outran the sun: in front of the bow looking back, the sun behind the ship
  11: { p0: [9, 3.6, -27], p1: [5, 6.0, -21], l0: [0, 5.2, 3], l1: [0, 5.5, 3], fov: 50, ease: eio },
  // 12 ending: the hero laughs and waves on deck, small slow orbit
  12: { p0: [1.9, HF[1] + 0.2, HF[2] - 3.6], p1: [1.0, HF[1] + 0.35, HF[2] - 3.85], l0: [HF[0], HF[1] - 0.15, HF[2]], l1: [HF[0], HF[1] - 0.1, HF[2]], fov: 38, ease: (u) => u },
};
const onShip = (id: number) => id === 1 || id === 6 || id === 9 || id === 10 || id === 12;
export const HOOK = 1.1; // seconds of the opening pull-back
export const OTS = { swing: 0.82, front: 1.14 }; // shot 2: read over his shoulder, then whip round to his face
export const camAt = (id: number, f: number): { pos: V3; look: V3; fov: number; roll: number } => {
  if (id === 2) {
    const s2 = SHOTS[1], lt = (f - s2.a) / FPS, k = Math.min(1, Math.max(0, (lt - OTS.swing) / (OTS.front - OTS.swing))), e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
    const push = Math.min(1, lt / OTS.swing), drift = Math.max(0, lt - OTS.front), hx = CV[0] - 0.75, hz = CV[2] - 2.1;
    const th0 = 0.30 - 0.05 * push, th1 = -(Math.PI + 0.10 + 0.05 * drift), th = th0 + (th1 - th0) * e; // 0 = straight behind him
    const r = (3.7 - 0.18 * push) * (1 - e) + (3.3 - 0.25 * drift) * e, mix = (a: number, b: number) => a + (b - a) * e;
    return { pos: [hx + r * Math.sin(th), PIER_Y + mix(1.78 - 0.04 * push, 1.4), hz + r * Math.cos(th)], look: [hx + mix(0.14, 0), PIER_Y + mix(1.3, 1.02), hz + mix(-0.30, 0)], fov: mix(44, 45), roll: 0 };
  }
  const s = SHOTS[id - 1], c = CAMS[id], u = (f - s.a) / (s.b - s.a), dy = onShip(id) ? hv(f) * 0.6 : 0;
  if (c.m && c.ml) { // three-stage move: push in to m, hold, then move on to p1
    const t0 = c.t0 ?? 0.4, t1 = c.t1 ?? 0.6, mf = c.mfov ?? c.fov;
    const [p, l, fv] = u < t0 ? [L(c.p0, c.m, eio(u / t0)), L(c.l0, c.ml, eio(u / t0)), c.fov + (mf - c.fov) * eio(u / t0)] as const
      : u < t1 ? [c.m, c.ml, mf] as const : [L(c.m, c.p1, eio((u - t1) / (1 - t1))), L(c.ml, c.l1, eio((u - t1) / (1 - t1))), mf + ((c.fov1 ?? c.fov) - mf) * eio((u - t1) / (1 - t1))] as const;
    const lt = (f - s.a) / FPS;
    if (id === 1 && lt < HOOK) { // whip back from his face: fast at first, settling softly into the full figure
      const e = 1 - Math.pow(1 - Math.max(0, lt) / HOOK, 3), near: V3 = [HF[0] + 0.55, HF[1] - 0.02, HF[2] - 1.82], nl: V3 = [HF[0], HF[1] - 0.17, HF[2]];
      const hp = L(near, p, e), hl = L(nl, l, e);
      return { pos: [hp[0], hp[1] + dy, hp[2]], look: [hl[0], hl[1] + dy, hl[2]], fov: 43 + (fv - 43) * e, roll: -0.05 * (1 - e) };
    }
    return { pos: [p[0], p[1] + dy, p[2]], look: [l[0], l[1] + dy, l[2]], fov: fv, roll: 0 };
  }
  const k = (c.ease ?? eo)(u);
  const p = L(c.p0, c.p1, k), l = L(c.l0, c.l1, k);
  return { pos: [p[0], p[1] + dy, p[2]], look: [l[0], l[1] + dy, l[2]], fov: c.fov + ((c.fov1 ?? c.fov) - c.fov) * k, roll: 0 };
};
export type Dof = { f: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { cInf: 14, focus: () => [HF[0], HF[1] - 0.2, HF[2]] }, { cInf: 16, focus: () => [CV[0] - 0.75, PIER_Y + 1.3, CV[2] - 2.1] }, { cInf: 10, focus: () => [CV[0] + 0.9, PIER_Y + 1.5, CV[2] - 2.4] },
  { cInf: 6, focus: () => [FLEET[0], 5, 8] }, { cInf: 5, focus: () => [0, 4, 0] }, { cInf: 12 }, { cInf: 16, focus: () => [CAB[0], 1.1, CAB[2] - 0.6] },
  { cInf: 4, focus: () => [0, 4, 0] }, { cInf: 10, focus: () => [HF[0], HF[1], HF[2]] }, { cInf: 16, focus: () => [HF[0], HF[1] - 0.3, HF[2]] }, { cInf: 4, focus: () => [0, 4, 0] }, { cInf: 18, focus: () => [HF[0], HF[1], HF[2]] },
].map((d, i) => ({ f: Math.round(CUT[i] * FPS), ...d, cInf: 0 })); // no blur anywhere (owner rule)
export const dofAt = (f: number) => { let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++; const d = DOF[i]; return { cInf: d.cInf, focus: d.focus }; };

// ---- the cast (original IFVERSE designs) ----
const SKIN = "#ffe2c2";
export const HERO_S: Outfit = { jacket: "#4f8fd8", pants: "#c8b48a", boots: "#5a3a22", hat: "stocking", cap: "#c8322e", skin: SKIN, belt: "#6a4024" } as Outfit;
const SK = ["#c99067", "#f0c8a0", "#b57a52", "#ecd0b6", "#d8a070", "#a8693f"];
const SJ = ["#b8a888", "#8a9a7a", "#a87a5a", "#7a8aa8", "#c9b08a", "#9a8a7a"];
const SC = ["#c8322e", "#2f5fb8", "#3f8a4a", "#d9a636", "#7a4a8a", "#e8e0cc"];
const SAILORS: Outfit[] = Array.from({ length: 18 }, (_, i) => ({ jacket: SJ[i % 6], pants: ["#7a6a52", "#5a5a6a", "#8a7a5a"][i % 3], boots: "#4a3020", hat: i % 3 === 2 ? "hair" : "stocking",
  cap: SC[(i * 5) % 6], hair: ["#2a1e16", "#5a3420", "#1b1b24", "#8a5a32"][i % 4], skin: SK[i % 6], belt: "#5a3a1e", beard: i % 4 === 1 ? ["#3a2618", "#5a3a20", "#2a1e16"][i % 3] : undefined } as Outfit));
const ELCANO: Outfit = { jacket: "#6a2a3a", pants: "#3a3040", boots: "#2a1e16", hat: "brim", cap: "#2a2a30", skin: "#f0c8a0", beard: "#3a2618", moustache: "#3a2618", belt: "#d9a636" } as Outfit;
const PIGAFETTA: Outfit = { jacket: "#2a3a5a", pants: "#2a2a35", boots: "#2a1e16", hat: "beret", cap: "#1d1d24", skin: "#f5d2b0", moustache: "#4a2e1c", belt: "#8a6a3a" } as Outfit;
const OFFICIAL: Outfit = { jacket: "#8a2e2a", pants: "#3a3a3a", boots: "#2a1e16", hat: "brim", cap: "#2a3a2a", feather: "#f4f0e6", skin: "#e8b890", moustache: "#2a1a12", build: "stout", belt: "#d9a636" } as Outfit;

const haJ = (lt: number, sd = 0) => Math.round((0.3 + 0.7 * Math.abs(Math.sin(Math.PI * (lt * 3.1 + sd)))) * 4) / 4;
const haT = (lt: number, sd = 0) => Math.round(0.07 * Math.sin(Math.PI * (lt * 3.1 + sd) * 2) * 40) / 40;
const grip = (hm: number) => Math.round(975 - hm / 0.00216); // canvas y of the fists, hm metres above the soles
const fo = (o: Partial<FrontOpts>): FrontOpts => ({ mode: "stand", expr: "neutral", look: 0, blink: false, lift: 70, ...o } as FrontOpts);
const fx = (out: Stage, f: FxPlace) => out.fx.push(f);
const q = (v: number, n = 30) => Math.round(v * n) / n;
export const stageAt = (id: number, t: number, cam: Cam): Stage => {
  const out: Stage = { places: [], fx: [] }; const f = Math.round(t * FPS), s = SHOTS[id - 1], lt = (f - s.a) / FPS, dur = (s.b - s.a) / FPS, u = lt / dur;
  const blink = (f % 75) < 3, h = hv(f);
  const toward = (x: number, y: number, z: number, d: number): V3 => { const v = new THREE.Vector3(cam.pos.x - x, 0, cam.pos.z - z).normalize(); return [x + v.x * d, y, z + v.z * d]; };
  const sun = (x: number, y: number, z: number, w: number) => fx(out, { key: `sun|${q((lt * 0.6) % 1, 16)}`, cw: 512, ch: 512, draw: (p) => fxSun(p, (lt * 0.6) % 1), x, y, z, w, h: w });
  const [hx, hy, hz] = HERO_P;
  const book = (word?: string) => { const [bx, by, bz] = toward(hx, hy + h + 1.0, hz, 0.12); fx(out, { key: `book${word ?? ""}`, cw: 512, ch: 384, draw: (p) => fxBookCover(p), x: bx, y: by, z: bz, w: 0.46, h: 0.345 }); };
  if (id === 1 || id === 10 || id === 12) { // the hero with Pigafetta's diary in both hands
    const laugh = id === 12 && lt > 0.35, wave = id === 12 && lt > 1.0;
    const expr = id === 1 ? (lt < 0.75 || lt >= KW.tear ? "shock" : "nervous") : id === 10 ? (u < 0.7 ? "shock" : "grin") : laugh ? "laugh" : "grin";
    who(out, cam, 0, HERO_S, hx, hy + h, hz, fo({ expr, blink: laugh || id === 1 ? false : blink,
      grip: wave ? undefined : grip(1.0), wave: wave ? 0.5 + 0.5 * Math.sin(lt * 9) : undefined, headTilt: laugh ? 0.04 + haT(lt) : 0, jaw: laugh ? haJ(lt) : 1 }));
    if (!wave) book();
    if (id === 1) { // a page shivers in the wind from frame 0, tears out on "lost an entire day" and flies away
      for (let i = 0; i < 6; i++) { // frame 0: the days burst out of the diary and whirl away
        const k = 0.12 + lt / (0.75 + 0.06 * i); if (k >= 1) continue;
        const [ax, ay, az] = toward(hx, hy + h + 1.0, hz, 0.16), side = i % 2 ? 1 : -1, row = Math.floor(i / 2);
        fx(out, { key: `burst${i}|${q(k, 30)}`, cw: 256, ch: 320, draw: (p) => fxPage(p, k), x: ax + side * (0.2 + k * k * (1.9 + 0.2 * row)), y: ay - 0.2 + row * 0.2 + k * (0.45 + 0.35 * row), z: az - 0.08 - k * 0.35, w: 0.15 + k * 0.1, h: 0.19 + k * 0.12, rot: side * (0.22 + 0.45 * Math.sin(k * 5 + i)) }); // stays upright so the words read
      }
      const early = lt < KW.tear, k0 = early ? 0 : Math.min(1, (lt - KW.tear) / 1.6), k = k0 * k0 * 0.6 + k0 * 0.4, [bx, by, bz] = toward(hx, hy + h + 1.05, hz, 0.14);
      const px = early ? bx - 0.31 : bx - 0.05 - k * k * 2.2, py = early ? by + 0.04 + 0.02 * Math.sin(lt * 9) : by + 0.04 + k * 1.3 + 0.2 * Math.sin(k * 9);
      if (!early && k < 1) fx(out, { key: `page|${q(k, 24)}`, cw: 256, ch: 320, draw: (p) => fxPage(p, k), x: px, y: py, z: bz - 0.05 - (early ? 0 : k * 0.5), w: 0.21 + (early ? 0 : k * 0.17), h: 0.26 + (early ? 0 : k * 0.21), rot: early ? 0.25 + 0.15 * Math.sin(lt * 8) : 0.25 + k * 5 });
      for (let i = 0; i < 6; i++) { const [x, z] = [[-1.2, -1.8], [-1.5, -3.6], [-1.4, 2.6], [-1.55, -0.1], [-0.6, -4.6], [-1.4, 4.3]][i];
        who(out, cam, 40 + i, SAILORS[i], x, deckY(z) + h, z, fo({ expr: i % 2 ? "pained" : "neutral", look: 0.3, blink: (f + i * 11) % 80 < 3 })); }
    }
    if (id === 10) for (let i = 0; i < 9; i++) { // three years of days fly out of the diary, faster and faster
      const t0 = 0.15 + 0.42 * Math.pow(i, 0.85); if (lt < t0) continue; const k = Math.min(1, (lt - t0) / 1.1); if (k >= 1) continue;
      const [bx, by, bz] = toward(hx, hy + h + 1.05, hz, 0.16), side = i % 2 ? 1 : -1;
      fx(out, { key: `pg${i}|${q(k, 24)}`, cw: 256, ch: 320, draw: (p) => fxPage(p, k), x: bx + side * (0.34 + Math.sqrt(k) * 0.75), y: by - 0.02 + k * k * 1.15, z: bz - 0.05 - k * 0.4, w: 0.24 + k * 0.1, h: 0.3 + k * 0.12, rot: side * (0.2 + k * 4) });
    }
  }
  if (id === 5) { // a few tired figures on the deck of the lone ship
    for (let i = 0; i < 5; i++) { const [x, z] = [[-1.2, -2.2], [1.3, -0.8], [-0.4, 1.6], [1.1, 2.4], [-1.5, -4.6]][i]; who(out, cam, 40 + i, SAILORS[i + 3], x, deckY(z) + h, z, fo({ expr: "pained" })); }
  }
  if (id === 6) { // the eighteen survivors on deck
    for (let i = 0; i < 18; i++) { const row = i % 3, x = [-1.35, -0.4, 0.55][row] + (Math.floor(i / 3) % 2 ? 0.2 : 0), z = -4.4 + Math.floor(i / 3) * 1.25 + row * 0.25;
      who(out, cam, 40 + i, i === 7 ? HERO_S : SAILORS[i], x, deckY(z) + h, z, fo({ expr: (["pained", "nervous", "neutral", "pained", "smile_closed", "nervous"] as const)[i % 6], look: (i % 3 - 1) * 0.4, blink: (f + i * 7) % 90 < 3, lift: 60 + (i % 4) * 10 })); }
  }
  if (id === 7) { // Pigafetta stops writing: where did the day go?
    who(out, cam, 60, PIGAFETTA, CAB[0], 0, CAB[2] - 0.78, fo({ expr: "nervous", look: 0, blink: (f % 75) < 3, grip: grip(0.97), reach: [379, grip(1.03)], reachL: [240, grip(0.98)], reachE: [447, grip(0.95)], reachLE: [158, grip(0.95)] }));
    { const w = Math.sin((f / 30) * 11) * 0.012; // his fingers close round the quill, in front of the shaft
      fx(out, { key: "quillFist", cw: 128, ch: 128, draw: (p) => { const g = p.g; g.lineJoin = g.lineCap = "round"; g.fillStyle = "#f2d2ae"; g.strokeStyle = "#1d0a22"; g.lineWidth = 9;
        g.beginPath(); g.ellipse(64, 68, 46, 40, -0.25, 0, Math.PI * 2); g.fill(); g.stroke(); g.lineWidth = 6;
        for (const y of [62, 82]) { g.beginPath(); g.moveTo(34, y + 4); g.quadraticCurveTo(58, y - 6, 80, y + 2); g.stroke(); }
        g.beginPath(); g.ellipse(70, 42, 30, 15, -0.55, 0, Math.PI * 2); g.fill(); g.stroke(); }, x: CAB[0] + 0.213 + w * 0.5, y: 1.084, z: CAB[2] - 0.71, w: 0.14, h: 0.14 }); }
  }
  if (id === 2 || id === 3) { // the pier at Cape Verde: the diary says Wednesday, the town laughs: Thursday!
    const reading = id === 2 && lt < (OTS.swing + OTS.front) / 2; // camera still behind him
    who(out, cam, 0, HERO_S, CV[0] - 0.75, PIER_Y, CV[2] - 2.1, fo({ expr: id === 2 ? "nervous" : "shock", look: 0.5, blink: false, grip: grip(1.0), back: reading, reach: reading ? [552, grip(1.04)] : undefined }));
    if (reading) fx(out, { key: "bookWed2", cw: 512, ch: 384, draw: (p) => fxBook(p, "Wednesday", undefined, false), x: CV[0] - 0.75 + 0.18, y: PIER_Y + 1.08, z: CV[2] - 2.1 - 0.36, w: 0.64, h: 0.48 });
    else { const [bx, by, bz] = toward(CV[0] - 0.75, PIER_Y + 1.0, CV[2] - 2.1, 0.12); fx(out, { key: "bookCover", cw: 512, ch: 384, draw: (p) => fxBookCover(p), x: bx, y: by, z: bz, w: 0.5, h: 0.375 }); }
    const shout = id === 3 && lt > KW.thu;
    who(out, cam, 70, OFFICIAL, CV[0] + 0.75, PIER_Y, CV[2] - 2.5, fo({ expr: id === 3 ? (shout ? "laugh" : "grin") : "smile", look: -0.5, blink: id === 3 ? false : (f + 17) % 75 < 3, headTilt: shout ? haT(lt) : 0, jaw: shout ? haJ(lt) : 1, wave: id === 3 && !shout ? 0.7 : undefined }));
    for (let i = 0; i < 3; i++) { const lx = CV[0] + 1.55 + i * 0.52, lz = CV[2] - 2.2 + (i % 2) * 0.5;
      who(out, cam, 71 + i, SAILORS[12 + i], lx, PIER_Y, lz, fo(id === 3 ? { expr: "laugh", blink: false, headTilt: haT(lt, i * 0.3), jaw: haJ(lt, i * 0.37), look: -0.5 } : { expr: "smile", look: -0.3, blink: (f + i * 13) % 80 < 3 })); }
    if (id === 3 && lt > KW.thu - 0.25) { const pop = Math.min(1, (lt - KW.thu + 0.25) / 0.18); fx(out, { key: "bubThu", cw: 512, ch: 320, draw: (p) => fxBubble(p, "THURSDAY!", "#fff3b0", 1), x: CV[0] + 0.75, y: PIER_Y + 2.12, z: CV[2] - 2.45, w: 1.0 * pop, h: 0.625 * pop }); }
  }
  if (id === 8) sun(0, 13, -75, 16);
  if (id === 9) { // looking up at the sun: every noon it sits a little further west
    who(out, cam, 0, HERO_S, hx, hy + h, hz, fo({ expr: u < 0.5 ? "nervous" : "grin", look: -0.3, blink: (f % 75) < 3 }));
    for (let i = 0; i < 3; i++) { const [x, z] = [[-1.85, 0.9], [-1.35, 3.5], [-0.9, 5.0]][i]; who(out, cam, 40 + i, SAILORS[i + 2], x, deckY(z) + h, z, fo({ expr: "nervous", look: 0.3, blink: (f + i * 11) % 80 < 3 })); }
    sun(hx - 0.6 - 1.6 * smooth(u), hy + 4.6, hz + 6.5, 1.9);
  }
  if (id === 11) sun(-4, 15, 70, 18);
  return out;
};
