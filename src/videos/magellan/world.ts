// "I Woke Up as a Sailor Who Lost a Day" (Magellan-Elcano voyage, 1519-1522): one three.js world posed per frame.
// Places: the Victoria at the origin (bow toward -z) on open sea; the fleet leaving the Spanish harbour at x = +200;
// Pigafetta's cabin at x = +300 (interior); the Cape Verde harbour at x = -300; explainer cards float at SEC.
import * as THREE from "three";
import { lam, V } from "../bridge/build";
import { rep, ctex, stoneHD, planksHD, beamHD, cloudHD, waterNear, waterFar, facadeHD, roofHD } from "../bridge/paint";
import { LIGHTS as BL, LOOK as BK } from "../bridge/lights";
import { TONE, CHAR, LFB, untone, twoTone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { SHOTS, FPS, camAt, stageAt, shipPose, CAB, CV, FLEET } from "./story";
import { Stage } from "./cast2";

const LIGHTS: any = { ...BL,
  day: { ...BL.day, lit: [1.58, 1.46, 1.22], shade: [0.42, 0.35, 0.3], lift: [0.06, 0.052, 0.055] }, // warm shadows, no purple
  night: { ...BL.day, el: 38, lit: [1.45, 1.18, 0.88], shade: [0.4, 0.3, 0.23], lift: [0.055, 0.045, 0.045], charTint: [1.0, 0.86, 0.72], charShade: 0.8, sideTint: [1.0, 0.92, 0.84], blob: [0.5, 0.5, 0.7],
    fog: "#2a3a66", fogNear: 30, fogFar: 260, sunCol: "#ffd9a0", sunI: 1.6, sky: "#9a826a", ground: "#4a3626", hemiI: 0.55 },
  overcast: { ...BL.day, el: 55, lit: [1.1, 1.12, 1.2], shade: [0.45, 0.42, 0.42], lift: [0.07, 0.068, 0.08], charTint: [0.9, 0.9, 0.97], fog: "#9aa6ba", fogNear: 40, fogFar: 320, sunCol: "#e8ecf5", sunI: 1.5, hemiI: 0.85 },
};
const LOOK: any = { ...BK,
  night: { ...BK.day, sky: { c: ["#3a4a80", "#2c3a70", "#1f2c5c", "#182450", "#101a3c"], e: [0, 3, 8, 16, 40] }, cloud: { lit: "#6a78a8", mid: "#4a5888", shade: "#323e6a" }, sat: 0.95,
    water: { near: "#1d3566", mid: "#1a2c58", far: "#2a3a70", crest: "#5f7fc0", trough: "#0e1a3c", glint: "#c8d8ff", shade: [0.45, 0.5, 0.75] } },
  overcast: { ...BK.day, sky: { c: ["#c4ccd8", "#b2bccc", "#a2aec2", "#92a0b6", "#8292aa"], e: [0, 3, 8, 16, 40] }, cloud: { lit: "#e6e9ef", mid: "#ccd2dc", shade: "#aeb6c6" }, sat: 0.9,
    water: { near: "#2f7f96", mid: "#2a6488", far: "#5a7a98", crest: "#a8d4e0", trough: "#163e60", glint: "#e8f0f8", shade: [0.55, 0.6, 0.72] } },
};

const mesh = (g: THREE.BufferGeometry, m: THREE.Material, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; return o; };
let sd = 4211; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;

// ---- the carrack: one hull/deck geometry shared by every ship ----
export const HULL_L = 8.2; // half length (bow at -z)
export const hw = (z: number) => { const zn = z / HULL_L; return 2.25 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(zn), zn < 0 ? 2.1 : 3.4)), 0.55); };
export const topY = (z: number) => { const zn = z / HULL_L; return 2.3 + 0.75 * zn * zn; };
export const deckY = (z: number) => topY(z) - 0.3; // walking deck under the bulwark
export const CASTLE_Y = 4.05, CASTLE_Z0 = 3.6; // stern castle deck height and front edge
const keelY = (z: number) => -1.1 + 0.55 * (z / HULL_L) ** 2;
const hullGeo = (() => {
  const N = 40, M = 16, pos: number[] = [], uv: number[] = [], idx: number[] = [];
  for (let i = 0; i <= N; i++) { const z = -HULL_L + (2 * HULL_L * i) / N, w = Math.max(0.03, hw(z)), t = topY(z), k = keelY(z);
    for (let j = 0; j <= M; j++) { const th = -Math.PI / 2 + (Math.PI * j) / M, s = Math.sin(th);
      pos.push(w * Math.sign(s) * Math.pow(Math.abs(s), 0.55) * (1 - 0.06 * Math.cos(th)), k + (t - k) * (1 - Math.cos(th)), z); uv.push((i / N) * 8, (j / M) * 3); } }
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) { const a = i * (M + 1) + j, b = a + M + 1; idx.push(a, b, a + 1, a + 1, b, b + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
})();
const deckGeo = (() => {
  const N = 40, pos: number[] = [], uv: number[] = [], idx: number[] = [];
  for (let i = 0; i <= N; i++) { const z = -HULL_L * 0.97 + (2 * HULL_L * 0.97 * i) / N, w = hw(z) * 0.96, y = deckY(z); pos.push(-w, y, z, w, y, z); uv.push(0, i / 4, 2, i / 4); }
  for (let i = 0; i < N; i++) { const a = i * 2; idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
})();
const railGeo = (side: number) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 30 }, (_, i) => { const z = -HULL_L * 0.98 + (2 * HULL_L * 0.98 * i) / 29; return V(side * hw(z) * 1.0, topY(z) + 0.02, z); })), 60, 0.07, 6, false);

const sailTex = (torn: boolean, cross: boolean) => ctex(`sail2${torn ? "T" : "N"}${cross ? "X" : ""}`, 512, 512, (g, r) => {
  g.clearRect(0, 0, 512, 512);
  // a full, well cut sail: straight head, sides drawing in a little, a gently arched foot
  const shape = () => { g.beginPath(); g.moveTo(10, 8); g.lineTo(502, 8); g.quadraticCurveTo(484, 250, 498, 492); g.quadraticCurveTo(256, 430, 14, 492); g.quadraticCurveTo(28, 250, 10, 8); g.closePath(); };
  const gr = g.createLinearGradient(0, 0, 512, 0), c = torn ? ["#d6c6a0", "#efe3c2", "#d9caa6"] : ["#e6dcc4", "#fbf6e8", "#e9e0ca"];
  gr.addColorStop(0, c[0]); gr.addColorStop(0.5, c[1]); gr.addColorStop(1, c[2]); g.fillStyle = gr; shape(); g.fill();
  g.save(); shape(); g.clip();
  g.strokeStyle = "rgba(130,104,62,0.34)"; g.lineWidth = 3; for (let x = 74; x < 500; x += 73) { g.beginPath(); g.moveTo(x, 8); g.quadraticCurveTo(x + (x - 256) * 0.04, 250, x, 500); g.stroke(); }
  g.strokeStyle = "rgba(120,96,56,0.5)"; g.lineWidth = 3; g.setLineDash([3, 14]); g.beginPath(); g.moveTo(14, 96); g.quadraticCurveTo(256, 116, 498, 96); g.stroke(); g.setLineDash([]); // reef points
  if (cross) { g.strokeStyle = torn ? "#a83c28" : "#c8322e"; g.lineWidth = 36; g.lineCap = "round"; g.beginPath(); g.moveTo(160, 140); g.lineTo(352, 362); g.moveTo(352, 140); g.lineTo(160, 362); g.stroke();
    g.lineWidth = 13; for (const [x, y, t] of [[194, 180, -1], [318, 180, 1], [194, 322, 1], [318, 322, -1]]) { g.beginPath(); g.moveTo(x - 17, y + 15 * t); g.lineTo(x + 17, y - 15 * t); g.stroke(); } }
  if (torn) for (const [x, y, w, h] of [[64, 300, 66, 52], [388, 168, 54, 62]]) { g.fillStyle = "#c2ae82"; g.fillRect(x, y, w, h); g.strokeStyle = "#7c6640"; g.lineWidth = 3; g.setLineDash([8, 7]); g.strokeRect(x + 5, y + 5, w - 10, h - 10); g.setLineDash([]); } // two neat stitched patches
  g.fillStyle = "rgba(90,70,40,0.05)"; for (let i = 0; i < 40; i++) g.fillRect(r() * 512, r() * 512, 8 + r() * 30, 3 + r() * 8);
  g.restore();
  g.strokeStyle = "#8a6c40"; g.lineWidth = 9; g.lineJoin = "round"; shape(); g.stroke(); // bolt rope round the edge
});
const sailGeo = (w: number, h: number, belly: number) => { const g = new THREE.PlaneGeometry(w, h, 12, 10), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i) / (w / 2), y = p.getY(i) / (h / 2); p.setZ(i, -belly * (1 - x * x) * (1 - 0.6 * y * y) * (0.75 + 0.25 * (1 - y))); }
  g.computeVertexNormals(); return g; };
const lateenGeo = () => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute([0, 0, 0, 0, 5.2, 2.6, 0, 0.2, -3.0], 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute([0.1, 0.05, 0.5, 0.95, 0.95, 0.1], 2)); g.computeVertexNormals(); return g; };

/** white water where the hull meets the sea: a scalloped ribbon along the waterline (two layers slide past each other) */
const foamRing = (seed: number, out: number, alpha: number) => {
  const N = 220, pos: number[] = [], idx: number[] = [], L = HULL_L * 0.995;
  const edge = (z: number) => { const t = topY(z), k = keelY(z), c = Math.max(0, Math.min(1, 1 + k / (t - k))), sn = Math.sqrt(Math.max(0, 1 - c * c)); return Math.max(0.03, hw(z)) * Math.pow(sn, 0.55) * (1 - 0.06 * c); };
  for (const side of [-1, 1]) { const base = pos.length / 3;
    for (let i = 0; i <= N; i++) { const z = -L + (2 * L * i) / N, w = edge(z), o = out * (0.55 + 0.45 * Math.abs(Math.sin(i * 0.42 + seed))) * (1 + 0.35 * Math.sin(i * 0.11 + seed * 2));
      pos.push(side * (w - 0.04), 0, z, side * (w + o), 0, z); }
    for (let i = 0; i < N; i++) { const a = base + i * 2; if (side > 0) idx.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); else idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: "#f4fbff", transparent: true, opacity: alpha, depthWrite: false, side: THREE.DoubleSide })); m.layers.set(NOINK); m.position.y = 0.05; return m;
};
type ShipParts = { g: THREE.Group; sails: THREE.Mesh[]; pennants: THREE.Mesh[] };
const makeShip = (torn: boolean, M: Record<string, THREE.Material>): ShipParts => {
  const g = new THREE.Group(), sails: THREE.Mesh[] = [], pennants: THREE.Mesh[] = [];
  (M.hull as THREE.MeshLambertMaterial).side = THREE.DoubleSide; const hl = mesh(hullGeo, M.hull); hl.receiveShadow = false; g.add(hl); g.add(mesh(deckGeo, M.deck)); // no sail blotches on the hull
  for (const s of [-1, 1]) { g.add(mesh(railGeo(s), M.rail)); const band = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 30 }, (_, i) => { const z = -HULL_L * 0.97 + (2 * HULL_L * 0.97 * i) / 29; return V(s * hw(z) * 1.005, topY(z) - 0.55, z); })), 60, 0.11, 6, false), M.band); g.add(band);
    for (let k = 0; k < 4; k++) { const z = -3.6 + k * 2.2, port = mesh(new THREE.BoxGeometry(0.06, 0.34, 0.42), M.dark, s * hw(z) * 0.995, topY(z) - 1.05, z); port.castShadow = false; g.add(port); } }
  // stern castle (aft, +z) and forecastle (bow, -z)
  const sc = mesh(new THREE.BoxGeometry(3.9, CASTLE_Y - deckY(5.5), 4.6), M.castle, 0, deckY(5.5) + (CASTLE_Y - deckY(5.5)) / 2, CASTLE_Z0 + 2.3); g.add(sc);
  g.add(mesh(new THREE.BoxGeometry(4.05, 0.12, 4.75), M.rail, 0, CASTLE_Y + 0.06, CASTLE_Z0 + 2.3));
  for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(0.1, 0.55, 4.6), M.rail, s * 1.98, CASTLE_Y + 0.32, CASTLE_Z0 + 2.3));
  g.add(mesh(new THREE.BoxGeometry(3.9, 0.55, 0.1), M.rail, 0, CASTLE_Y + 0.32, CASTLE_Z0 + 4.58));
  for (const x of [-1.2, 0, 1.2]) g.add(mesh(new THREE.BoxGeometry(0.5, 0.6, 0.05), M.window, x, CASTLE_Y - 0.9, CASTLE_Z0 + 4.62));
  const fc = mesh(new THREE.BoxGeometry(2.6, 1.1, 2.8), M.castle, 0, deckY(-5.8) + 0.55, -5.9); g.add(fc);
  g.add(mesh(new THREE.BoxGeometry(2.75, 0.1, 2.95), M.rail, 0, deckY(-5.8) + 1.12, -5.9));
  // bowsprit, masts, yards, sails
  const bs = mesh(new THREE.CylinderGeometry(0.09, 0.13, 6, 10), M.mast, 0, topY(-8) + 1.4, -9.6); bs.rotation.x = -(Math.PI / 2 - 0.42); g.add(bs);
  const mast = (z: number, base: number, h: number, yards: [number, number, number][], lateen = false) => {
    g.add(mesh(new THREE.CylinderGeometry(0.11, 0.17, h, 12), M.mast, 0, base + h / 2, z));
    const top = mesh(new THREE.CylinderGeometry(0.42, 0.32, 0.45, 14), M.castle, 0, base + h * 0.82, z); g.add(top);
    for (const [yy, w, sh] of yards) { const yd = mesh(new THREE.CylinderGeometry(0.07, 0.07, w, 8), M.mast, 0, base + yy, z - 0.18); yd.rotation.z = Math.PI / 2; g.add(yd);
      const sl = new THREE.Mesh(sailGeo(w * 0.94, sh, 0.55), (w > 5 ? M.sailX : M.sail) as THREE.Material); sl.position.set(0, base + yy - sh / 2, z - 0.25); sl.castShadow = false; sl.layers.set(NOINK); g.add(sl); sails.push(sl); }
    if (lateen) { const lt = new THREE.Mesh(lateenGeo(), M.sail); lt.position.set(0.05, base + 1.0, z); lt.castShadow = false; lt.layers.set(NOINK); g.add(lt); sails.push(lt); }
    const pn = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 0.32, 8, 1), M.pennant); pn.geometry.translate(-0.7, 0, 0); { const pa = pn.geometry.attributes.position; for (let k = 0; k < pa.count; k++) pa.setY(k, pa.getY(k) * (1 + 0.82 * pa.getX(k) / 1.4)); } // a tapered pennant pn.position.set(0, base + h + 0.15, z); pn.layers.set(NOINK); g.add(pn); pennants.push(pn);
    // shrouds (rigging) down to the rails
    for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const zz = z - 0.6 + k * 0.6, a = V(0, base + h * 0.8, z), b = V(s * hw(zz) * 0.98, topY(zz), zz);
      const ln = new THREE.Mesh(new THREE.TubeGeometry(new THREE.LineCurve3(a, b), 1, 0.018, 4, false), M.rope); ln.layers.set(NOINK); g.add(ln); }
  };
  mast(-4.6, deckY(-4.6), 10.5, [[9.2, 5.4, 2.6], [6.2, 6.6, 3.2]]);
  mast(-0.4, deckY(-0.4), 13.5, [[12.0, 5.8, 3.0], [8.6, 7.8, 4.0]]);
  mast(5.0, CASTLE_Y, 7.0, [], true);
  // stern lantern, rope coils, barrels, hatch
  g.add(mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.6, 6), M.dark, 0, CASTLE_Y + 0.9, CASTLE_Z0 + 4.65));
  for (const [x, z] of [[-1.3, -2.2], [1.4, 2.4], [-1.5, 1.6]] as const) { const b = mesh(new THREE.CylinderGeometry(0.32, 0.28, 0.75, 14), M.barrel, x, deckY(z) + 0.38, z); g.add(b); }
  g.add(mesh(new THREE.BoxGeometry(1.4, 0.18, 1.6), M.castle, 0, deckY(1.2) + 0.09, 1.9));
  for (const [x, z] of [[1.3, -1.6], [-1.2, 0.4]] as const) { const rc = mesh(new THREE.TorusGeometry(0.28, 0.08, 8, 18), M.ropeT, x, deckY(z) + 0.08, z); rc.rotation.x = Math.PI / 2; g.add(rc); }
  // the tiller under the stern castle front (Elcano's place)
  const til = mesh(new THREE.CylinderGeometry(0.06, 0.08, 1.6, 8), M.mast, 0.6, CASTLE_Y + 0.55, CASTLE_Z0 + 1.1); til.rotation.x = 0.9; g.add(til);
  if (torn !== undefined) { const f1 = foamRing(1.3, 0.42, 0.85), f2 = foamRing(4.1, 0.95, 0.35); f1.name = "foam1"; f2.name = "foam2"; g.add(f1, f2); }
  return { g, sails, pennants };
};

export class World {
  root = new THREE.Group();
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private fog = new THREE.Fog("#b8d0ec", 40, 420);
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private sph = new THREE.Sphere(); private v = new THREE.Vector3();
  private ember: THREE.MeshLambertMaterial; private WU: any;
  private vic: ShipParts; private fleet: ShipParts[] = []; private anchored: ShipParts; private night = new THREE.Group(); private quill = new THREE.Group(); private isle = new THREE.Group(); private foam: THREE.Mesh[] = [];
  private flipPages: THREE.Mesh[] = [];
  constructor() {
    const R = this.root;
    this.skyMat = new THREE.ShaderMaterial({ uniforms: { c0: { value: new THREE.Color() }, c1: { value: new THREE.Color() }, c2: { value: new THREE.Color() }, c3: { value: new THREE.Color() }, c4: { value: new THREE.Color() }, e: { value: new THREE.Vector4() } },
      vertexShader: "varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
      fragmentShader: `uniform vec3 c0, c1, c2, c3, c4; uniform vec4 e; varying vec3 vP; void main(){ float el = asin(clamp(normalize(vP).y, -1.0, 1.0));
        vec3 c = mix(c0, c1, smoothstep(0.0, e.x, el)); c = mix(c, c2, smoothstep(e.x, e.y, el)); c = mix(c, c3, smoothstep(e.y, e.z, el)); c = mix(c, c4, smoothstep(e.z, e.w, el)); gl_FragColor = vec4(c, 1.0); }`,
      side: THREE.BackSide, depthWrite: false, fog: false });
    this.sky = new THREE.Mesh(new THREE.SphereGeometry(1100, 48, 24), this.skyMat); this.sky.renderOrder = -1; this.sky.frustumCulled = false; this.sky.layers.set(NOINK); R.add(this.sky);
    this.hemi = new THREE.HemisphereLight("#cfe6ff", "#6c5c8c", 1.1); this.sun = new THREE.DirectionalLight("#fff0d6", 2.6); this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048);
    R.add(this.hemi, this.sun, this.sun.target);
    this.ember = twoTone(new THREE.MeshLambertMaterial({ color: "#ffb040", emissive: new THREE.Color(3.4, 1.8, 0.4) }));
    // ---- puffy 3D clouds ----
    const cloudM = new THREE.MeshLambertMaterial({ color: "#ffffff", emissive: new THREE.Color("#8d9cbc"), emissiveIntensity: 0.62, fog: false });
    for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2 + 0.2, d = 560 + (i % 3) * 70, cx = Math.cos(a) * d, cz = Math.sin(a) * d, cy = 90 + (i % 4) * 34, w = 40 + (i % 3) * 14;
      const grp = new THREE.Group(); grp.position.set(cx, cy, cz); grp.lookAt(0, cy, 0);
      for (let k = 0; k < 9; k++) { const r2 = w * (0.38 + 0.3 * rr()), b = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), cloudM); b.scale.set(r2, r2 * 0.82, r2); b.position.set((k / 8 - 0.5) * w * 2.4 + (rr() - 0.5) * w * 0.3, Math.sin((k / 8) * Math.PI) * w * 0.45 * (0.6 + rr() * 0.5), (rr() - 0.5) * w * 0.4); b.layers.set(NOINK); grp.add(b); }
      const base = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 10), cloudM); base.scale.set(w * 1.5, w * 0.28, w * 0.5); base.layers.set(NOINK); grp.add(base); R.add(grp); }
    void cloudHD;
    // ---- the sea: the template's water shader on one big plane ----
    const wNear = waterNear(), wFar = waterFar();
    for (const t of [wNear, wFar]) { t.colorSpace = THREE.NoColorSpace; t.anisotropy = 16; t.needsUpdate = true; }
    this.WU = { wNearC: { value: new THREE.Color() }, wMidC: { value: new THREE.Color() }, wFarC: { value: new THREE.Color() }, wCrest: { value: new THREE.Color() }, wTrough: { value: new THREE.Color() }, wGlint: { value: new THREE.Color() },
      wShade: { value: new THREE.Vector3(0.5, 0.56, 0.72) }, wNearTex: { value: wNear }, wFarTex: { value: wFar }, wTime: { value: 0 } };
    const waterM = new THREE.MeshLambertMaterial({ color: 0xffffff });
    waterM.onBeforeCompile = (sh) => { Object.assign(sh.uniforms, this.WU);
      sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vWP;").replace("#include <project_vertex>", "#include <project_vertex>\nvWP = (modelMatrix * vec4(transformed, 1.0)).xyz;");
      sh.fragmentShader = sh.fragmentShader.replace("#include <common>", WATER_DECL).replace("#include <map_fragment>", WATER_COL).replace("#include <lights_fragment_begin>", "float sunVis = 1.0;\n" + LFB)
        .replace("#include <lights_fragment_end>", "#include <lights_fragment_end>\n  reflectedLight.directDiffuse = diffuseColor.rgb * mix(wShade, vec3(1.0), sunVis);\n  reflectedLight.indirectDiffuse = vec3(0.0);"); };
    waterM.customProgramCacheKey = () => "sea1";
    const sea = new THREE.Mesh(new THREE.PlaneGeometry(2400, 2400), waterM); sea.rotation.x = -Math.PI / 2; sea.receiveShadow = true; sea.layers.set(NOINK); R.add(sea);
    // ---- materials ----
    const plank = planksHD();
    const M: Record<string, THREE.Material> = {
      hull: lam("hullWood", () => ({ map: rep(plank, 3, 1), color: "#a8724a" })), deck: lam("deckWood", () => ({ map: rep(planksHD(), 1, 3), color: "#e0b888" })),
      rail: lam("railWood", () => ({ color: "#6a4024" })), band: lam("hullBand", () => ({ color: "#d9a636" })), dark: lam("portDark", () => ({ color: "#2a1a12" })),
      castle: lam("castleWood", () => ({ map: rep(planksHD(), 2, 1), color: "#c08a5a" })), window: lam("sternWin", () => ({ color: "#ffd27a", emissive: new THREE.Color(0.5, 0.35, 0.1) })),
      mast: lam("mastWood", () => ({ map: beamHD(), color: "#b07a4a" })), rope: lam("rigRope", () => ({ color: "#4a3626" })), ropeT: lam("ropeCoil", () => ({ color: "#b48a54" })), barrel: lam("barrelWood", () => ({ map: beamHD(), color: "#9a6a3a" })),
      pennant: twoTone(new THREE.MeshLambertMaterial({ color: "#d9342b", side: THREE.DoubleSide })),
    };
    const sailM = (torn: boolean, x: boolean) => twoTone(new THREE.MeshLambertMaterial({ map: sailTex(torn, x), alphaTest: 0.5, side: THREE.DoubleSide }));
    // ---- the Victoria (battered) at the origin ----
    this.vic = makeShip(true, { ...M, sail: sailM(true, false), sailX: sailM(true, true) }); R.add(this.vic.g);
    // Magellan's plumed hat on a barrel by a lantern (shot 5, night only)
    const hatM = lam("magHat", () => ({ color: "#1d1b26" })), plumeM = twoTone(new THREE.MeshLambertMaterial({ color: "#f4f0e6" }));
    const barrel = mesh(new THREE.CylinderGeometry(0.32, 0.28, 0.75, 16), M.barrel, 0.55, deckY(-1.7) + 0.38, -1.7); this.night.add(barrel);
    const brim = mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.03, 24), hatM, 0.55, deckY(-1.7) + 0.78, -1.7); this.night.add(brim);
    const crown = mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.2, 20), hatM, 0.55, deckY(-1.7) + 0.89, -1.7); this.night.add(crown);
    const plume = mesh(new THREE.SphereGeometry(0.14, 14, 10), plumeM, 0.74, deckY(-1.7) + 1.04, -1.66); plume.scale.set(2.3, 0.5, 0.6); plume.rotation.z = 0.7; this.night.add(plume);
    const hband = mesh(new THREE.CylinderGeometry(0.245, 0.245, 0.06, 20), lam("hatBand", () => ({ color: "#d9a636" })), 0.55, deckY(-1.7) + 0.83, -1.7); this.night.add(hband);
    const lan = mesh(new THREE.CylinderGeometry(0.09, 0.11, 0.24, 8), M.dark, 0.18, deckY(-1.7) + 0.9, -1.55); this.night.add(lan);
    const glow = mesh(new THREE.SphereGeometry(0.075, 12, 10), this.ember, 0.18, deckY(-1.7) + 0.91, -1.55); glow.castShadow = false; this.night.add(glow);
    const pl = new THREE.PointLight("#ffb060", 6, 6, 1.6); pl.position.set(0.18, deckY(-1.7) + 1.0, -1.5); this.night.add(pl);
    this.vic.g.add(this.night);
    // ---- the fleet leaving the Spanish harbour (x = 200) ----
    for (let i = 0; i < 5; i++) { const s = makeShip(false, { ...M, sail: sailM(false, false), sailX: sailM(false, true) }); s.g.position.set(FLEET[0] + [-9, 6, -2, 13, 2][i], 0, FLEET[2] + [0, 8, 17, 20, 30][i]); s.g.rotation.y = [0.1, -0.08, 0.05, -0.12, 0.02][i]; R.add(s.g); this.fleet.push(s); }
    const shoreSand = lam("shoreSand", () => ({ color: "#e4cf9c" })), cliffM = lam("cliffGreen", () => ({ color: "#7aa64a" }));
    const shore = mesh(new THREE.BoxGeometry(260, 2, 40), shoreSand, FLEET[0], 0.6, FLEET[2] + 72); shore.castShadow = false; R.add(shore);
    for (let i = 0; i < 6; i++) { const h = mesh(new THREE.SphereGeometry(30 + i * 6, 24, 12), cliffM, FLEET[0] - 110 + i * 46, -8, FLEET[2] + 120 + (i % 2) * 20); h.scale.y = 0.55; h.castShadow = false; h.layers.set(NOINK); R.add(h); }
    const walls = ["#f2ead8", "#efe0c4", "#f6efe2", "#e9d6b4"], roofs = ["#c0582e", "#b04a2a", "#c8683a"];
    for (let i = 0; i < 26; i++) { const w = 4 + (i % 3) * 1.5, h2 = 4 + (i % 4) * 1.6, x = FLEET[0] - 70 + i * 5.6 + rr() * 2, z = FLEET[2] + 60 + (i % 3) * 6;
      const wallM = lam("hW" + (i % 4), () => ({ map: facadeHD("cvHouse" + (i % 4), 6, 6, { wall: walls[i % 4], shutter: ["#2f5fb8", "#3f8a4a", "#8a3a2a", "#2f5fb8"][i % 4], door: true }) }));
      const hb = mesh(new THREE.BoxGeometry(w, h2, 4.5), wallM, x, 1.6 + h2 / 2, z); R.add(hb);
      const rf = mesh(new THREE.ConeGeometry(w * 0.78, 1.8, 4, 1), lam("roof" + (i % 3), () => ({ map: roofHD(roofs[i % 3]) })), x, 1.6 + h2 + 0.9, z); rf.rotation.y = Math.PI / 4; rf.scale.z = 0.7; R.add(rf); }
    const tower = mesh(new THREE.BoxGeometry(6, 26, 6), lam("towerStone", () => ({ map: stoneHD("towerS", ["#e2cfa8", "#d8c49a", "#ead9b6", "#cdb88e"], "#b49c74") })), FLEET[0] + 18, 14, FLEET[2] + 70); R.add(tower);
    const towerTop = mesh(new THREE.ConeGeometry(4.6, 6, 4), lam("roof0", () => ({ map: roofHD(roofs[0]) })), FLEET[0] + 18, 30, FLEET[2] + 70); towerTop.rotation.y = Math.PI / 4; R.add(towerTop);
    // ---- Pigafetta's cabin (x = 300): plank walls, beams, a round window to the sea, table, candle, diary, a sea chart ----
    const cabW = lam("cabinWall", () => ({ map: rep(planksHD(), 2, 1), color: "#b07a4e" })), cabF = lam("cabinFloor", () => ({ map: rep(planksHD(), 2, 2), color: "#8a5a36" }));
    const cf = mesh(new THREE.PlaneGeometry(10, 10), cabF, CAB[0], 0.0, CAB[2]); cf.rotation.x = -Math.PI / 2; R.add(cf);
    R.add(mesh(new THREE.BoxGeometry(8, 3.2, 0.2), cabW, CAB[0], 1.6, CAB[2] - 2.6)); R.add(mesh(new THREE.BoxGeometry(0.2, 3.2, 7), cabW, CAB[0] - 3.4, 1.6, CAB[2])); R.add(mesh(new THREE.BoxGeometry(0.2, 3.2, 7), cabW, CAB[0] + 3.4, 1.6, CAB[2]));
    R.add(mesh(new THREE.BoxGeometry(8, 0.2, 7), cabW, CAB[0], 3.2, CAB[2]));
    for (let i = 0; i < 4; i++) R.add(mesh(new THREE.BoxGeometry(8, 0.25, 0.3), M.mast, CAB[0], 3.0, CAB[2] - 2.2 + i * 1.6));
    const porthole = mesh(new THREE.TorusGeometry(0.42, 0.08, 10, 28), lam("brass", () => ({ color: "#d4a63a" })), CAB[0] + 1.4, 2.05, CAB[2] - 2.48); R.add(porthole);
    const seaWin = new THREE.Mesh(new THREE.CircleGeometry(0.42, 28), new THREE.MeshBasicMaterial({ map: ctex("seaWin", 256, 256, (g) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "#9fd0f4"); gr.addColorStop(0.55, "#e8f4fc"); gr.addColorStop(0.56, "#2f8ac0"); gr.addColorStop(1, "#1d5a8a"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); }) }));
    seaWin.position.set(CAB[0] + 1.4, 2.05, CAB[2] - 2.49); seaWin.layers.set(NOINK); R.add(seaWin);
    const chart = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.1), new THREE.MeshLambertMaterial({ map: ctex("seaChart", 512, 352, (g, r) => { g.fillStyle = "#ead7a8"; g.fillRect(0, 0, 512, 352); g.strokeStyle = "#8a6a3a"; g.lineWidth = 6; g.strokeRect(8, 8, 496, 336);
      g.fillStyle = "#c8a870"; for (const [x, y, rx, ry] of [[110, 120, 70, 60], [150, 240, 40, 70], [300, 110, 90, 50], [330, 230, 45, 55], [440, 270, 40, 25]]) { g.beginPath(); g.ellipse(x, y, rx, ry, r(), 0, 7); g.fill(); }
      g.strokeStyle = "rgba(120,90,50,0.5)"; g.lineWidth = 2; for (let i = 0; i < 12; i++) { g.beginPath(); g.moveTo(256, 176); g.lineTo(256 + Math.cos(i / 12 * 6.283) * 240, 176 + Math.sin(i / 12 * 6.283) * 170); g.stroke(); }
      g.strokeStyle = "#b03a2a"; g.setLineDash([8, 8]); g.lineWidth = 4; g.beginPath(); g.moveTo(130, 110); g.bezierCurveTo(160, 300, 300, 330, 470, 250); g.stroke(); }) }));
    chart.position.set(CAB[0] - 1.2, 2.0, CAB[2] - 2.48); R.add(chart);
    const table = mesh(new THREE.BoxGeometry(1.8, 0.08, 1.0), M.castle, CAB[0], 0.86, CAB[2] - 0.55); R.add(table);
    for (const [dx, dz] of [[-0.8, -0.4], [0.8, -0.4], [-0.8, 0.4], [0.8, 0.4]]) R.add(mesh(new THREE.BoxGeometry(0.08, 0.86, 0.08), M.mast, CAB[0] + dx, 0.43, CAB[2] - 0.55 + dz));
    const candle = mesh(new THREE.CylinderGeometry(0.035, 0.04, 0.22, 10), lam("wax", () => ({ color: "#f4ecd8" })), CAB[0] - 0.38, 1.01, CAB[2] - 0.75); R.add(candle);
    const flame = mesh(new THREE.SphereGeometry(0.03, 10, 8), this.ember, CAB[0] - 0.38, 1.15, CAB[2] - 0.75); flame.scale.y = 1.8; flame.castShadow = false; R.add(flame);
    const cl = new THREE.PointLight("#ffb060", 1.6, 7, 1.5); cl.position.set(CAB[0] - 0.38, 1.3, CAB[2] - 0.7); R.add(cl);
    const pageTex = (right: boolean) => ctex(right ? "diaryR" : "diaryL", 512, 640, (g, r) => {
      const gr = g.createLinearGradient(right ? 0 : 512, 0, right ? 512 : 0, 0); gr.addColorStop(0, "#b9a578"); gr.addColorStop(0.14, "#efe3c2"); gr.addColorStop(1, "#f7eed2"); g.fillStyle = gr; g.fillRect(0, 0, 512, 640); // shading into the spine
      g.strokeStyle = "rgba(150,116,70,0.55)"; g.lineWidth = 4; g.strokeRect(26, 26, 460, 588);
      const ink = "#33200f"; g.fillStyle = ink; g.strokeStyle = ink; g.lineCap = "round";
      let y0 = 92;
      if (right) { g.textAlign = "center"; g.font = "italic 700 70px Georgia, serif"; g.fillText("Wednesday", 256, 122); g.font = "italic 46px Georgia, serif"; g.fillText("9 July 1522", 256, 186); y0 = 246; }
      g.lineWidth = 4.5; const end = right ? 404 : 590;
      for (let y = y0; y < end; y += 38) { let x = 54; while (x < 440) { const w = 24 + r() * 54; g.beginPath(); g.moveTo(x, y); for (let u = 0; u <= w; u += 7) g.lineTo(x + u, y + Math.sin((x + u) * 0.42 + y) * 6 * r()); g.stroke(); x += w + 18; } }
      for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(140,100,50,${0.05 + r() * 0.09})`; g.beginPath(); g.arc(r() * 512, r() * 640, 1 + r() * 5, 0, 7); g.fill(); } });
    const edgeM = lam("pageEdge", () => ({ map: ctex("pageEdges", 64, 64, (g) => { g.fillStyle = "#e6d8b2"; g.fillRect(0, 0, 64, 64); g.strokeStyle = "#8f7a50"; g.lineWidth = 3; for (let y = 6; y < 64; y += 11) { g.beginPath(); g.moveTo(0, y); g.lineTo(64, y); g.stroke(); } }) }));
    for (const s of [-1, 1]) { // a thick open book: page block with ruled edges, page face, corner clasps
      const blk = mesh(new THREE.BoxGeometry(0.27, 0.035, 0.33), edgeM, CAB[0] + s * 0.14, 0.927, CAB[2] - 0.5); R.add(blk);
      const top = new THREE.Mesh(new THREE.PlaneGeometry(0.262, 0.322), new THREE.MeshLambertMaterial({ map: pageTex(s > 0), color: "#c4bcae" })); top.rotation.x = -Math.PI / 2; top.position.set(CAB[0] + s * 0.14, 0.9455, CAB[2] - 0.5); top.layers.set(NOINK); R.add(top);
      for (const d of [-1, 1]) R.add(mesh(new THREE.BoxGeometry(0.05, 0.04, 0.05), lam("brass", () => ({ color: "#d8a838" })), CAB[0] + s * 0.305, 0.9, CAB[2] - 0.5 + d * 0.185)); }
    R.add(mesh(new THREE.BoxGeometry(0.018, 0.04, 0.33), lam("spineRibbon", () => ({ color: "#b02a20" })), CAB[0], 0.928, CAB[2] - 0.5));
    const pageM = new THREE.MeshLambertMaterial({ map: pageTex(false), side: THREE.DoubleSide });
    for (let i = 0; i < 1; i++) { const pg = new THREE.Mesh(new THREE.PlaneGeometry(0.25, 0.32), pageM); pg.geometry.translate(0.125, 0, 0); pg.position.set(CAB[0], 0.915, CAB[2] - 0.5); pg.layers.set(NOINK); this.flipPages.push(pg); R.add(pg); }
    R.add(mesh(new THREE.BoxGeometry(0.64, 0.035, 0.4), lam("diaryCover", () => ({ color: "#6a2a1a" })), CAB[0], 0.895, CAB[2] - 0.5));
    { const q = this.quill; // held in his right hand, the nib on the page
      const shaft = mesh(new THREE.CylinderGeometry(0.009, 0.004, 0.44, 8), lam("quillShaft", () => ({ color: "#fff4d8" })), 0, 0.22, 0); q.add(shaft);
      const vane = mesh(new THREE.SphereGeometry(1, 14, 10), plumeM, 0.012, 0.43, 0); vane.scale.set(0.034, 0.09, 0.008); vane.rotation.z = -0.08; q.add(vane);
      R.add(q); }
    R.add(mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.08, 10), M.dark, CAB[0] + 0.4, 0.94, CAB[2] - 0.3));
    // ---- Cape Verde harbour (x = -300): beach, green-brown hills, palms, white houses, a pier, the Victoria at anchor ----
    const sandM = lam("cvSand", () => ({ color: "#e9d2a0" })), hillM = [lam("cvHill0", () => ({ color: "#8aa856" })), lam("cvHill1", () => ({ color: "#a89a62" })), lam("cvHill2", () => ({ color: "#6f9a4a" }))];
    const beach = mesh(new THREE.CylinderGeometry(60, 64, 1.2, 96), sandM, CV[0], 0.1, CV[2] + 60); beach.castShadow = false; R.add(beach); // shore just past the hero: the pier end stands over water
    { const ring = (a0: number, b0: number, o: number, y: number) => { const m = new THREE.Mesh(new THREE.RingGeometry(a0, b0, 160), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: o, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.set(CV[0], y, CV[2] + 60); R.add(m); };
      ring(62.2, 63.1, 0.85, 0.09); ring(63.8, 64.3, 0.4, 0.08); } // surf along the shore
    for (let i = 0; i < 7; i++) { const h = mesh(new THREE.SphereGeometry(18 + (i % 3) * 8, 24, 12), hillM[i % 3], CV[0] - 60 + i * 20, -4, CV[2] + 70 + (i % 2) * 14); h.scale.y = 0.6 + (i % 3) * 0.12; h.castShadow = false; h.layers.set(NOINK); R.add(h); }
    const pierM = lam("pierWood", () => ({ map: rep(planksHD(), 1, 4), color: "#c49a6a" }));
    R.add(mesh(new THREE.BoxGeometry(3.2, 0.2, 22), pierM, CV[0], 1.0, CV[2] + 2));
    for (let i = 0; i < 8; i++) for (const s of [-1, 1]) R.add(mesh(new THREE.CylinderGeometry(0.14, 0.14, 2.4, 8), M.mast, CV[0] + s * 1.5, 0.0, CV[2] - 8 + i * 3));
    { const bx = CV[0] + 40, bz = CV[2] - 4; // a real rowing boat: plank floor, gunwale and two benches (no sea showing inside)
      const floor = mesh(new THREE.CircleGeometry(1, 40), M.deck, bx, 0.27, bz); floor.rotation.x = -Math.PI / 2; floor.scale.set(0.75, 2.05, 1); R.add(floor);
      const rim = mesh(new THREE.TorusGeometry(1, 0.06, 8, 56), M.mast, bx, 0.37, bz); rim.rotation.x = -Math.PI / 2; rim.scale.set(0.8, 2.2, 1); R.add(rim);
      for (const d of [-0.7, 0.7]) R.add(mesh(new THREE.BoxGeometry(1.46, 0.07, 0.3), M.mast, bx, 0.36, bz + d)); }
    for (let i = 0; i < 8; i++) { const sd = i % 2 ? 1 : -1, x = CV[0] + sd * (17 + (i % 3) * 2), z = CV[2] + 7 + Math.floor(i / 2) * 6.5; // houses round both sides of the bay
      const w = 3.6 + (i % 3), hh = 3 + (i % 2) * 1.2, wallS = lam("hS" + (i % 4), () => ({ map: facadeHD("cvHouse" + (i % 4), 6, 6, { wall: walls[i % 4], shutter: ["#2f5fb8", "#3f8a4a", "#8a3a2a", "#2f5fb8"][i % 4], door: true }) }));
      R.add(mesh(new THREE.BoxGeometry(4, hh, w), wallS, x, 0.7 + hh / 2, z));
      const rf = mesh(new THREE.ConeGeometry(w * 0.78, 1.5, 4, 1), lam("roof" + (i % 3), () => ({ map: roofHD(roofs[i % 3]) })), x, 0.7 + hh + 0.75, z); rf.rotation.y = Math.PI / 4; rf.scale.x = 0.72; R.add(rf); }
    for (let i = 0; i < 12; i++) { const w = 4 + (i % 3) * 1.2, h2 = 3.2 + (i % 3) * 1.2, x = CV[0] - 26 + i * 5.2 + rr() * 1.5, z = CV[2] + 34 + (i % 2) * 7;
      const wallM = lam("hW" + (i % 4), () => ({ map: facadeHD("cvHouse" + (i % 4), 6, 6, { wall: walls[i % 4], shutter: ["#2f5fb8", "#3f8a4a", "#8a3a2a", "#2f5fb8"][i % 4], door: true }) }));
      R.add(mesh(new THREE.BoxGeometry(w, h2, 4), wallM, x, 0.7 + h2 / 2, z));
      const rf = mesh(new THREE.ConeGeometry(w * 0.78, 1.5, 4, 1), lam("roof" + (i % 3), () => ({ map: roofHD(roofs[i % 3]) })), x, 0.7 + h2 + 0.75, z); rf.rotation.y = Math.PI / 4; rf.scale.z = 0.72; R.add(rf); }
    { const I = this.isle, ix = -14, iz = 92;
      const b = mesh(new THREE.CylinderGeometry(30, 33, 1.6, 48), sandM, ix, 0, iz); b.castShadow = false; I.add(b);
      for (let i = 0; i < 4; i++) { const h = mesh(new THREE.SphereGeometry(9 + (i % 3) * 4, 24, 12), hillM[i % 3], ix - 18 + i * 12, -1.5, iz + 12 + (i % 2) * 7); h.scale.y = 0.75; h.castShadow = false; h.layers.set(NOINK); I.add(h); }
      const wall = lam("isleWall", () => ({ color: "#fff1d8" })), roof = lam("isleRoof", () => ({ color: "#d8602a" }));
      for (let i = 0; i < 9; i++) { const hx = ix - 17 + i * 4.3, hz = iz - 20 + (i % 3) * 2.2, hh = 1.7 + (i % 2) * 0.7;
        I.add(mesh(new THREE.BoxGeometry(2.6, hh, 2.2), wall, hx, 0.8 + hh / 2, hz)); const r = mesh(new THREE.ConeGeometry(2.1, 1.2, 4), roof, hx, 0.8 + hh + 0.6, hz); r.rotation.y = Math.PI / 4; I.add(r); }
      R.add(I); }
    this.anchored = makeShip(true, { ...M, sail: sailM(true, false), sailX: sailM(true, true) }); this.anchored.g.position.set(CV[0] - 11, 0, CV[2] - 44); this.anchored.g.rotation.y = 1.5; // the ship he just left, out beyond the pier
    R.add(this.anchored.g);
    // palms on the island
    const frondT = ctex("frondT2", 512, 1024, (g) => { g.clearRect(0, 0, 512, 1024); g.lineCap = g.lineJoin = "round";
      // one whole leaf: overlapping leaflets with shallow tips, so it never breaks into slivers far away
      const half = (y: number) => 236 * Math.sin(Math.PI * Math.min(1, (y + 30) / 1060)) ** 0.55;
      for (const sx of [-1, 1]) { g.fillStyle = sx < 0 ? "#3f9a34" : "#58b83e"; g.beginPath(); g.moveTo(256, 8);
        for (let y = 24; y < 960; y += 62) { g.quadraticCurveTo(256 + sx * half(y) * 0.8, y + 10, 256 + sx * half(y + 44), y + 78); g.lineTo(256 + sx * half(y + 50) * 0.72, y + 66); }
        g.lineTo(256, 1018); g.closePath(); g.fill(); g.strokeStyle = "#1f5a22"; g.lineWidth = 9; g.stroke();
        g.strokeStyle = "rgba(22,80,30,0.55)"; g.lineWidth = 6; for (let y = 60; y < 930; y += 62) { g.beginPath(); g.moveTo(256, y); g.quadraticCurveTo(256 + sx * half(y) * 0.5, y + 24, 256 + sx * half(y + 40) * 0.86, y + 66); g.stroke(); } }
      g.strokeStyle = "#8aa638"; g.lineWidth = 16; g.beginPath(); g.moveTo(256, 4); g.lineTo(256, 1008); g.stroke(); });
    const frondM = twoTone(new THREE.MeshLambertMaterial({ map: frondT, alphaTest: 0.45, side: THREE.DoubleSide }));
    const trunkT = ctex("trunkT", 64, 256, (g) => { for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#8a6238" : "#a47a48"; g.fillRect(0, i * 16, 64, 16); g.fillStyle = "#6e4a28"; g.fillRect(0, i * 16 + 13, 64, 3); } });
    trunkT.wrapS = trunkT.wrapT = THREE.RepeatWrapping; trunkT.repeat.set(2, 3);
    const trunkM = twoTone(new THREE.MeshLambertMaterial({ map: trunkT }));
    const frondGeo = (L: number, W: number, a: number, lift: number) => {
      const N = 28, dir = V(Math.cos(a), 0, Math.sin(a)), side = V(-Math.sin(a), 0, Math.cos(a)), pos: number[] = [], uv: number[] = [], idx: number[] = [];
      for (let i = 0; i <= N; i++) { const t2 = i / N, w = W * Math.sin(Math.PI * Math.min(1, t2 * 1.08 + 0.04)) ** 0.7;
        const c = V(0, 0, 0).addScaledVector(dir, t2 * L); c.y = Math.sin(t2 * Math.PI * 0.7) * lift - t2 * t2 * L * 0.55;
        for (const k of [-1, 0, 1]) { const q = c.clone().addScaledVector(side, k * w * 0.5); q.y += k === 0 ? 0.06 * W : 0; pos.push(q.x, q.y, q.z); uv.push(0.5 + k * 0.5, t2); } }
      for (let i = 0; i < N; i++) for (let k = 0; k < 2; k++) { const a0 = i * 3 + k, b0 = a0 + 3; idx.push(a0, b0, a0 + 1, a0 + 1, b0, b0 + 1); }
      const g2 = new THREE.BufferGeometry(); g2.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g2.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g2.setIndex(idx); g2.computeVertexNormals(); return g2; };
    const palm = (x: number, z: number, h: number, lean: number) => {
      const top = V(x + lean * h * 0.25, h, z + lean * h * 0.1);
      const tc = new THREE.QuadraticBezierCurve3(V(x, 0.5, z), V(x + lean * h * 0.02, h * 0.55, z), top);
      const tr = new THREE.Mesh(new THREE.TubeGeometry(tc, 40, 0.2 * (h / 7), 16, false), trunkM); tr.castShadow = true; tr.layers.set(NOINK); R.add(tr);
      for (let k = 0; k < 11; k++) { const fm = new THREE.Mesh(frondGeo(2.6 + rr() * 1.2, 1.1, (k / 11) * Math.PI * 2 + rr() * 0.4, 0.5 + rr() * 0.6), frondM); fm.position.copy(top); fm.castShadow = true; fm.layers.set(NOINK); R.add(fm); }
      for (let k = 0; k < 4; k++) { const an = k * 1.7, nut = mesh(new THREE.SphereGeometry(0.19 * (h / 7), 16, 12), lam("coco", () => ({ color: "#7a5a2a" })), top.x + Math.cos(an) * 0.22, top.y - 0.16, top.z + Math.sin(an) * 0.22); R.add(nut); } };
    for (const [dx, dz, h, ln] of [[-8, 16, 7, 1], [-4, 20, 6, -1], [6, 15, 7.5, 0.6], [10, 22, 6.2, -0.8], [-14, 24, 7.2, 0.7], [15, 18, 5.8, 1], [-20, 30, 6.5, -1], [22, 28, 7, 0.5]] as const) palm(CV[0] + dx, CV[2] + dz, h, ln);
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }
  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    // the Victoria rides the swell; every ship's sails breathe and pennants stream
    const sp = shipPose(f); this.vic.g.position.set(0, sp.heave, 0); this.vic.g.rotation.set(sp.pitch, 0, sp.roll);
    for (const [nm, ph] of [["foam1", 0], ["foam2", 2]] as const) { const fm = this.vic.g.getObjectByName(nm)!; fm.position.y = 0.05 - sp.heave; fm.position.z = 0.12 * Math.sin((f / 30) * 2.2 + ph); fm.scale.x = 1 + 0.02 * Math.sin((f / 30) * 3 + ph); }
    this.anchored.g.position.y = 0.06 * Math.sin(t * 1.1); this.anchored.g.rotation.z = 0.015 * Math.sin(t * 0.9);
    this.fleet.forEach((sh, i) => { sh.g.position.y = 0.07 * Math.sin(t * 1.3 + i); sh.g.rotation.z = 0.02 * Math.sin(t * 1.1 + i * 2); });
    for (const sh of [this.vic, ...this.fleet, this.anchored]) { sh.sails.forEach((sl, i) => (sl.scale.z = 1 + 0.12 * Math.sin(t * 2.2 + i))); sh.pennants.forEach((pn, i) => { const p = pn.geometry.attributes.position;
      for (let k = 0; k < p.count; k++) { const x = p.getX(k); p.setZ(k, 0.12 * Math.sin(t * 7 + x * 4 + i) * (-x / 1.4)); } p.needsUpdate = true; }); }
    this.night.visible = id === 5; this.isle.visible = id === 1;
    { const w = id === 7 && t * 30 >= 0 ? Math.sin(t * 11) * 0.012 : 0; // writing strokes: nib on the page, shaft through his fist
      const nib = new THREE.Vector3(CAB[0] + 0.09 + w, 0.949, CAB[2] - 0.5), hand = new THREE.Vector3(CAB[0] + 0.213 + w * 0.5, 1.084, CAB[2] - 0.74);
      this.quill.position.copy(nib); this.quill.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), hand.sub(nib).normalize()); }
    this.flipPages.forEach((pg, i) => { const u = ((t * 0.9 + i / 3) % 1); pg.rotation.set(-Math.PI / 2, 0, 0); pg.rotateY(-Math.PI * Math.min(1, u * 1.3)); pg.visible = false; });
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll); cam.fov = c.fov; cam.near = 0.12; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const focus = V(...c.look), dist = cam.position.distanceTo(focus); cam.layers.enable(NOINK);
    const fw = focus.clone().sub(cam.position); fw.y = 0; fw.normalize();
    const az = THREE.MathUtils.degToRad(s.sunAz ?? L.az), el = THREE.MathUtils.degToRad(s.sunEl ?? L.el);
    const hx = fw.x * Math.cos(az) - fw.z * Math.sin(az), hz = fw.z * Math.cos(az) + fw.x * Math.sin(az);
    const sunDir = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI; this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    const Rr = THREE.MathUtils.clamp(dist * 1.15 + 9, 14, 95); this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera; sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift); TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad; CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms; K.sky.c.forEach((h: string, i: number) => untone(h, su["c" + i].value)); const e = K.sky.e.map((deg: number) => THREE.MathUtils.degToRad(deg)); su.e.value.set(e[1], e[2], e[3], e[4]);
    this.sky.position.copy(cam.position); untone(L.fog, this.fog.color); this.fog.near = L.fogNear; this.fog.far = L.fogFar; scene.fog = this.fog; scene.background = null;
    const W = this.WU, wc = K.water; untone(wc.near, W.wNearC.value); untone(wc.mid, W.wMidC.value); untone(wc.far, W.wFarC.value); untone(wc.crest, W.wCrest.value); untone(wc.trough, W.wTrough.value); untone(wc.glint, W.wGlint.value);
    W.wShade.value.set(...wc.shade); W.wTime.value = t;
    this.ember.emissive.setRGB(3.4 + Math.sin(t * 9) * .5, 1.8 + Math.sin(t * 7) * .2, .4);
    // cast
    const right = V(0, 0, 0).setFromMatrixColumn(cam.matrixWorld, 0);
    const st: Stage = stageAt(id, t, { pos: cam.position, right, sun: sunDir });
    this.frustum.setFromProjectionMatrix(this.m4.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
    let ai = 0; const used: Actor[] = [];
    for (const p of st.places) { const sc2 = p.scale ?? 1; if (!this.frustum.intersectsSphere(this.sph.set(this.v.set(p.x, p.y + 1.1 * sc2, p.z), 3.5 * sc2))) continue;
      const a = this.actor(ai++); const [w, h, k] = p.size ?? [300, 500, 0.5]; a.r = this.pool.req(p.key, w, h, k, p.draw); a.mesh.visible = true; a.mesh.position.set(p.x, p.y, p.z);
      a.mesh.rotation.set(0, p.yaw ?? Math.atan2(cam.position.x - p.x, cam.position.z - p.z), p.roll ?? 0); a.mesh.scale.set(p.mirror ? -sc2 : sc2, sc2, sc2); a.mesh.castShadow = L.actorShadow; used.push(a); }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0; const fused: Fx[] = [];
    for (const p of st.fx) { const e2 = this.fx(fi++); e2.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw); e2.use(!!p.soft); e2.mesh.visible = true; e2.mesh.position.set(p.x, p.y, p.z);
      if (p.flat) e2.mesh.rotation.set(-Math.PI / 2, 0, p.rot ?? 0); else { e2.mesh.quaternion.copy(cam.quaternion); e2.mesh.rotateZ(p.rot ?? 0); } e2.mesh.scale.set(p.w, p.h, 1); fused.push(e2); }
    for (let i = fi; i < this.fxs.length; i++) this.fxs[i].mesh.visible = false;
    this.pool.flush(); for (const a of used) a.bind(); for (const e3 of fused) e3.bind();
    return focus;
  }
}

const WATER_DECL = `#include <common>
varying vec3 vWP;
uniform vec3 wNearC, wMidC, wFarC, wCrest, wTrough, wGlint, wShade;
uniform sampler2D wNearTex, wFarTex;
uniform float wTime;`;
const WATER_COL = `
  vec3 wV = vWP - cameraPosition;
  float wd = length(wV);
  float wDep = asin(clamp(-wV.y / wd, 0.0, 1.0));
  float wf = 1.0 - smoothstep(0.0, 0.42, wDep);
  vec3 wc = mix(mix(wNearC, wMidC, smoothstep(0.0, 0.55, wf)), wFarC, smoothstep(0.55, 1.0, wf));
  vec2 wp = vWP.xz + vec2(0.0, 0.9 * wTime);
  vec4 mk = mix(texture2D(wNearTex, wp / 8.0), texture2D(wFarTex, wp / 40.0 + 0.37), smoothstep(25.0, 90.0, wd));
  wc = mix(wc, wTrough, mk.g * 0.6);
  wc = mix(wc, wCrest, mk.r * 0.75);
  wc = mix(wc, wGlint, mk.b * (0.3 + 0.5 * wf));
  diffuseColor.rgb = wc;`;
