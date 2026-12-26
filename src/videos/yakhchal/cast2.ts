// Our own Roman cast placed as lit cards (uses the template's Pool/Actor/Fx and the toon Pen drawings).
import * as THREE from "three";
import { bodyFront, fxContact, fxPuff, Outfit, Expr, FrontOpts, Pen, SKIN, INK } from "./toon_e";
import { Place, FxPlace, Stage } from "../bridge/cast";
export type { Stage };
export const HERO: Outfit = { jacket: "#4f8fd8", pants: SKIN, boots: "#7a4a2a", hat: "hair", hair: "#5a3420", belt: "#8a5a2a" };
export const BOSS: Outfit = { jacket: "#c0392b", pants: SKIN, boots: "#6a3a1e", hat: "hair", hair: "#d8d8e0", belt: "#e8c45a", moustache: "#cfcfd8", build: "stout" };
export const WORKERS: Outfit[] = [
  { jacket: "#d9a441", pants: SKIN, boots: "#7a4a2a", hat: "hair", hair: "#2a1e16", belt: "#7a4a2a" },
  { jacket: "#7b9a4a", pants: "#ecd0b6", boots: "#7a4a2a", hat: "hair", hair: "#6a3a1e", belt: "#5a3a1e", skin: "#ecd0b6" },
  { jacket: "#b8b0a0", pants: "#c99067", boots: "#5a3a1e", hat: "hair", hair: "#1b1b24", belt: "#7a4a2a", skin: "#c99067" },
  { jacket: "#8a6ac0", pants: "#f5c9a0", boots: "#7a4a2a", hat: "hair", hair: "#8a5a32", belt: "#5a3a1e", skin: "#f5c9a0" },
];
const tier = (d: number): [number, number, number] => d < 3.2 ? [1800, 3000, 3.0] : d < 6.5 ? [1080, 1800, 1.8] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];
const q = (v: number) => Math.round(v * 120) / 120;
const fkey = (o: object) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));
const tmp = new THREE.Vector3();
export type Cam = { pos: THREE.Vector3; right: THREE.Vector3; sun: THREE.Vector3 };
const light2D = (cam: Cam) => { const sx = cam.sun.dot(cam.right), sy = -cam.sun.y; return Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) * (Math.PI / 4); };
/** one character card */
export const who = (out: Stage, cam: Cam, i: number, o: Outfit, x: number, y: number, z: number, fo: FrontOpts, scale = 1) => {
  const d = cam.pos.distanceTo(tmp.set(x, y + 1.2, z)) / scale; const [w, h, k] = tier(d);
  const f2: FrontOpts = { mode: "stand", ...fo, light: light2D(cam), seed: ((i * 5 + 3) % 7) + 1 };
  out.places.push({ key: `R|${i}|${JSON.stringify(o)}|${fkey(f2)}|${w}`, x, y, z, scale, draw: (p: Pen) => bodyFront(p, o, f2), size: [w, h, k] } as Place);
  out.fx.push({ key: `blob|contact|#5a5278`, cw: 128, ch: 128, draw: (p) => fxContact(p, "#5a5278"), x, y: y + 0.022, z, w: 0.6 * scale, h: 0.45 * scale, flat: true, rot: 0 } as FxPlace);
};
/** steam / dust puff card */
export const puff = (out: Stage, key: string, t: number, x: number, y: number, z: number, s: number) =>
  out.fx.push({ key: `puff|${key}|${q(t)}`, cw: 256, ch: 256, draw: (p) => fxPuff(p, t), x, y, z, w: s, h: s, soft: true } as FxPlace);
/** hot lime chunks (white lumps with ink) flying */
export const lumps = (out: Stage, key: string, x: number, y: number, z: number, s: number) =>
  out.fx.push({ key: `lumps|${key}`, cw: 256, ch: 256, draw: (p) => { const g = p.g as CanvasRenderingContext2D; for (const [cx, cy, r] of [[80, 120, 34], [150, 90, 28], [190, 150, 22], [120, 180, 26]] as const) { g.beginPath(); g.arc(cx, cy, r, 0, 7); g.fillStyle = "#fbf6ea"; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); g.beginPath(); g.arc(cx - r * .3, cy - r * .3, r * .3, 0, 7); g.fillStyle = "#fff"; g.fill(); } }, x, y, z, w: s, h: s } as FxPlace);
