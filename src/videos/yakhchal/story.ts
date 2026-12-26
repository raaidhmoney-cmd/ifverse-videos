// "I Woke Up as a Persian Ice Maker" (the yakhchal). Timeline locked to the narration (30 fps).
import * as THREE from "three";
import { FrontOpts, Outfit } from "./toon_e";
import { who, Cam, Stage } from "./cast2";
import { fxIce, fxNoPower, fxHeat, fxBowl, fxSun, fxCalendar, fxMeasure, fxItem } from "./fx2";
import { FxPlace } from "../bridge/cast";
export const FPS = 30;
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night" | "overcast";
export type ShotDef = { id: number; a: number; b: number; light: Light; sunAz?: number; sunEl?: number };
export const CUT = [0.0, 2.18, 4.44, 8.12, 10.88, 13.54, 16.42, 17.58, 19.38, 20.7, 23.04, 26.65, 28.03, 34.39, 37.08];
/** shot-local seconds of key words (from the voice): July! in shot 2, electricity in shot 3 */
export const JULY = 1.66, NOPOW = 3.0, KCUP = 2.35, WBOWL = 5.2;
export const TOTAL = Math.round(CUT[CUT.length - 1] * FPS);
const LIGHT: [Light, number, number][] = [["day", 150, 58], ["day", 140, 55], ["day", 110, 50], ["night", 40, 38], ["night", 40, 38], ["night", 60, 38], ["day", 100, 18],
  ["day", 120, 60], ["day", 140, 45], ["day", 150, 45], ["day", 130, 50], ["day", 160, 55], ["day", 130, 50], ["day", 150, 45]];
export const SHOTS: ShotDef[] = LIGHT.map(([light, sunAz, sunEl], i) => ({ id: i + 1, a: Math.round(CUT[i] * FPS), b: Math.round(CUT[i + 1] * FPS), light, sunAz, sunEl }));
export const FLASHES = [Math.round(CUT[12] * FPS)];
const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
const eo = (u: number) => 1 - (1 - clamp01(u)) ** 3;
const eio = (u: number) => { const x = clamp01(u); return x < 0.5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; };
const L = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => [{ id: shotAt(f).id, alpha: 1 }];
export const EXTERIOR = [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14];
export const POOL: V3 = [120, 0, 0];
export const PIT: V3 = [1300, 0, 0];
export const TOWN: V3 = [-40, 0, -10];
const SEC: V3 = [60, 30, 60];
export const MIX: V3 = [8, 0, -17];
const sec = (i: number): V3 => [SEC[0] + i * 30, SEC[1], SEC[2]];
/** how frozen the pool is (0 water .. 1 ice) */
export const freezeAt = (id: number, f: number) => (id === 6 ? smooth((f / FPS - CUT[5] - 0.2) / (CUT[6] - CUT[5] - 0.5)) : id === 7 ? 1 : 0);
/** how many ice blocks are stacked in the pit */
export const iceIn = (id: number, f: number) => (id === 8 ? Math.round(30 + 60 * smooth((f / FPS - CUT[7]) / (CUT[8] - CUT[7]))) : 90);

// hero spots
const HD: V3 = [-2.2, 0, -16.5];                    // in front of the dome
const HP: V3 = [POOL[0] + 20.2, 0, POOL[2] - 3.0];   // by the pool, at the sluice
const HS: V3 = [TOWN[0] + 27.4, 0, TOWN[2] - 7.5];   // summer table
/** places where characters stand: kept free of grass so feet read on the ground [x, z, radius] */
export const FEET: [number, number, number][] = [[-2.2, -16.5, 2.5], [-7, -12, 3.5], [-13.4, -17.5, 4], [0, -18, 3], [0, -24, 3], [8, -17, 3], [-40 + 27.4, -17.5, 4]];
type CamK = { p0: V3; p1: V3; l0: V3; l1: V3; fov: number; fov1?: number; ease?: (u: number) => number };
const CAMS: Record<number, CamK> = {
  1: { p0: [HD[0] + 1.3, 1.25, HD[2] - 3.4], p1: [HD[0] + 0.5, 1.45, HD[2] - 1.9], l0: [HD[0] + 0.1, 1.75, HD[2] + 1], l1: [HD[0], 1.3, HD[2]], fov: 50, fov1: 40, ease: eio },
  2: { p0: [HS[0] + 2.5, 1.2, HS[2] - 4.6], p1: [HS[0] + 1.9, 1.5, HS[2] - 3.6], l0: [HS[0] + 1.6, 1.45, HS[2] + 0.2], l1: [HS[0] + 1.6, 1.5, HS[2] + 0.2], fov: 40 },
  3: { p0: [HD[0] + 2.3, 1.5, HD[2] - 4.4], p1: [HD[0] + 1.7, 1.45, HD[2] - 3.5], l0: [HD[0] - 1.9, 1.35, HD[2] + 1.8], l1: [HD[0] - 1.5, 1.35, HD[2] + 1.4], fov: 48 },
  4: { p0: [HP[0] + 1.6, 0.9, HP[2] - 5.6], p1: [HP[0] + 1.0, 1.0, HP[2] - 4.6], l0: [HP[0] - 1.0, 7.5, HP[2] + 8], l1: [HP[0] - 0.8, 6.6, HP[2] + 8], fov: 54, ease: eio },
  5: { p0: [HP[0] + 3.4, 1.15, HP[2] - 4.4], p1: [HP[0] + 1.1, 1.6, HP[2] - 3.4], l0: [HP[0] + 0.3, 1.0, HP[2] + 0.6], l1: [HP[0] - 0.3, 0.85, HP[2] + 1.6], fov: 46 },
  6: { p0: [HP[0] - 1.6, 1.3, HP[2] - 3.9], p1: [HP[0] - 0.8, 1.5, HP[2] - 3.1], l0: [HP[0] - 0.2, 1.0, HP[2] + 0.6], l1: [HP[0] + 0.05, 1.1, HP[2] + 0.4], fov: 44, ease: (u) => u },
  7: { p0: [POOL[0] + 12.2, 1.3, POOL[2] - 10.0], p1: [POOL[0] + 11.6, 1.35, POOL[2] - 8.9], l0: [POOL[0] + 11.4, 1.0, POOL[2] - 2.9], l1: [POOL[0] + 11.4, 1.05, POOL[2] - 2.9], fov: 50 },
  8: { p0: [PIT[0] + 3.4, 5.8, PIT[2] - 3.6], p1: [PIT[0] + 2.2, 3.6, PIT[2] - 2.5], l0: [PIT[0] - 0.3, -6.2, PIT[2] + 0.4], l1: [PIT[0] - 0.2, -6.4, PIT[2] + 0.3], fov: 52 },
  9: { p0: [6, 1.2, -24], p1: [12, 9, -34], l0: [-2, 2.5, -8], l1: [0, 6.8, 0], fov: 46, ease: eio },
  10: { p0: [-11.0, 1.9, -12.0], p1: [-9.8, 1.9, -12.2], l0: [-2.1, 1.9, -12.1], l1: [-2.1, 1.9, -12.2], fov: 50 },
  11: { p0: [MIX[0] - 0.3, 1.75, MIX[2] - 5.6], p1: [MIX[0] - 0.1, 1.6, MIX[2] - 4.6], l0: [MIX[0], 0.78, MIX[2]], l1: [MIX[0], 0.76, MIX[2]], fov: 46 },
  12: { p0: [-14, 2.0, -30], p1: [-18, 4.0, -28], l0: [0, 8, 0], l1: [0, 8.5, 0], fov: 50, ease: (u) => u },
  13: { p0: [HS[0] - 2.8, 1.5, HS[2] - 5.4], p1: [HS[0] - 0.6, 1.45, HS[2] - 4.0], l0: [HS[0] + 0.6, 1.2, HS[2]], l1: [HS[0] + 0.5, 1.2, HS[2]], fov: 42 },
  14: { p0: [HS[0] - 0.8, 1.4, HS[2] - 2.7], p1: [HS[0] - 0.15, 1.45, HS[2] - 2.4], l0: [HS[0] - 0.1, 1.3, HS[2]], l1: [HS[0] - 0.1, 1.32, HS[2]], fov: 42, ease: (u) => u },
};
/** multi-key camera moves [u, pos, look, fov] (one continuous move per shot) */
const KEYS: Record<number, [number, V3, V3, number][]> = {
  1: [ // HOOK: frame 0 on the steaming ice + face, push in, then crane up to reveal the desert
    [0.0, [HD[0] + 0.55, 1.1, HD[2] - 2.05], [HD[0] - 0.02, 1.3, HD[2]], 40],
    [0.42, [HD[0] + 0.3, 1.28, HD[2] - 1.55], [HD[0], 1.36, HD[2]], 38],
    [1.0, [HD[0] + 2.4, 3.9, HD[2] - 6.8], [HD[0] - 0.4, 1.6, HD[2] + 2.5], 54]],
  4: [ // "But I have a plan": on his face, then tilt up the giant wall to the winter stars
    [0.0, [HP[0] + 1.9, 1.3, HP[2] - 2.9], [HP[0], 1.3, HP[2]], 42],
    [0.38, [HP[0] + 1.05, 1.25, HP[2] - 3.3], [HP[0], 1.35, HP[2]], 42],
    [1.0, [HP[0] + 1.5, 1.0, HP[2] - 7.6], [HP[0] - 0.9, 5.0, HP[2] + 8], 58]], // pulls back while tilting so he stays whole under the stars
  13: [ // payoff: hero -> the king gets his ice -> the doubters get dessert
    [0.0, [HS[0] + 0.8, 1.45, HS[2] - 5.4], [HS[0] + 0.8, 1.3, HS[2] - 0.6], 52],
    [0.3, [HS[0] + 1.5, 1.5, HS[2] - 3.5], [HS[0] + 1.5, 1.35, HS[2] - 0.8], 38],
    [0.6, [HS[0] + 1.6, 1.5, HS[2] - 3.3], [HS[0] + 1.6, 1.35, HS[2] - 0.8], 37],
    [0.8, [HS[0] - 0.2, 1.5, HS[2] - 5.4], [HS[0] - 2.0, 1.2, HS[2] - 1.5], 58],
    [1.0, [HS[0] - 0.5, 1.45, HS[2] - 4.8], [HS[0] - 1.73, 1.2, HS[2] - 1.5], 57]],
};
export const camAt = (id: number, f: number): { pos: V3; look: V3; fov: number; roll: number } => {
  const s = SHOTS[id - 1], c = CAMS[id], w = clamp01((f - s.a) / (s.b - s.a));
  // steady glide with soft ends
  const k = 0.65 * w + 0.35 * smooth(w);
  const K = KEYS[id];
  if (K) {
    const u = Math.min(1, Math.max(0, (f - s.a) / (s.b - s.a)));
    let i = 0; while (i < K.length - 2 && u > K[i + 1][0]) i++;
    const v = eio(Math.min(1, (u - K[i][0]) / (K[i + 1][0] - K[i][0])));
    return { pos: L(K[i][1], K[i + 1][1], v), look: L(K[i][2], K[i + 1][2], v), fov: K[i][3] + (K[i + 1][3] - K[i][3]) * v, roll: 0 };
  }
  const p = L(c.p0, c.p1, k), l = L(c.l0, c.l1, k);
  return { pos: p, look: l, fov: c.fov + ((c.fov1 ?? c.fov) - c.fov) * k, roll: 0 };
};
export type Dof = { f: number; cInf: number; focus?: (f: number) => V3 };
export const DOF: Dof[] = [
  { cInf: 12, focus: () => [HD[0], 1.3, HD[2]] }, { cInf: 14 }, { cInf: 7, focus: () => [HD[0], 1.25, HD[2]] }, { cInf: 4 }, { cInf: 10 }, { cInf: 12 }, { cInf: 14 },
  { cInf: 8 }, { cInf: 6 }, { cInf: 14 }, { cInf: 14 }, { cInf: 6 }, { cInf: 14 }, { cInf: 18, focus: () => [HS[0], 1.3, HS[2]] },
].map((d, i) => ({ f: Math.round(CUT[i] * FPS), ...d } as Dof));
export const dofAt = (f: number) => { let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++; const d = DOF[i]; return { cInf: d.cInf, focus: d.focus }; };

// ---- the cast (original IFVERSE designs) ----
const HERO_P: Outfit = { jacket: "#4f8fd8", pants: "#f1ead8", boots: "#7a4a2a", hat: "hair", hair: "#5a3420", skin: "#ffe2c2", belt: "#d9a636" } as Outfit;
const BOSS: Outfit = { jacket: "#6a2a8a", pants: "#efe3c8", boots: "#4a2a1a", hat: "crown", cap: "#5a1f74", skin: "#e8b890", moustache: "#4a2e1c", build: "stout", belt: "#d9a636" } as Outfit;
const SK = ["#c99067", "#e8b890", "#b57a52", "#d8a070"], SJ = ["#c9a46a", "#7a9a6a", "#a8604a", "#6a7aa8"];
const WORK: Outfit[] = [0, 1, 2, 3, 4, 5].map((i) => ({ jacket: SJ[i % 4], pants: "#e9dcc0", boots: "#5a3a22", hat: "hair", hair: ["#1b1b24", "#2a1e16", "#3a2618"][i % 3], skin: SK[i % 4], belt: "#7a4a2a", beard: undefined } as Outfit));
const haJ = (lt: number, sd = 0) => Math.round((0.3 + 0.7 * Math.abs(Math.sin(Math.PI * (lt * 3.1 + sd)))) * 4) / 4;
const haT = (lt: number, sd = 0) => Math.round(0.07 * Math.sin(Math.PI * (lt * 3.1 + sd) * 2) * 40) / 40;
const grip = (hm: number) => Math.round(975 - hm / 0.00216);
const fo = (o: Partial<FrontOpts>): FrontOpts => ({ mode: "stand", expr: "neutral", look: 0, blink: false, lift: 70, ...o } as FrontOpts);
const fx = (out: Stage, f: FxPlace) => out.fx.push(f);
const q = (v: number, n = 30) => Math.round(v * n) / n;
export const stageAt = (id: number, t: number, cam: Cam): Stage => {
  const out: Stage = { places: [], fx: [] }; const f = Math.round(t * FPS), s = SHOTS[id - 1], lt = (f - s.a) / FPS, dur = (s.b - s.a) / FPS, u = lt / dur;
  const blink = (f % 75) < 3;
  const toward = (x: number, y: number, z: number, d: number): V3 => { const v = new THREE.Vector3(cam.pos.x - x, 0, cam.pos.z - z).normalize(); return [x + v.x * d, y, z + v.z * d]; };
  const ice = (x: number, y: number, z: number, w: number, steam: number, skin = "#ffe2c2") => { const [bx, by, bz] = toward(x, y, z, 0.13); fx(out, { key: `ice|${q(steam, 12)}|${skin}`, cw: 384, ch: 384, draw: (p) => fxIce(p, steam, skin), x: bx, y: by, z: bz, w, h: w }); };
  if (id === 1 || id === 3) { // hero in the blazing sun with a steaming block of ice
    who(out, cam, 0, HERO_P, HD[0], 0, HD[2], fo({ expr: id === 1 ? (u < 0.4 ? "shock" : "nervous") : "nervous", blink: id === 1 && u < 0.35 ? false : blink, grip: grip(0.95), headTilt: id === 3 ? 0.06 * Math.sin(lt * 6) : 0 }));
    ice(HD[0], 1.0, HD[2], 0.42, (lt * 2) % 1);
    if (id === 1 || id === 3) fx(out, { key: `sun|${q((lt * 0.8) % 1, 16)}`, cw: 512, ch: 512, draw: (p) => fxSun(p, (lt * 0.8) % 1), x: HD[0] - (id === 3 ? 3.2 : 1.3), y: id === 3 ? 4.2 : 3.45, z: HD[2] + 6, w: id === 3 ? 3.2 : 1.9, h: id === 3 ? 3.2 : 1.9 });
    for (let i = 0; i < 3; i++) who(out, cam, 10 + i, WORK[i], id === 3 ? HD[0] - [1.45, 2.42, 3.12][i] : HD[0] - 4 - i * 2.2, 0, id === 3 ? HD[2] + 1.5 + (i % 2) * 0.5 : HD[2] + 4 + i * 1.5, fo(id === 3 ? { expr: "laugh", blink: false, headTilt: haT(lt, i * 0.3), jaw: haJ(lt, i * 0.37), look: 0.6 } : { expr: "nervous", look: 0.5, blink: (f + i * 9) % 80 < 3 }));
    if (id === 3 && lt > NOPOW) { const pop = Math.min(1, (lt - NOPOW) / 0.15); const [bx, by, bz] = toward(HD[0] - 0.45, 1.9, HD[2], 0.2); fx(out, { key: "nopower", cw: 384, ch: 384, draw: (p) => fxNoPower(p), x: bx, y: by, z: bz, w: 0.5 * pop, h: 0.5 * pop }); }
  }
  if (id === 2 || id === 13 || id === 14) { // the king (and later the summer feast under the awning)
    const feast = id >= 13, kcup = id === 14 || (id === 13 && lt > KCUP), laugh = feast && kcup;
    who(out, cam, 1, BOSS, HS[0] + 1.6, 0, HS[2] - 0.9, fo({ expr: feast ? (laugh ? "laugh" : "grin") : "stern", look: -0.4, blink: laugh ? false : blink, wave: undefined, headTilt: laugh ? haT(lt, 0.3) : 0, jaw: laugh ? haJ(lt, 0.3) : 1, grip: feast ? (kcup ? grip(0.8) : undefined) : id === 2 && lt > JULY ? grip(1.0) : undefined }));
    if (id === 2 && lt > JULY) { const pop = Math.min(1, (lt - JULY) / 0.12), [bx, by, bz] = toward(HS[0] + 1.6, 1.0, HS[2] - 0.9, 0.14); fx(out, { key: "calJuly", cw: 384, ch: 384, draw: (p) => fxCalendar(p, BOSS.skin), x: bx, y: by, z: bz, w: 0.42 * pop, h: 0.42 * pop }); }
    if (feast) {
      const wave = id === 14 && lt > 0.7;
      who(out, cam, 0, HERO_P, HS[0], 0, HS[2], fo({ expr: lt > 0.3 ? "laugh" : "grin", blink: false, headTilt: haT(lt), jaw: lt > 0.3 ? haJ(lt) : 1, grip: wave ? undefined : grip(0.85), wave: wave ? 0.5 + 0.5 * Math.sin(lt * 9) : undefined }));
      for (let i = 0; i < 3; i++) { const got = id === 14 || lt > WBOWL;
        const wx = HS[0] - 1.25 - i * 0.78, wz = HS[2] - 1.0 - (i % 2) * 0.5 - i * 0.1;
        who(out, cam, 10 + i, WORK[i + 2], wx, 0, wz, fo(got ? { expr: "laugh", blink: false, headTilt: haT(lt, i * 0.3), jaw: haJ(lt, i * 0.37), grip: grip(0.85) } : { expr: lt > WBOWL - 1.6 ? "nervous" : "smile", look: 0.4, blink: (f + i * 9) % 80 < 3 }));
        if (!got) continue;
        const [bx, by, bz] = toward(wx, 0.9, wz, 0.13); fx(out, { key: `bowl${i % 2}|${i}`, cw: 256, ch: 256, draw: (p) => fxBowl(p, i % 2, WORK[i + 2].skin), x: bx, y: by, z: bz, w: 0.3, h: 0.3 }); }
      if (!wave) { const [bx, by, bz] = toward(HS[0], 0.9, HS[2], 0.13); fx(out, { key: "bowl0", cw: 256, ch: 256, draw: (p) => fxBowl(p, 0), x: bx, y: by, z: bz, w: 0.32, h: 0.32 }); }
      if (kcup) { const [bx, by, bz] = toward(HS[0] + 1.6, 0.87, HS[2] - 0.9, 0.13); fx(out, { key: "cup", cw: 256, ch: 256, draw: (p) => fxBowl(p, 2, BOSS.skin), x: bx, y: by, z: bz, w: 0.42, h: 0.42 }); }
    }
  }
  if (id === 5 || id === 6) { // night at the pool: the hero lifts the sluice, then shivers while the water freezes
    const shiver = id === 6 ? 0.03 * Math.sin(lt * 40) : 0;
    who(out, cam, 0, HERO_P, HP[0] + shiver, 0, HP[2], fo({ expr: id === 5 ? "smile" : u > 0.6 ? "grin" : "nervous", blink: id === 6 ? false : blink, grip: undefined, headTilt: id === 6 ? shiver * 2 : 0 }));
  }
  if (id === 8 || id === 9) { // workers carry ice blocks
    for (let i = 0; i < (id === 8 ? 2 : 2); i++) {
      const [x, z] = id === 8 ? [[PIT[0] - 3.2, PIT[2] - 5.6], [PIT[0] + 3.0, PIT[2] - 5.8]][i] : [[-3.2, -18 + i * 1.6 - (u * 2.6) % 1.6], [3.0, -21 + i * 1.6 - (u * 2.6) % 1.6]][i % 2];
      const zz = id === 9 ? -14.2 - i * 1.6 + u * 1.5 : z;
      who(out, cam, 10 + i, WORK[i], id === 9 ? (i % 2 ? 1.2 : -1.2) : x, 0, zz, fo({ mode: id === 9 ? "march" : "stand", phase: (lt * 1.2 + i * 0.25) % 1, expr: "pained", grip: grip(0.95), lift: 40, blink: (f + i * 7) % 80 < 3 }));
      ice(id === 9 ? (i % 2 ? 1.2 : -1.2) : x, 0.97, zz, 0.36, 0.5, WORK[i].skin);
    }
  }
  if (id === 4) who(out, cam, 0, HERO_P, HP[0], 0, HP[2], fo({ expr: lt < 1.2 ? "grin" : "smile", blink }));
  if (id === 7) { // dawn: the pool is solid ice; the crew lifts out blocks
    for (let i = 0; i < 3; i++) { const x = POOL[0] + 8.5 + i * 1.9, z = POOL[2] - 2.9 - (i % 2) * 0.4; who(out, cam, 10 + i, WORK[i], x, 0, z, fo({ expr: i === 1 ? "pained" : "grin", grip: grip(0.95), blink: (f + i * 9) % 80 < 3 })); ice(x, 0.97, z, 0.36, 0.3, WORK[i].skin); }
    who(out, cam, 0, HERO_P, POOL[0] + 14.2, 0, POOL[2] - 3.2, fo({ expr: "grin", grip: grip(0.95), blink }));
    ice(POOL[0] + 14.2, 0.97, POOL[2] - 3.2, 0.38, 0.3);
  }
  if (id === 10) { // the hero in the thick doorway; a measuring arrow shows the wall
    who(out, cam, 0, HERO_P, -2.75, 0, -13.3, fo({ expr: "shock", blink: false, wave: 0.6 }));
    const k = smooth(lt / 0.8); fx(out, { key: `measure|${q(k, 12)}`, cw: 768, ch: 256, draw: (p) => fxMeasure(p, k), x: -2.3, y: 3.1, z: -11.5, w: 2.1, h: 0.7 });
  }
  if (id === 11) { // the recipe: the hero stirs the mud while each ingredient pops in beside the trough
    who(out, cam, 0, HERO_P, MIX[0], 0, MIX[2] + 0.9, fo({ expr: "grin", blink, headTilt: 0.03 * Math.sin(lt * 5) }));
    const spots: [number, number][] = [[-0.54, -0.68], [0, -0.68], [0.54, -0.68], [-0.45, -1.75], [0.02, -1.75], [0.47, -1.75]];
    for (let i = 0; i < 6; i++) { const t0 = [0.06, 0.52, 1.14, 1.72, 2.22, 3.1][i]; if (lt < t0) continue; const pop = Math.min(1, (lt - t0) / 0.18), bounce = 1 + 0.12 * Math.sin(Math.min(1, (lt - t0) / 0.35) * Math.PI);
      const [dx, dz] = spots[i], sz = (i === 5 ? 0.48 : 0.38) * pop * bounce; fx(out, { key: `item${i}`, cw: 256, ch: 256, draw: (p) => fxItem(p, i), x: MIX[0] + dx, y: sz * ([236, 220, 228, 220, 200, 236][i] / 256 - 0.5) + 0.012, z: MIX[2] + dz, w: sz, h: sz }); }
  }
  if (id === 12) { const k = (lt * 1.2) % 1; for (let i = 0; i < 3; i++) fx(out, { key: `heat|${q((k + i / 3) % 1, 20)}`, cw: 512, ch: 512, draw: (p) => fxHeat(p, (k + i / 3) % 1), x: -11.4 + i * 2.6, y: 6.6 + i * 1.7, z: -10 + i * 0.6, w: 5.4, h: 5.4 }); }
  return out;
};
