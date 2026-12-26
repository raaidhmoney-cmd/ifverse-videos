// "I Woke Up as an Egyptian Worker" (wet sand under the sledge). Timeline locked to the narration (30 fps).
import * as THREE from "three";
import { Outfit, fxStars } from "../bridge/toon";
import { FrontOpts } from "./toon_e";
import { HERO, WORKERS, who, puff, Cam, Stage } from "./cast2";
import { fxWater, fxWet, statueFace, fxJar, fxCastle, fxJarHeld } from "./fx2";
import { FxPlace } from "../bridge/cast";
export const FPS = 30;
export type V3 = [number, number, number];
export type Light = "day" | "golden" | "night" | "overcast";
export type ShotDef = { id: number; a: number; b: number; light: Light; sunAz?: number; sunEl?: number; era?: string };
// shot cut times in seconds (set from the narration's word times)
export const CUT = [0.0, 5.48, 8.32, 9.58, 10.74, 13.0, 16.44, 18.94, 25.28, 28.36, 29.94, 32.16, 38.51];
export const TOTAL = Math.round(CUT[CUT.length - 1] * FPS);
const LIGHT: [Light, number, number][] = [["day", 145, 30], ["day", 140, 30], ["day", 150, 30], ["day", 150, 28], ["day", 120, 30], ["day", 95, 26], ["day", 100, 26], ["day", 60, 40], ["night", 40, 38], ["night", 40, 38], ["day", 60, 40], ["day", 150, 24]];
export const SHOTS: ShotDef[] = LIGHT.map(([light, sunAz, sunEl], i) => ({ id: i + 1, a: Math.round(CUT[i] * FPS), b: Math.round(CUT[i + 1] * FPS), light, sunAz, sunEl }));
export const XFADE: Record<number, number> = { 10: 8 };
export const FLASHES = [Math.round(CUT[8] * FPS)];
export const FLASH_AT = FLASHES[0];
const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
const eo = (u: number) => 1 - (1 - clamp01(u)) ** 3;
const L = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) { const x = XFADE[s.id]; if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }]; }
  return [{ id: shotAt(f).id, alpha: 1 }];
};
/** the sledge creeps toward -z; it jumps ahead smoothly while it slides on wet sand (shot 7) */
export const pourAt = (id: number) => [1, 2, 3, 5, 7].includes(id);
export const sledAt = (f: number) => { const t = f / FPS; return -0.3 * t - 1.6 * smooth((t - CUT[6]) / (CUT[7] - CUT[6])); };
/** dry-sand pile in front of the left runner: grows in shot 6, flattened from shot 7 */
export const moundAt = (id: number, f: number) => id === 6 ? 0.1 + 0.85 * smooth((f / FPS - CUT[5]) / (CUT[6] - CUT[5])) : id < 6 ? 0.08 : 0;
const z0 = (f: number) => sledAt(f);
const SEC: V3 = [60, 3.0, 60];
export const HX = 0.9, HY = 0.47, HZ = -3.15; // hero on the sledge's front plank, relative to the sledge
type CamK = { p0: V3; p1: V3; l0: V3; l1: V3; fov: number; rel?: boolean; ease?: (u: number) => number };
const CAMS: Record<number, CamK> = {
  1: { p0: [1.55, 1.05, -6.3], p1: [3.6, 3.4, -10.5], l0: [0.75, 2.2, -2.2], l1: [0.4, 3.4, -1.0], fov: 46, rel: true, ease: smooth },
  2: { p0: [2.5, 1.55, -18.9], p1: [2.3, 1.5, -18.0], l0: [0.35, 1.35, -11.5], l1: [0.35, 1.3, -11], fov: 38, rel: true },
  3: { p0: [3.4, 1.55, -8.4], p1: [3.0, 1.5, -7.6], l0: [0.9, 1.25, -3.8], l1: [0.9, 1.15, -3.9], fov: 40, rel: true },
  4: { p0: [1.7, 1.95, -6.0], p1: [1.5, 1.95, -5.4], l0: [HX, 1.85, HZ], l1: [HX, 1.9, HZ], fov: 32, rel: true },
  5: { p0: [3.9, 1.4, -6.8], p1: [3.7, 1.45, -6.0], l0: [3.0, 1.45, -1.3], l1: [3.0, 1.5, -1.3], fov: 38, rel: true },
  6: { p0: [-3.7, 0.75, -7.6], p1: [-3.2, 0.7, -6.9], l0: [-1.5, 0.4, -3.9], l1: [-1.5, 0.38, -3.9], fov: 40, rel: true },
  7: { p0: [3.3, 1.05, -7.3], p1: [2.9, 1.0, -6.6], l0: [0.95, 0.85, -3.6], l1: [0.95, 0.85, -3.6], fov: 48, rel: true },
  8: { p0: [1.55, 1.9, -5.7], p1: [4.2, 3.6, -11.5], l0: [HX, 1.6, HZ], l1: [0.4, 1.4, -9.0], fov: 38, rel: true, ease: smooth },
  9: { p0: [301.8, 1.6, 3.4], p1: [301.0, 1.85, 1.9], l0: [300.2, 2.3, -4], l1: [300.6, 2.25, -4], fov: 46, ease: smooth },
  10: { p0: [301.25, 2.1, -0.9], p1: [301.25, 2.05, -1.9], l0: [301.25, 2.05, -4], l1: [301.25, 2.0, -4], fov: 40, ease: smooth },
  11: { p0: [-299.85, 1.6, 1.7], p1: [-299.95, 1.62, 1.0], l0: [-300.1, 1.55, -2.1], l1: [-300.15, 1.6, -2.1], fov: 38 },
  12: { p0: [1.9, 1.85, -6.9], p1: [1.6, 1.85, -6.2], l0: [HX, 1.6, HZ], l1: [HX, 1.65, HZ], fov: 40, rel: true },
};
export const camAt = (id: number, f: number): { pos: V3; look: V3; fov: number; roll: number } => {
  const s = SHOTS[id - 1], c = CAMS[id], k = (c.ease ?? eo)((f - s.a) / (s.b - s.a)), dz = c.rel ? z0(f) : 0;
  const p = L(c.p0, c.p1, k), l = L(c.l0, c.l1, k);
  return { pos: [p[0], p[1], p[2] + dz], look: [l[0], l[1], l[2] + dz], fov: c.fov, roll: 0 };
};
export type Dof = { f: number; cInf: number; focus?: (f: number) => V3 };
const rel = (x: number, y: number, z: number) => (f: number): V3 => [x, y, z + z0(f)];
export const DOF: Dof[] = [
  { cInf: 6, focus: rel(0.9, 1.5, -6) }, { cInf: 12, focus: rel(0.2, 1.4, -14.5) }, { cInf: 14, focus: rel(0.9, 1.0, -3.8) }, { cInf: 16, focus: rel(HX, 1.9, HZ) },
  { cInf: 12, focus: rel(3.0, 1.5, -1.3) }, { cInf: 14, focus: rel(-1.15, 0.3, -3.9) }, { cInf: 14, focus: rel(1.15, 0.3, -3.9) }, { cInf: 12, focus: rel(HX, 1.6, HZ) },
  { cInf: 8, focus: () => [300.5, 2.6, -4] }, { cInf: 4, focus: () => [301.25, 2.0, -4] }, { cInf: 14, focus: () => [-300, 1.5, -2.0] }, { cInf: 18, focus: rel(HX, 1.9, HZ) },
].map((d, i) => ({ f: Math.round(CUT[i] * FPS), ...d }));
export const dofAt = (f: number) => { let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++; const d = DOF[i]; return { cInf: d.cInf, focus: d.focus }; };

// ---- the cast ----
const SKN = ["#c99067", "#b57a52", "#d8a070", "#a8693f"];
const PULLERS: Outfit[] = SKN.map((skin, i) => ({ jacket: skin, pants: skin, boots: "#8a5a32", hat: "hair", hair: "#1b1b24", belt: null, kilt: "#f4eedf", skin, headband: ["#f2ece0", "#c8452c", "#2f5fb8", "#f2ece0"][i] } as Outfit));
const OVERSEER: Outfit = { jacket: "#b57a52", pants: "#b57a52", boots: "#8a5a32", hat: "hair", hair: "#1b1b24", belt: null, kilt: "#f4eedf", skin: "#b57a52", moustache: "#1b1b24", build: "stout", collar: "#e8b83a", headband: "#2f5fb8" } as Outfit;
const LAUGHERS: Outfit[] = [{ ...PULLERS[1], collar: "#3f8a4a" } as Outfit, { ...PULLERS[2], collar: "#c8452c" } as Outfit];
const EHERO: Outfit = { ...HERO, pants: "#ffe2c2", boots: "#8a5a32", belt: null, kilt: "#f4eedf", collar: "#e8b83a" } as Outfit;
const EXPLORER: Outfit = { jacket: "#c9b27a", pants: "#8a7a5a", boots: "#5a4a30", hat: "cap", cap: "#a08a5a", skin: "#f5c9a0" };
const SCIENTIST: Outfit = { jacket: "#f7f7f4", pants: "#3a4a6a", boots: "#2a2a2a", hat: "hair", hair: "#3a2a20", skin: "#ecd0b6", buttons: "#9aa6b8" };
/** laughing jaw "ha-ha-ha" (quantised so pictures cache) */
const haJ = (lt: number, sd = 0) => Math.round((0.3 + 0.7 * Math.abs(Math.sin(Math.PI * (lt * 3.1 + sd)))) * 4) / 4;
const haT = (lt: number, sd = 0) => Math.round(0.07 * Math.sin(Math.PI * (lt * 3.1 + sd) * 2) * 40) / 40;
/** canvas y of the fists on the rope: rope 0.78 m above the sand, 1000 units = 2.16 m, soles at 975 */
const ROPE_GRIP = Math.round(975 - 0.78 / 0.00216);
const fo = (o: Partial<FrontOpts>): FrontOpts => ({ mode: "stand", expr: "neutral", look: 0, blink: false, lift: 70, ...o } as FrontOpts);
const fx = (out: Stage, f: FxPlace) => out.fx.push(f);
export const stageAt = (id: number, t: number, cam: Cam): Stage => {
  const out: Stage = { places: [], fx: [] }; const f = Math.round(t * FPS), s = SHOTS[id - 1], lt = (f - s.a) / FPS;
  const z = z0(f), blink = (f % 75) < 3;
  if (id <= 8 || id === 12) {
    // pullers: 4 ropes x 12 men, leaning into the ropes (slow heavy steps)
    for (let r = 0; r < 4; r++) for (let k = 0; k < 12; k++) {
      const x = -0.75 + r * 0.5, zz = z - 5.6 - k * 1.45 - r * 0.3;
      const d = cam.pos.distanceTo(new THREE.Vector3(x, 1.2, zz)); if (d > 60) continue;
      const ph = Math.round(((t * 0.55 + k * 0.13 + r * 0.29) % 1) * 8) / 8;
      who(out, cam, 100 + r * 12 + k, PULLERS[(r + k) % 4], x, 0, zz, fo({ mode: "march", phase: ph, expr: id === 8 && lt > 4.2 ? ((k + r) % 2 ? "smile" : "grin") : (k + r) % 3 ? "pained" : "stern", look: 0, lift: 40, tilt: id === 8 && lt > 4.2 ? -0.05 : -0.12, grip: ROPE_GRIP }));
    }
    // the hero on the sledge front, pouring from a jar onto the sand in front of the right runner
    const pouring = pourAt(id);
    const hl = id === 12 && lt > 0.45;
    who(out, cam, 0, EHERO, HX, HY, z + HZ, fo({ expr: id === 4 || id === 12 ? (hl ? "laugh" : "grin") : id === 1 || id === 8 ? "grin" : "smile", grip: id === 8 ? Math.round(975 - 1.05 / 0.00216) : pouring ? Math.round(975 - 0.82 / 0.00216) : undefined, look: id === 3 ? 0.5 : 0, blink: hl ? false : blink, lift: pouring ? 120 : 80, headTilt: hl ? (id === 12 ? 0.06 : 0) + haT(lt) : id === 12 ? 0.06 : 0, jaw: hl ? haJ(lt) : 1, wave: id === 12 && lt > 3.3 ? 0.5 + 0.5 * Math.sin(lt * 9) : undefined }));
    if (pouring) { const v = new THREE.Vector3(cam.pos.x - HX, 0, cam.pos.z - (z + HZ)).normalize(); fx(out, { key: "jarheld", cw: 256, ch: 256, draw: (p) => fxJarHeld(p, EHERO.skin), x: HX + v.x * 0.16, y: HY + 0.82, z: z + HZ + v.z * 0.16, w: 0.55, h: 0.55 }); }
    if (id === 8) { const v = new THREE.Vector3(cam.pos.x - HX, 0, cam.pos.z - (z + HZ)).normalize(); fx(out, { key: "castle", cw: 256, ch: 256, draw: (p) => fxCastle(p, EHERO.skin), x: HX + v.x * 0.16, y: HY + 1.05, z: z + HZ + v.z * 0.16, w: 0.42, h: 0.42 }); }
    if (id <= 3) who(out, cam, 30, OVERSEER, 2.7, 0, z - 9.5, fo({ expr: (f % 40) < 20 ? "stern" : "shock", look: -0.5, lift: (f % 40) < 20 ? 150 : 110, blink }));
    for (let i = 0; i < 2; i++) { const p = (t * 0.7 + i * 0.5) % 1; puff(out, "dust" + i, p, -1.15 + i * 2.3, 0.15 + p * 0.3, z - 3.9, 0.5 + p * 0.6); }
  }
  if (id === 5) {
    const bob = (f % 12) < 6;
    [[LAUGHERS[0], 2.6, -1.0], [LAUGHERS[1], 3.35, -1.6]].forEach(([o, x, dz], i) => who(out, cam, 20 + i, o as Outfit, x as number, 0, z + (dz as number), fo({ expr: "laugh", look: -0.3, lift: (bob !== (i === 0)) ? 150 : 125, headTilt: 0.02 + haT(lt, i * 0.37), jaw: haJ(lt, i * 0.37) })));
  }
  if (id === 9 || id === 10) who(out, cam, 3, EXPLORER, 300.95, 0, -1.3, fo({ expr: id === 10 ? "nervous" : "shock", look: 0.6, lift: id === 9 ? 150 : 70, wave: id === 9 ? 0.9 : undefined, blink }));
  if (id === 11) { const fig = lt > 1.55;
    who(out, cam, 2, SCIENTIST, -300.2, 0, -2.15, fo({ expr: fig ? "laugh" : "nervous", look: fig ? 0 : 0.5, lift: fig ? 150 : 70, blink: fig ? false : blink, headTilt: fig ? haT(lt) : 0, jaw: fig ? haJ(lt) : 1 }));
    if (fig) fx(out, { key: `stars|${Math.floor(lt * 15) % 15}`, cw: 512, ch: 512, draw: (p) => fxStars(p, (lt * 1.5) % 1), x: -300.2, y: 2.4, z: -2.25, w: 1.4, h: 1.4, soft: true }); }
  return out;
};
