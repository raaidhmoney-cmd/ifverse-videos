// The Roman building site as one three.js scene, lit with the template's two-tone light rig.
import * as THREE from "three";
import { lam, V } from "../bridge/build";
import { rep, ctex, stoneHD, grassHD, cobbleHD, planksHD, beamHD, cloudHD } from "../bridge/paint";
import { LIGHTS as BL, LOOK as BK } from "../bridge/lights";
const LIGHTS: any = { ...BL,
  night: { ...BL.day, el: 38, lit: [0.62, 0.72, 1.12], shade: [0.13, 0.15, 0.34], lift: [0.03, 0.05, 0.14], charTint: [0.62, 0.7, 1.0], charShade: 0.8, sideTint: [0.7, 0.75, 1.0], blob: [0.5, 0.5, 0.7],
    fog: "#2a3a66", fogNear: 20, fogFar: 160, sunCol: "#9fb6ff", sunI: 1.6, sky: "#5a6aa8", ground: "#2a2a44", hemiI: 0.45 },
  overcast: { ...BL.day, el: 55, lit: [1.18, 1.18, 1.22], shade: [0.42, 0.44, 0.55], lift: [0.06, 0.07, 0.12], charTint: [0.9, 0.9, 0.95], fog: "#aab4c4", fogNear: 25, fogFar: 260, sunCol: "#e8ecf5", sunI: 1.6, hemiI: 0.8 },
};
const LOOK: any = { ...BK,
  night: { ...BK.day, sky: { c: ["#3a4a80", "#2c3a70", "#1f2c5c", "#182450", "#101a3c"], e: [0, 3, 8, 16, 40] }, cloud: { lit: "#6a78a8", mid: "#4a5888", shade: "#323e6a" }, sat: 0.95 },
  overcast: { ...BK.day, sky: { c: ["#c8d0dc", "#b8c2d2", "#a8b4c8", "#98a6bc", "#8898b0"], e: [0, 3, 8, 16, 40] }, cloud: { lit: "#e6e9ef", mid: "#ccd2dc", shade: "#aeb6c6" }, sat: 0.9 },
};
import { TONE, CHAR, untone, twoTone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { SHOTS, FPS, camAt, stageAt, sledAt, moundAt, pourAt, HX, HY, HZ } from "./story";
import { tombPainting } from "./fx2";
import { Stage } from "./cast2";

const mesh = (g: THREE.BufferGeometry, m: THREE.Material, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
export const DOME: [number, number, number] = [4, 0, -72];
export const CRACK: [number, number, number] = [-14.15, 8.2, -61.1];
export const PIT: [number, number, number] = [1.2, 0, 3.0];

export class World {
  root = new THREE.Group();
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private fog = new THREE.Fog("#b8d0ec", 25, 420);
  private clouds: THREE.Mesh[] = [];
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private sph = new THREE.Sphere(); private v = new THREE.Vector3();
  private ember: THREE.MeshLambertMaterial;
  private sled = new THREE.Group(); private mound: THREE.Mesh; private pjar: THREE.Mesh; private water: THREE.Mesh; private waterTex: THREE.Texture; private drops: THREE.Mesh[] = []; private wet: THREE.Mesh; private curve: THREE.QuadraticBezierCurve3;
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
    const cm = [0, 1, 2, 3].map((k) => cloudHD(k, BK.day.cloud));
    for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2 + 0.3, d = 620 + (i % 3) * 60; const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: cm[i % 4], color: new THREE.Color(1.1, 1.1, 1.1), transparent: true, depthWrite: false, fog: false }));
      const w = 130 + (i % 4) * 30; m.position.set(Math.cos(a) * d, 120 + (i % 4) * 38, Math.sin(a) * d); m.scale.set(w, w / 2, 1); m.layers.set(NOINK); this.clouds.push(m); R.add(m); }
    // ---- materials ----
    const sandT = rep(ctex("sandE2", 1024, 1024, (g, r) => { g.fillStyle = "#ebca90"; g.fillRect(0, 0, 1024, 1024); for (let k = 0; k < 46; k++) { const y0 = k * 22.3 + r() * 6; g.strokeStyle = k % 2 ? "rgba(196,150,92,0.35)" : "rgba(255,236,196,0.45)"; g.lineWidth = 3 + r() * 3; g.beginPath(); for (let x = 0; x <= 1024; x += 16) g.lineTo(x, y0 + Math.sin(x / 70 + k) * 7); g.stroke(); } for (let i = 0; i < 6000; i++) { g.fillStyle = ["#d8b276", "#f4d9a6", "#cfa368", "#f8e2b6", "#b98e58"][i % 5]; const sz = 1.5 + r() * 4; g.fillRect(r() * 1024, r() * 1024, sz, sz * .7); } for (let i = 0; i < 60; i++) { g.fillStyle = "#a8875c"; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 4 + r() * 7, 3 + r() * 4, r() * 3, 0, 7); g.fill(); } }), 60, 60);
    const sand = lam("sandE", () => ({ map: sandT }));
    const sandst = lam("sandst", () => ({ map: stoneHD("sandst", ["#e2bd85", "#d9b27a", "#e8c896", "#cfa56c"], "#b08a58") }));
    const wood = lam("beamHD", () => ({ map: beamHD() }));
    const planks = lam("planksHD", () => ({ map: rep(planksHD(), 1, 1) }));
    const rope = lam("rope", () => ({ color: "#a8743e" }));
    const leaf = lam("palm", () => ({ color: "#4f9a3c" })), bark = lam("palmBark", () => ({ color: "#8a6238" }));
    const blue = lam("nemesBlue", () => ({ color: "#2f5fb8" })), gold = lam("nemesGold", () => ({ color: "#e8b83a" }));
    const terra = lam("terra", () => ({ color: "#c8743e" }));
    this.ember = twoTone(new THREE.MeshLambertMaterial({ color: "#ff8a20", emissive: new THREE.Color(3.2, 1.4, 0.2) }));
    // ---- desert ----
    const g0 = mesh(new THREE.PlaneGeometry(1800, 1800), sand); g0.rotation.x = -Math.PI / 2; R.add(g0);
    for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2, d = 140 + (i % 4) * 60; const h = mesh(new THREE.SphereGeometry(40 + (i % 3) * 22, 28, 12), lam("dune" + (i % 3), () => ({ color: ["#e6bd7c", "#dcb070", "#eccb92"][i % 3] })), Math.cos(a) * d, -14, Math.sin(a) * d - 40); h.scale.y = 0.42; h.castShadow = false; R.add(h); }
    for (const [x, z, s] of [[-90, -300, 1], [40, -360, 0.75], [140, -420, 0.55]] as const) { const p = mesh(new THREE.ConeGeometry(75 * s, 95 * s, 4, 1), sandst, x, 47.5 * s, z); p.rotation.y = Math.PI / 4; p.castShadow = false; R.add(p); }
    // ---- IFVERSE v3 dressing: real palms, tufts of grass with little flowers, pebbles, an oasis pond, puffy 3D clouds ----
    let sd = 9127; const rr = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
    const frondT = ctex("frondT", 256, 512, (g) => { g.clearRect(0, 0, 256, 512); g.strokeStyle = "#3f8a2e"; g.lineCap = "round";
      for (let y = 20; y < 500; y += 11) { const w = 118 * Math.sin(Math.PI * (y / 512)) ** 0.5; g.lineWidth = 9; for (const sx of [-1, 1]) { g.strokeStyle = sx < 0 ? "#3f8f30" : "#5aae3c"; g.beginPath(); g.moveTo(128, y); g.quadraticCurveTo(128 + sx * w * 0.6, y + 6, 128 + sx * w, y + 26); g.stroke(); } }
      g.strokeStyle = "#6a8a2a"; g.lineWidth = 8; g.beginPath(); g.moveTo(128, 0); g.lineTo(128, 512); g.stroke(); });
    const frondM = twoTone(new THREE.MeshLambertMaterial({ map: frondT, alphaTest: 0.45, side: THREE.DoubleSide }));
    const trunkT = ctex("trunkT", 64, 256, (g) => { for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#8a6238" : "#a47a48"; g.fillRect(0, i * 16, 64, 16); g.fillStyle = "#6e4a28"; g.fillRect(0, i * 16 + 13, 64, 3); } });
    trunkT.wrapS = trunkT.wrapT = THREE.RepeatWrapping; trunkT.repeat.set(2, 3);
    const trunkM = twoTone(new THREE.MeshLambertMaterial({ map: trunkT }));
    const nutM = lam("coconut", () => ({ color: "#6b4a2a" }));
    const frondGeo = (L: number, W: number, a: number, lift: number) => {
      const N = 14, dir = V(Math.cos(a), 0, Math.sin(a)), side = V(-Math.sin(a), 0, Math.cos(a)), pos: number[] = [], uv: number[] = [], idx: number[] = [];
      for (let i = 0; i <= N; i++) { const t2 = i / N, w = W * Math.sin(Math.PI * Math.min(1, t2 * 1.08 + 0.04)) ** 0.7;
        const c = V(0, 0, 0).addScaledVector(dir, t2 * L); c.y = Math.sin(t2 * Math.PI * 0.7) * lift - t2 * t2 * L * 0.55;
        for (const k of [-1, 0, 1]) { const q = c.clone().addScaledVector(side, k * w * 0.5); q.y += k === 0 ? 0.06 * W : 0; pos.push(q.x, q.y, q.z); uv.push(0.5 + k * 0.5, t2); } }
      for (let i = 0; i < N; i++) for (let k = 0; k < 2; k++) { const a0 = i * 3 + k, b0 = a0 + 3; idx.push(a0, b0, a0 + 1, a0 + 1, b0, b0 + 1); }
      const g2 = new THREE.BufferGeometry(); g2.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g2.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g2.setIndex(idx); g2.computeVertexNormals(); return g2; };
    const palm = (x: number, z: number, h: number, lean: number) => {
      const top = V(x + lean * h * 0.25, h, z + lean * h * 0.1);
      const tc = new THREE.QuadraticBezierCurve3(V(x, 0, z), V(x + lean * h * 0.02, h * 0.55, z), top);
      const tr = new THREE.Mesh(new THREE.TubeGeometry(tc, 20, 0.2 * (h / 7), 10, false), trunkM); tr.castShadow = true; tr.layers.set(NOINK); R.add(tr);
      for (let k = 0; k < 11; k++) { const fm = new THREE.Mesh(frondGeo(2.6 + rr() * 1.2, 1.1, (k / 11) * Math.PI * 2 + rr() * 0.4, 0.5 + rr() * 0.6), frondM); fm.position.copy(top); fm.castShadow = true; fm.layers.set(NOINK); R.add(fm); }
      for (let k = 0; k < 4; k++) { const n = mesh(new THREE.SphereGeometry(0.16, 10, 8), nutM, top.x + Math.cos(k * 1.7) * 0.22, top.y - 0.2, top.z + Math.sin(k * 1.7) * 0.22); R.add(n); } };
    for (const [x, z, h, ln] of [[14, -12, 7.5, 1], [16.5, -15, 6.2, -1], [18, -20, 8, 0.6], [-16, -26, 7, -1], [-18.5, -23, 5.8, 1], [-20, -8, 7.6, 0.5], [24, 6, 7, -0.8], [21, 3, 5.5, 1], [-13, 14, 6.8, 1], [11, 18, 7.2, -1], [-26, 4, 6.4, 0.7]] as const) palm(x, z, h, ln);
    // oasis pond on the right, ringed with greener grass and reeds
    const pondM = twoTone(new THREE.MeshLambertMaterial({ color: "#3aa6d8", emissive: new THREE.Color(0.05, 0.18, 0.3) }));
    const pond = new THREE.Mesh(new THREE.CircleGeometry(1, 48), pondM); pond.rotation.x = -Math.PI / 2; pond.scale.set(7, 4.2, 1); pond.position.set(19, 0.03, -16); pond.layers.set(NOINK); R.add(pond);
    // grass tufts: blades with a dark root and a light tip, instanced, no ink line
    const tuftGeo = (() => { const pos: number[] = [], col: number[] = [], nor: number[] = [], idx: number[] = []; let v0 = 0;
      for (let b = 0; b < 12; b++) { const a = (b / 12) * Math.PI * 2 + 0.3 * Math.sin(b * 5.1), lean = 0.25 + 0.3 * ((b * 37) % 10) / 10, h = 0.55 + 0.4 * ((b * 53) % 10) / 10, w = 0.075;
        const dx = Math.cos(a), dz = Math.sin(a), sx = -dz, sz = dx;
        for (let i = 0; i <= 3; i++) { const t2 = i / 3, ww = w * (1 - t2 * 0.92), bx = dx * (lean * t2 * t2 + 0.03), bz = dz * (lean * t2 * t2 + 0.03), y = h * t2;
          for (const k of [-1, 1]) { pos.push(bx + sx * ww * k, y, bz + sz * ww * k); nor.push(0, 1, 0); const c = 0.55 + 0.45 * t2; col.push(c, c, c); } }
        for (let i = 0; i < 3; i++) { const q = v0 + i * 2; idx.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); } v0 += 8; }
      const g2 = new THREE.BufferGeometry(); g2.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g2.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3)); g2.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g2.setIndex(idx); return g2; })();
    const tuftM = twoTone(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }));
    // keep every camera's view of the action clear: no tuft between a camera and what it looks at
    const views: [number, number, number, number, number, number][] = [];
    for (const sh of SHOTS) if (sh.id <= 8 || sh.id === 12) for (let f = sh.a; f < sh.b; f += 6) { const c = camAt(sh.id, f); views.push([c.pos[0], c.pos[1], c.pos[2], c.look[0], c.look[1], c.look[2]]); }
    const blocks = (x: number, z: number, hgt: number) => { for (const [px, py, pz, lx, ly, lz] of views) { const vx = lx - px, vz = lz - pz, L2 = vx * vx + vz * vz; const t2 = Math.max(0, Math.min(1, ((x - px) * vx + (z - pz) * vz) / L2));
        const ex = px + vx * t2 - x, ez = pz + vz * t2 - z, ly2 = py + (ly - py) * t2; if (ex * ex + ez * ez < 0.55 * 0.55 && ly2 < hgt + 0.35) return true; if ((x - px) ** 2 + (z - pz) ** 2 < 0.45) return true; } return false; };
    const TU: [number, number, number, number][] = [];
    const tryTuft = (x: number, z: number, s: number) => { if (Math.abs(x) < 2.25 || TU.length >= 7000) return; if (blocks(x, z, 0.5 * s) && Math.abs(x) < 9) return; TU.push([x, z, s, rr()]); };
    for (let i = 0; i < 6000; i++) { const sdx = rr() < 0.5 ? -1 : 1, x = sdx * (2.3 + 7 * rr() ** 1.6), z = -62 + 104 * rr(); tryTuft(x, z, 0.28 + 0.32 * rr()); }
    for (let i = 0; i < 900; i++) { const x = (rr() * 2 - 1) * 34, z = -70 + 120 * rr(); tryTuft(x, z, 0.35 + 0.4 * rr()); }
    for (let i = 0; i < 500; i++) { const a = rr() * Math.PI * 2, r2 = 1 + 0.5 * rr(); tryTuft(19 + Math.cos(a) * 7 * r2, -16 + Math.sin(a) * 4.2 * r2, 0.5 + 0.5 * rr()); }
    const tufts = new THREE.InstancedMesh(tuftGeo, tuftM, TU.length), m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), e4 = new THREE.Euler(), cc = new THREE.Color();
    const dry = [new THREE.Color("#8fa23e"), new THREE.Color("#a6b04a"), new THREE.Color("#7f9a3a"), new THREE.Color("#b9a85a")], green = [new THREE.Color("#4f9e34"), new THREE.Color("#63b23c"), new THREE.Color("#3f8c2e")];
    TU.forEach(([x, z, s2, k], i) => { const oasis = (x - 19) ** 2 / 64 + (z + 16) ** 2 / 25 < 1.7 || Math.hypot(x - 15, z + 13) < 4 || Math.hypot(x + 18, z + 22) < 3.5;
      m4.compose(V(x, 0, z), q4.setFromEuler(e4.set(0, k * 6.28, 0)), V(s2 * (0.9 + 0.3 * k), s2, s2 * (0.9 + 0.3 * k))); tufts.setMatrixAt(i, m4);
      cc.copy((oasis ? green : dry)[Math.floor(k * 97) % (oasis ? 3 : 4)]); tufts.setColorAt(i, cc); });
    tufts.layers.set(NOINK); tufts.frustumCulled = false; tufts.receiveShadow = true; R.add(tufts);
    // little desert flowers on some tufts, pebbles along the road edges
    const flowerGeo = new THREE.IcosahedronGeometry(1, 0); const FL: number[][] = [];
    TU.forEach(([x, z, s2, k]) => { if (k < 0.22 && Math.abs(x) < 12) FL.push([x + (k - 0.1) * 0.3, 0.44 * s2 + 0.05, z + (0.1 - k) * 0.3, k]); });
    const flowers = new THREE.InstancedMesh(flowerGeo, twoTone(new THREE.MeshLambertMaterial({ color: "#ffffff", emissive: new THREE.Color(0.18, 0.12, 0.06) })), FL.length);
    const fcol = [new THREE.Color("#e8432e"), new THREE.Color("#f4c430"), new THREE.Color("#f6f0e2"), new THREE.Color("#e86aa0")];
    FL.forEach(([x, y, z, k], i) => { m4.compose(V(x, y, z), q4.identity(), V(0.045, 0.03, 0.045)); flowers.setMatrixAt(i, m4); flowers.setColorAt(i, fcol[Math.floor(k * 400) % 4]); });
    flowers.layers.set(NOINK); flowers.frustumCulled = false; R.add(flowers);
    const PB: number[][] = []; for (let i = 0; i < 1400; i++) { const sdx = rr() < 0.5 ? -1 : 1, x = sdx * (1.75 + 9 * rr() ** 2), z = -62 + 104 * rr(); if (blocks(x, z, 0.1) && Math.abs(x) < 4) continue; PB.push([x, z, 0.03 + 0.08 * rr() ** 2, rr()]); }
    const pebbles = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), twoTone(new THREE.MeshLambertMaterial({ color: "#ffffff" })), PB.length);
    const pcol = [new THREE.Color("#c9a774"), new THREE.Color("#b89464"), new THREE.Color("#d8bf94"), new THREE.Color("#9c8a76")];
    PB.forEach(([x, z, r2, k], i) => { m4.compose(V(x, r2 * 0.25, z), q4.setFromEuler(e4.set(k, k * 5, 0)), V(r2 * 1.3, r2 * 0.6, r2)); pebbles.setMatrixAt(i, m4); pebbles.setColorAt(i, pcol[Math.floor(k * 40) % 4]); });
    pebbles.layers.set(NOINK); pebbles.frustumCulled = false; pebbles.receiveShadow = true; R.add(pebbles);
    // puffy 3D clouds (replace the flat cloud cards)
    for (const m of this.clouds) m.visible = false;
    const cloudM = new THREE.MeshLambertMaterial({ color: "#ffffff", emissive: new THREE.Color("#8d9cbc"), emissiveIntensity: 0.62, fog: false });
    for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2 + 0.2, d = 560 + (i % 3) * 70, cx = Math.cos(a) * d, cz = Math.sin(a) * d, cy = 110 + (i % 4) * 34, w = 40 + (i % 3) * 14;
      const grp = new THREE.Group(); grp.position.set(cx, cy, cz); grp.lookAt(0, cy, 0);
      for (let k = 0; k < 9; k++) { const r2 = w * (0.38 + 0.3 * rr()), b = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), cloudM); b.scale.set(r2, r2 * 0.82, r2); b.position.set((k / 8 - 0.5) * w * 2.4 + (rr() - 0.5) * w * 0.3, Math.sin((k / 8) * Math.PI) * w * 0.45 * (0.6 + rr() * 0.5), (rr() - 0.5) * w * 0.4); b.layers.set(NOINK); grp.add(b); }
      const base = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 10), cloudM); base.scale.set(w * 1.5, w * 0.28, w * 0.5); base.layers.set(NOINK); grp.add(base); R.add(grp); }
    // ---- the sledge with the seated colossus (front faces -z), plus ropes forward ----
    const S = this.sled; R.add(S);
    for (const x of [-1.15, 1.15]) S.add(mesh(new THREE.BoxGeometry(.36, .34, 7.2), wood, x, .17, 0));
    for (let i = 0; i < 9; i++) S.add(mesh(new THREE.BoxGeometry(2.8, .14, .55), planks, 0, .4, -3.2 + i * .8));
    // ---- the seated colossus of a pharaoh (front faces -z): throne, kilt, collar, striped headdress, carved face ----
    const stripes = lam("nemesStripe", () => ({ map: ctex("nemesStripe", 256, 256, (g) => { for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#e8b83a" : "#2f5fb8"; g.fillRect(0, i * 16, 256, 16); } }) }));
    const kiltM = lam("kiltStone", () => ({ color: "#efe3c8" }));
    const dark = lam("eyeDark", () => ({ color: "#2a1a10" })), eyeW = lam("eyeWhite", () => ({ color: "#fbf6ea" })), lipM = lam("lipStone", () => ({ color: "#b0603a" }));
    S.add(mesh(new THREE.BoxGeometry(2.4, .9, 3.4), sandst, 0, .92, .9));           // pedestal
    S.add(mesh(new THREE.BoxGeometry(2.3, 3.8, .55), sandst, 0, 3.25, 2.45));        // throne back
    S.add(mesh(new THREE.BoxGeometry(2.2, 1.1, 2.0), sandst, 0, 1.92, 1.35));        // seat
    for (const x of [-.48, .48]) {
      const th = mesh(new THREE.CapsuleGeometry(.42, 1.2, 6, 16), sandst, x, 2.7, .75); th.rotation.x = Math.PI / 2; S.add(th);   // thighs
      S.add(mesh(new THREE.CapsuleGeometry(.34, 1.0, 6, 16), sandst, x, 1.95, -.15));                                          // shins
      S.add(mesh(new THREE.BoxGeometry(.5, .26, .85), sandst, x, 1.5, -.5));                                                    // feet
      const fa = mesh(new THREE.CapsuleGeometry(.2, .9, 6, 12), sandst, x * 2.05, 3.2, .55); fa.rotation.x = Math.PI / 2; S.add(fa); // forearms on the thighs
      S.add(mesh(new THREE.CapsuleGeometry(.22, .8, 6, 12), sandst, x * 2.05, 3.75, 1.2));                                     // upper arms
      S.add(mesh(new THREE.SphereGeometry(.24, 12, 10), sandst, x * 2.05, 3.2, .05));                                           // fists
    }
    S.add(mesh(new THREE.BoxGeometry(1.8, .75, 1.5), kiltM, 0, 3.05, 1.15));        // kilt
    S.add(mesh(new THREE.BoxGeometry(1.85, .14, 1.55), gold, 0, 3.45, 1.15));       // belt
    { const tor = mesh(new THREE.CapsuleGeometry(.72, .9, 8, 20), sandst, 0, 4.15, 1.35); tor.scale.z = .72; S.add(tor); }
    for (const x of [-.82, .82]) S.add(mesh(new THREE.SphereGeometry(.4, 16, 12), sandst, x, 4.6, 1.3));
    { const col = mesh(new THREE.TorusGeometry(.62, .16, 8, 28, Math.PI), gold, 0, 4.72, 1.02); col.rotation.set(-1.25, 0, Math.PI); S.add(col); } // collar
    S.add(mesh(new THREE.CylinderGeometry(.3, .34, .5, 16), sandst, 0, 5.0, 1.35)); // neck
    const head = mesh(new THREE.SphereGeometry(.6, 24, 18), sandst, 0, 5.6, 1.3); head.scale.set(.92, 1.08, .95); S.add(head);
    // headdress: striped cap + two striped lappets over the shoulders + gold cobra at the brow
    const cap = mesh(new THREE.SphereGeometry(.66, 24, 12, 0, Math.PI * 2, 0, Math.PI * .55), stripes, 0, 5.68, 1.33); cap.scale.set(1.05, 1.0, 1.0); S.add(cap);
    for (const x of [-.6, .6]) { const lp = mesh(new THREE.BoxGeometry(.32, 1.15, .28), stripes, x, 5.05, 1.0); lp.rotation.z = x > 0 ? -.12 : .12; S.add(lp); }
    S.add(mesh(new THREE.ConeGeometry(.07, .22, 8), gold, 0, 6.12, .72));
    // carved, painted face on the front of the head (z ~ .73)
    for (const x of [-.21, .21]) {
      const ew = mesh(new THREE.SphereGeometry(.12, 16, 10), eyeW, x, 5.66, .8); ew.scale.set(1.1, .55, .4); ew.castShadow = false; S.add(ew);
      const pu = mesh(new THREE.SphereGeometry(.055, 12, 8), dark, x, 5.66, .755); pu.castShadow = false; S.add(pu);
      const br = mesh(new THREE.BoxGeometry(.26, .04, .05), dark, x, 5.82, .76); br.rotation.z = x > 0 ? -.12 : .12; S.add(br);
      const ko = mesh(new THREE.BoxGeometry(.14, .025, .04), dark, x * 1.55, 5.63, .79); ko.rotation.z = x > 0 ? .25 : -.25; S.add(ko);
    }
    { const nose = mesh(new THREE.ConeGeometry(.08, .26, 4), sandst, 0, 5.5, .76); nose.rotation.x = -.35; S.add(nose); }
    S.add(mesh(new THREE.BoxGeometry(.24, .05, .06), lipM, 0, 5.32, .79));
    S.add(mesh(new THREE.CylinderGeometry(.07, .1, .38, 10), sandst, 0, 5.05, .86));  // ceremonial beard
    // ropes: braided, sagging a little between the sledge and the far end, at hand height beside each line of men
    const braid = lam("braid", () => ({ map: (() => { const t = ctex("braid", 64, 256, (g) => { g.fillStyle = "#b7834a"; g.fillRect(0, 0, 64, 256); g.strokeStyle = "#7d5428"; g.lineWidth = 7; for (let y = -64; y < 320; y += 22) { g.beginPath(); g.moveTo(0, y); g.lineTo(64, y + 26); g.stroke(); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 120); return t; })() }));
    for (const x of [-.75, -.25, .25, .75]) {
      const pts = [V(x, .5, -3.4), V(x, .78, -5.0), V(x, .8, -15), V(x, .77, -27), V(x, .8, -39), V(x, .78, -50)];
      S.add(mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 160, .028, 8, false), braid));
    }
    const jar = new THREE.LatheGeometry([[0, 0], [.14, .04], [.24, .28], [.25, .48], [.16, .72], [.09, .8], [.11, .9], [0, .9]].map(([x, y]) => new THREE.Vector2(x, y)), 16);
    for (let i = 0; i < 3; i++) S.add(mesh(jar, terra, -1.0 + i * .28, .47, -2.9));
    // ---- set dressing along the haul road: obelisk, tents, baskets, rope coils, a carved wall, jar stacks ----
    const wicker = lam("wicker", () => ({ map: ctex("wicker", 128, 128, (g) => { g.fillStyle = "#c79a5a"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "#9a7038"; g.lineWidth = 5; for (let i = 0; i < 128; i += 14) { g.beginPath(); g.moveTo(0, i); g.lineTo(128, i + 6); g.stroke(); } }) }));
    const tentM = lam("tent", () => ({ map: ctex("tent", 256, 256, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f1e6cc" : "#c8452c"; g.fillRect(i * 32, 0, 32, 256); } }) }));
    const glyphs = lam("glyphWall", () => ({ map: ctex("glyphWall", 1024, 256, (g, r) => {
      g.fillStyle = "#dcb67a"; g.fillRect(0, 0, 1024, 256); g.fillStyle = "#2f5fb8"; g.fillRect(0, 0, 1024, 18); g.fillRect(0, 238, 1024, 18);
      g.strokeStyle = "#5a3a20"; g.lineWidth = 6;
      for (let i = 0; i < 16; i++) { const x = 30 + i * 62, k = i % 5; g.fillStyle = ["#c8452c", "#2f5fb8", "#3f8a4a", "#e8b83a", "#5a3a20"][k];
        if (k === 0) { g.beginPath(); g.arc(x + 20, 90, 22, 0, 7); g.fill(); g.stroke(); }
        else if (k === 1) { g.beginPath(); g.moveTo(x, 150); g.lineTo(x + 20, 50); g.lineTo(x + 40, 150); g.closePath(); g.fill(); g.stroke(); }
        else if (k === 2) { g.fillRect(x + 14, 50, 12, 110); g.strokeRect(x + 14, 50, 12, 110); g.beginPath(); g.ellipse(x + 20, 50, 22, 14, 0, 0, 7); g.fill(); g.stroke(); }
        else if (k === 3) { g.beginPath(); g.ellipse(x + 20, 100, 24, 14, 0, 0, 7); g.fill(); g.stroke(); g.beginPath(); g.arc(x + 20, 100, 6, 0, 7); g.fillStyle = "#2a1a10"; g.fill(); }
        else { for (let w = 0; w < 3; w++) { g.beginPath(); g.moveTo(x, 70 + w * 26); for (let s = 0; s <= 4; s++) g.lineTo(x + s * 10, 70 + w * 26 + (s % 2 ? -8 : 8)); g.stroke(); } }
        g.fillStyle = "#5a3a20"; g.fillRect(x, 190, 40, 8); }
    }) }));
    const ob = mesh(new THREE.CylinderGeometry(0.55, 1.1, 16, 4, 1), sandst, -13, 8, -34); ob.rotation.y = Math.PI / 4; R.add(ob);
    const obT = mesh(new THREE.ConeGeometry(0.78, 1.4, 4), gold, -13, 16.7, -34); obT.rotation.y = Math.PI / 4; R.add(obT);
    for (const [x, z, s] of [[9, -4, 1], [12, -12, 1.2], [-9, 2, 0.9], [-10, -22, 1.1]] as const) { const tn = mesh(new THREE.ConeGeometry(2.2 * s, 2.8 * s, 4, 1, true), tentM, x, 1.4 * s, z); tn.rotation.y = 0.4; R.add(tn); }
    for (let i = 0; i < 14; i++) { const side = i % 2 ? 1 : -1, x = side * (3.2 + (i % 3) * 0.6), z = 4 - i * 4.2;
      if (i % 3 === 0) R.add(mesh(new THREE.CylinderGeometry(.35, .28, .55, 14), wicker, x, .28, z));
      else if (i % 3 === 1) { const rc = mesh(new THREE.TorusGeometry(.35, .1, 8, 20), rope, x, .1, z); rc.rotation.x = Math.PI / 2; R.add(rc); }
      else for (let k = 0; k < 3; k++) R.add(mesh(jar, terra, x + k * .3 - .3, 0, z + (k % 2) * .25)); }
    const wall = mesh(new THREE.BoxGeometry(18, 2.4, .6), glyphs, -7.5, 1.2, -16); wall.rotation.y = Math.PI / 2; R.add(wall);
    // pouring: a jar in the hero's hand, a curved 3D stream with scrolling water, droplets and a darkening wet patch
    this.pjar = mesh(jar, terra, HX + 0.42, 1.12, HZ - 0.36); this.pjar.rotation.x = -1.25; this.pjar.scale.setScalar(0.55); S.add(this.pjar);
    this.curve = new THREE.QuadraticBezierCurve3(V(HX + 0.17, HY + 0.745, HZ - 0.2), V(HX + 0.46, HY + 0.75, HZ - 0.95), V(HX + 0.5, 0.03, HZ - 1.45));
    this.waterTex = ctex("waterTex", 64, 256, (g) => { for (let i = 0; i < 256; i += 32) { g.fillStyle = "#3d8fe0"; g.fillRect(0, i, 64, 20); g.fillStyle = "#9fd8ff"; g.fillRect(0, i + 20, 64, 12); } });
    this.waterTex.wrapS = this.waterTex.wrapT = THREE.RepeatWrapping; this.waterTex.repeat.set(1, 4);
    this.water = new THREE.Mesh(new THREE.TubeGeometry(this.curve, 28, 0.034, 10, false), new THREE.MeshLambertMaterial({ map: this.waterTex, color: "#7fc4ff", emissive: new THREE.Color(0.15, 0.4, 0.8), transparent: true, opacity: 0.9 }));
    S.add(this.water);
    const dropM = lam("drop", () => ({ color: "#8fd0ff", emissive: new THREE.Color(0.1, 0.25, 0.45) }));
    for (let i = 0; i < 10; i++) { const d = mesh(new THREE.SphereGeometry(0.028, 8, 6), dropM); d.castShadow = false; this.drops.push(d); S.add(d); }
    this.wet = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshLambertMaterial({ color: "#a07a48", transparent: true, opacity: 0.75 }));
    this.wet.rotation.x = -Math.PI / 2; this.wet.position.set(HX + 0.5, 0.03, HZ - 1.5); this.wet.receiveShadow = true; S.add(this.wet);
    // dry-sand pile in front of the left runner (grows in the comparison shot)
    this.mound = mesh(new THREE.SphereGeometry(.6, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), sand, -1.15, 0, -3.75); this.mound.scale.set(1, 0.01, 0.6); R.add(this.mound);
    // ---- tomb (x = 300): dark stone walls, the painted wall (our own drawing), a torch ----
    const tombS = lam("tombStone", () => ({ map: stoneHD("tombS", ["#8a6e50", "#7e6448", "#96785a", "#735a40"], "#5a4430") }));
    const tf = mesh(new THREE.PlaneGeometry(20, 20), tombS, 300, 0.04, 0); tf.rotation.x = -Math.PI / 2; R.add(tf);
    R.add(mesh(new THREE.BoxGeometry(14, 7, .3), tombS, 300, 3.5, -4.2)); R.add(mesh(new THREE.BoxGeometry(.3, 7, 10), tombS, 294, 3.5, 0)); R.add(mesh(new THREE.BoxGeometry(.3, 7, 10), tombS, 306, 3.5, 0)); R.add(mesh(new THREE.BoxGeometry(14, .3, 10), tombS, 300, 7, 0));
    const paint = new THREE.MeshBasicMaterial({ map: ctex("tombPaint", 2048, 1024, (g) => tombPainting(g)) });
    const pw = new THREE.Mesh(new THREE.PlaneGeometry(9, 4.5), paint); pw.position.set(300, 3.1, -4.03); pw.layers.set(NOINK); R.add(pw);
    R.add(mesh(new THREE.CylinderGeometry(.05, .06, .6, 8), wood, 296.2, 2.6, -3.9)); R.add(mesh(new THREE.SphereGeometry(.16, 12, 10), this.ember, 296.2, 3.0, -3.9));
    // ---- lab (x = -300): table, tray of sand, a tiny sledge, a spring scale ----
    const wallM = lam("labWall", () => ({ color: "#dfe9f2" })), floorM = lam("labFloor", () => ({ color: "#6f86a6" })), metal = lam("metal", () => ({ color: "#3d4656" })), white = lam("labWhite", () => ({ color: "#f4f4f0" }));
    const lf = mesh(new THREE.PlaneGeometry(14, 14), floorM, -300, 0.04, 0); lf.rotation.x = -Math.PI / 2; R.add(lf);
    R.add(mesh(new THREE.BoxGeometry(14, 7, .3), wallM, -300, 3.5, -4)); R.add(mesh(new THREE.BoxGeometry(.3, 7, 10), wallM, -306, 3.5, 0)); R.add(mesh(new THREE.BoxGeometry(.3, 7, 10), wallM, -294, 3.5, 0));
    R.add(mesh(new THREE.BoxGeometry(3.2, .12, 1.2), white, -300, .95, -1)); for (const [lx, lz] of [[-1.5, -.5], [1.5, -.5], [-1.5, -1.5], [1.5, -1.5]]) R.add(mesh(new THREE.BoxGeometry(.1, .95, .1), metal, -300 + lx, .47, -1 + lz + .5));
    R.add(mesh(new THREE.BoxGeometry(1.6, .08, .6), metal, -300, 1.05, -.9)); R.add(mesh(new THREE.BoxGeometry(1.5, .05, .52), sand, -300, 1.1, -.9));
    R.add(mesh(new THREE.BoxGeometry(.22, .07, .14), wood, -299.6, 1.16, -.9)); const lr = mesh(new THREE.CylinderGeometry(.01, .01, .5, 6), rope, -299.85, 1.17, -.9); lr.rotation.z = Math.PI / 2; R.add(lr);
    R.add(mesh(new THREE.BoxGeometry(2.4, 1.6, .05), lam("board", () => ({ color: "#2f5a46" })), -298.6, 3.0, -3.8));
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }
  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    this.sled.position.z = sledAt(f); const mh = moundAt(id, f); this.mound.position.z = this.sled.position.z - 3.75; this.mound.scale.set(0.6 + mh, Math.max(0.01, mh), 0.4 + mh * 0.6); this.mound.visible = mh > 0.02;
    const pour = pourAt(id) && id <= 12; this.pjar.visible = false; this.water.visible = pour; this.waterTex.offset.y = -t * 2.4;
    this.drops.forEach((d, i) => { const u = (t * 1.7 + i / 10) % 1, q = this.curve.getPoint(u); d.visible = pour; d.position.set(q.x + Math.sin(i * 7.1) * 0.05, q.y, q.z + Math.cos(i * 5.3) * 0.05); if (u > 0.92) { d.position.y = 0.04 + (1 - u) * 1.5; d.position.x += Math.sin(i) * 0.12; d.position.z += Math.cos(i) * 0.12; } });
    const wk = Math.min(1, 0.45 + t * 0.06); this.wet.scale.set(wk * 0.95, wk * 1.3, 1); this.wet.visible = id <= 7 && id !== 6;
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll); cam.fov = c.fov; cam.near = 0.15; cam.far = 1500; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    const focus = V(...c.look), dist = cam.position.distanceTo(focus); cam.layers.enable(NOINK);
    // camera-relative sun from the preset azimuth / elevation
    const fw = focus.clone().sub(cam.position); fw.y = 0; fw.normalize();
    const az = THREE.MathUtils.degToRad(s.sunAz ?? L.az), el = THREE.MathUtils.degToRad(s.sunEl ?? L.el);
    const hx = fw.x * Math.cos(az) - fw.z * Math.sin(az), hz = fw.z * Math.cos(az) + fw.x * Math.sin(az);
    const sunDir = new THREE.Vector3(hx * Math.cos(el), Math.sin(el), hz * Math.cos(el)).normalize();
    this.hemi.color.set(L.sky); this.hemi.groundColor.set(L.ground); this.hemi.intensity = L.hemiI; this.sun.color.set(L.sunCol); this.sun.intensity = L.sunI;
    const Rr = THREE.MathUtils.clamp(dist * 1.15 + 7, 12, 95); this.sun.position.copy(focus).addScaledVector(sunDir, 220); this.sun.target.position.copy(focus);
    const sc = this.sun.shadow.camera; sc.left = -Rr; sc.right = Rr; sc.top = Rr; sc.bottom = -Rr; sc.near = 20; sc.far = 480; sc.updateProjectionMatrix();
    this.sun.shadow.bias = L.bias; this.sun.shadow.normalBias = L.normalBias * (Rr / 12);
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift); TONE.uLambert.value = L.lambert; TONE.uSideK.value = L.sideK; TONE.uTerm.value = L.term; TONE.uBounce.value.set(...K.bounce); TONE.uSat.value = K.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uGrad.value = L.charGrad; CHAR.uBodyGrad.value = L.bodyGrad; CHAR.uSideTint.value.set(...L.sideTint);
    const su = this.skyMat.uniforms; K.sky.c.forEach((h: string, i: number) => untone(h, su["c" + i].value)); const e = K.sky.e.map((deg: number) => THREE.MathUtils.degToRad(deg)); su.e.value.set(e[1], e[2], e[3], e[4]);
    this.sky.position.copy(cam.position); untone(L.fog, this.fog.color); this.fog.near = L.fogNear; this.fog.far = L.fogFar; scene.fog = this.fog; scene.background = null;
    for (const m of this.clouds) m.lookAt(cam.position.x, m.position.y, cam.position.z);
    this.ember.emissive.setRGB(3.2 + Math.sin(t * 9) * .6, 1.2 + Math.sin(t * 7) * .2, .2);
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
