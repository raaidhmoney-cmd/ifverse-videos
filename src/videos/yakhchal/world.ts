// "I Woke Up as a Persian Ice Maker": the desert yakhchal world (dome, shade wall + freezing pools, town with windcatchers, the ice pit).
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
import { SHOTS, FPS, camAt, stageAt, EXTERIOR, POOL, PIT, freezeAt, iceIn, TOWN, MIX, FEET } from "./story";
import { Stage } from "./cast2";

const mesh = (g: THREE.BufferGeometry, m: THREE.Material, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };

export class World {
  root = new THREE.Group();
  private pool = new Pool(); private actors: Actor[] = []; private fxs: Fx[] = [];
  private hemi: THREE.HemisphereLight; private sun: THREE.DirectionalLight;
  private sky: THREE.Mesh; private skyMat: THREE.ShaderMaterial; private fog = new THREE.Fog("#b8d0ec", 25, 420);
  private clouds: THREE.Mesh[] = [];
  private frustum = new THREE.Frustum(); private m4 = new THREE.Matrix4(); private sph = new THREE.Sphere(); private v = new THREE.Vector3();
  private ember: THREE.MeshLambertMaterial;
  private poolW: THREE.MeshLambertMaterial; private frost: THREE.Mesh; private flowTex: THREE.Texture; private iceBlocks: THREE.Mesh[] = []; private stars: THREE.Points; private moon: THREE.Mesh; private heldIce: THREE.Mesh; private lanterns: THREE.Group[] = [];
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
    for (const [x, z, h, ln] of [[14, -12, 7.5, 1], [16.5, -15, 6.2, -1], [18, -20, 8, 0.6], [-34, -26, 7, -1], [-38.5, -23, 5.8, 1], [-30, -32, 7.6, 0.5], [24, 6, 7, -0.8], [21, 3, 5.5, 1], [-22, 18, 6.8, 1], [-46, -4, 7.2, -1], [-26, 4, 6.4, 0.7]] as const) palm(x, z, h, ln);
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
    for (const sh of SHOTS) if (EXTERIOR.includes(sh.id)) for (let f = sh.a; f < sh.b; f += 6) { const c = camAt(sh.id, f); views.push([c.pos[0], c.pos[1], c.pos[2], c.look[0], c.look[1], c.look[2]]); }
    const blocks = (x: number, z: number, hgt: number) => { for (const [px, py, pz, lx, ly, lz] of views) { const vx = lx - px, vz = lz - pz, L2 = vx * vx + vz * vz; const t2 = Math.max(0, Math.min(1, ((x - px) * vx + (z - pz) * vz) / L2));
        const ex = px + vx * t2 - x, ez = pz + vz * t2 - z, ly2 = py + (ly - py) * t2; if (ex * ex + ez * ez < 0.55 * 0.55 && ly2 < hgt + 0.35) return true; if ((x - px) ** 2 + (z - pz) ** 2 < 0.45) return true; } return false; };
    const TU: [number, number, number, number][] = [];
    const tryTuft = (x: number, z: number, s: number) => { if (Math.hypot(x, z) < 11.5 || (Math.abs(x - POOL[0]) < 24 && z > POOL[2] - 9 && z < POOL[2] + 6) || TU.length >= 5000) return; if (blocks(x, z, 0.5 * s)) return; for (const [cx, cz, cr] of FEET) if ((x - cx) ** 2 + (z - cz) ** 2 < cr * cr) return; TU.push([x, z, s, rr()]); };
    for (let i = 0; i < 2600; i++) { const x = (rr() * 2 - 1) * 60, z = -50 + 100 * rr(); tryTuft(x, z, 0.28 + 0.32 * rr()); }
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
    const PB: number[][] = []; for (let i = 0; i < 1400; i++) { const x = (rr() * 2 - 1) * 40, z = -40 + 80 * rr(); if (Math.hypot(x, z) < 10.5 || blocks(x, z, 0.1)) continue; PB.push([x, z, 0.03 + 0.08 * rr() ** 2, rr()]); }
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
    // ---- the yakhchal: a stepped mud-brick cone over the ice pit; the entrance faces -z ----
    const mud = lam("mudBrick", () => ({ map: rep(stoneHD("mudB", ["#c9945e", "#bf8a55", "#d29e68", "#b8834f"], "#9a6a3e"), 3, 3) }));
    const mudPlain = lam("mudPlain", () => ({ color: "#c99460" }));
    { const prof: THREE.Vector2[] = [new THREE.Vector2(0.01, 0)], steps = 10, DR = 10.5, DH = 18;
      const rAt = (k: number) => 1.0 + (DR - 1.0) * Math.pow(1 - k, 0.8);
      for (let i = 0; i < steps; i++) { const y0 = (i / steps) * DH, y1 = ((i + 1) / steps) * DH; prof.push(new THREE.Vector2(rAt(i / steps), y0), new THREE.Vector2(rAt(i / steps) - 0.12, y1 - 0.18), new THREE.Vector2(rAt((i + 1) / steps), y1)); }
      prof.push(new THREE.Vector2(1.0, DH + 0.6), new THREE.Vector2(0.6, DH + 0.6));
      const dome = mesh(new THREE.LatheGeometry(prof, 48), mud); R.add(dome);
      const cap = mesh(new THREE.CylinderGeometry(1.15, 1.25, 0.5, 24, 1, true), mudPlain, 0, DH + 0.85, 0); R.add(cap);
      // entrance porch with an arched dark doorway
      R.add(mesh(new THREE.BoxGeometry(4.2, 4.4, 3.6), mud, 0, 2.2, -10.6));
      const arch = new THREE.Shape(); arch.moveTo(-1.0, 0); arch.lineTo(-1.0, 2.2); arch.absarc(0, 2.2, 1.0, Math.PI, 0, true); arch.lineTo(1.0, 0); arch.closePath();
      const door = new THREE.Mesh(new THREE.ShapeGeometry(arch, 24), new THREE.MeshBasicMaterial({ color: "#2a1a10" })); door.position.set(0, 0.02, -12.42); door.rotation.y = Math.PI; door.layers.set(NOINK); R.add(door);
      R.add(mesh(new THREE.BoxGeometry(4.6, 0.35, 4.0), mudPlain, 0, 4.55, -10.6)); }
    // ---- the shade wall and the freezing pool (POOL), fed by a qanat channel ----
    const shadeW = lam("shadeWall", () => ({ map: rep(ctex("shadeWall", 1024, 1024, (g, r) => { g.fillStyle = "#e3c393"; g.fillRect(0, 0, 1024, 1024);
      for (let y = 0; y < 1024; y += 64) for (let x = -128 + (y / 64 % 2) * 64; x < 1024; x += 128) { g.fillStyle = ["#c9945e", "#bf8a55", "#d29e68", "#b8834f", "#d8a874"][Math.floor(r() * 5)]; g.fillRect(x + 4, y + 4, 120, 56); g.fillStyle = "rgba(255,232,196,0.4)"; g.fillRect(x + 4, y + 4, 120, 7); g.fillStyle = "rgba(70,40,20,0.3)"; g.fillRect(x + 4, y + 52, 120, 8);
        for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "rgba(90,56,30,0.3)" : "rgba(255,224,180,0.3)"; g.fillRect(x + 8 + r() * 108, y + 10 + r() * 38, 3 + r() * 9, 2 + r() * 5); }
        if (r() < 0.14) { g.strokeStyle = "rgba(80,48,26,0.55)"; g.lineWidth = 3; g.beginPath(); let cx = x + 30 + r() * 60, cy = y + 8; g.moveTo(cx, cy); for (let i = 0; i < 4; i++) { cx += r() * 24 - 12; cy += 11; g.lineTo(cx, cy); } g.stroke(); } }
      for (let i = 0; i < 22; i++) { const x = r() * 1024, y = r() * 1024, R = 60 + r() * 130, gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, i % 2 ? "rgba(90,55,30,0.25)" : "rgba(255,232,190,0.22)"); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(x - R, y - R, R * 2, R * 2); } }), 10, 2) }));
    R.add(mesh(new THREE.BoxGeometry(52, 10, 1.6), shadeW, POOL[0], 5, POOL[2] + 6));
    for (const y of [3.7, 7.4]) R.add(mesh(new THREE.BoxGeometry(52, 0.22, 1.9), mudPlain, POOL[0], y, POOL[2] + 6)); // string courses
    for (let i = 0; i < 9; i++) { const x = POOL[0] - 24 + i * 6; R.add(mesh(new THREE.BoxGeometry(0.9, 9.6, 0.7), shadeW, x, 4.8, POOL[2] + 5.0)); // buttresses
      const lg = new THREE.Group(); lg.add(mesh(new THREE.SphereGeometry(0.19, 14, 10), this.ember, 0, 0, 0), mesh(new THREE.ConeGeometry(0.27, 0.2, 8), wood, 0, 0.27, 0), mesh(new THREE.CylinderGeometry(0.15, 0.2, 0.12, 8), wood, 0, -0.22, 0)); lg.position.set(x, 5.1, POOL[2] + 4.45); this.lanterns.push(lg); R.add(lg); }
    for (let i = 0; i < 13; i++) R.add(mesh(new THREE.BoxGeometry(1.2, 0.8, 1.8), mudPlain, POOL[0] - 24 + i * 4, 10.4, POOL[2] + 6)); // crenellations
    for (const [w, d, x, z] of [[42, 0.5, POOL[0], POOL[2] - 2.3], [42, 0.5, POOL[0], POOL[2] + 4.3], [0.5, 7, POOL[0] - 21, POOL[2] + 1], [0.5, 7, POOL[0] + 21, POOL[2] + 1]] as const) R.add(mesh(new THREE.BoxGeometry(w, 0.32, d), mudPlain, x, 0.16, z));
    this.poolW = twoTone(new THREE.MeshLambertMaterial({ color: "#3a9ed8", emissive: new THREE.Color(0.05, 0.15, 0.3) })) as THREE.MeshLambertMaterial;
    const pw = new THREE.Mesh(new THREE.PlaneGeometry(41.5, 6.1), this.poolW); pw.rotation.x = -Math.PI / 2; pw.position.set(POOL[0], 0.12, POOL[2] + 1); pw.receiveShadow = true; pw.layers.set(NOINK); R.add(pw);
    const frostT = ctex("frostT", 1024, 256, (g, r) => { g.clearRect(0, 0, 1024, 256); g.strokeStyle = "rgba(255,255,255,0.9)"; g.lineCap = "round";
      for (let i = 0; i < 160; i++) { const x = r() * 1024, y = r() * 256, n = 3 + Math.floor(r() * 4); g.lineWidth = 1.5 + r() * 2; for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2 + r(); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * (10 + r() * 22), y + Math.sin(a) * (10 + r() * 22)); g.stroke(); } }
      g.fillStyle = "rgba(255,255,255,0.25)"; g.fillRect(0, 0, 1024, 256); });
    this.frost = new THREE.Mesh(new THREE.PlaneGeometry(41.5, 6.1), new THREE.MeshBasicMaterial({ map: frostT, transparent: true, opacity: 0, depthWrite: false })); this.frost.rotation.x = -Math.PI / 2; this.frost.position.set(POOL[0], 0.135, POOL[2] + 1); this.frost.layers.set(NOINK); R.add(this.frost);
    this.flowTex = ctex("flowT", 256, 64, (g) => { for (let x = 0; x < 256; x += 32) { g.fillStyle = "#3a9ed8"; g.fillRect(x, 0, 20, 64); g.fillStyle = "#8fd4ff"; g.fillRect(x + 20, 0, 12, 64); } });
    this.flowTex.wrapS = this.flowTex.wrapT = THREE.RepeatWrapping; this.flowTex.repeat.set(8, 1);
    const ch = new THREE.Mesh(new THREE.PlaneGeometry(30, 0.9), new THREE.MeshLambertMaterial({ map: this.flowTex, emissive: new THREE.Color(0.05, 0.2, 0.35) })); ch.rotation.x = -Math.PI / 2; ch.position.set(POOL[0] + 36, 0.1, POOL[2] + 1); ch.layers.set(NOINK); R.add(ch);
    for (const s of [-1, 1]) R.add(mesh(new THREE.BoxGeometry(30, 0.3, 0.3), mudPlain, POOL[0] + 36, 0.15, POOL[2] + 1 + s * 0.6));
    R.add(mesh(new THREE.BoxGeometry(0.2, 1.1, 1.3), wood, POOL[0] + 21.4, 0.9, POOL[2] + 1)); // sluice board
    // ---- the town: flat-roofed mud houses with windcatchers (badgirs) ----
    const slotT = ctex("badgirT", 256, 512, (g) => { g.fillStyle = "#cf9c66"; g.fillRect(0, 0, 256, 512); g.fillStyle = "#3a2414"; for (let x = 24; x < 240; x += 46) g.fillRect(x, 40, 22, 220); g.fillStyle = "#b8854f"; g.fillRect(0, 0, 256, 26); });
    const badM = lam("badgir", () => ({ map: slotT }));
    for (let i = 0; i < 14; i++) { const w = 6 + (i % 3) * 2, h2 = 3.5 + (i % 4) * 1.1, x = TOWN[0] - 22 + (i % 7) * 7.6 + rr() * 1.5, z = TOWN[2] - 6 + Math.floor(i / 7) * 13 + rr() * 2;
      if (x + w / 2 > TOWN[0] + 22.5 && x - w / 2 < TOWN[0] + 33 && z + 3 > TOWN[2] - 12 && z - 3 < TOWN[2] - 1) continue; // keep the feast square under the awning open
      R.add(mesh(new THREE.BoxGeometry(w, h2, 6), i % 2 ? mud : mudPlain, x, h2 / 2, z));
      if (i % 3 !== 1) R.add(mesh(new THREE.BoxGeometry(1.8, 5.5, 1.8), badM, x + (i % 2 ? 1.5 : -1.5), h2 + 2.75, z)); }
    // a striped awning, a low table and bowls of frozen dessert for the summer scene
    const awnT = ctex("awnT", 256, 256, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#f4ecd8" : "#2f7fb8"; g.fillRect(i * 32, 0, 32, 256); } });
    const awn = new THREE.Mesh(new THREE.PlaneGeometry(7, 4.5), twoTone(new THREE.MeshLambertMaterial({ map: awnT, side: THREE.DoubleSide }))); awn.rotation.x = -Math.PI / 2 + 0.18; awn.position.set(TOWN[0] + 28, 3.3, TOWN[2] - 6); awn.castShadow = true; R.add(awn);
    for (const [dx, dz] of [[-3.3, -2.1], [3.3, -2.1], [-3.3, 2.1], [3.3, 2.1]]) R.add(mesh(new THREE.CylinderGeometry(0.08, 0.08, 3.4, 8), wood, TOWN[0] + 28 + dx, 1.7, TOWN[2] - 6 + dz));
    R.add(mesh(new THREE.BoxGeometry(2.6, 0.12, 1.2), wood, TOWN[0] + 28, 0.7, TOWN[2] - 6.6));
    const bowlM = lam("bowlBlue", () => ({ color: "#2f6fb8" })), dessM = twoTone(new THREE.MeshLambertMaterial({ color: "#fbf7ee", emissive: new THREE.Color(0.25, 0.24, 0.22) })), roseM = twoTone(new THREE.MeshLambertMaterial({ color: "#f08aa0" }));
    for (let i = 0; i < 4; i++) { const bx = TOWN[0] + 27.1 + i * 0.6; R.add(mesh(new THREE.CylinderGeometry(0.16, 0.1, 0.12, 16), bowlM, bx, 0.82, TOWN[2] - 6.6));
      R.add(mesh(new THREE.SphereGeometry(0.15, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), i % 2 ? roseM : dessM, bx, 0.86, TOWN[2] - 6.6)); }
    // ---- the ice pit under the dome (PIT, interior): dark cone, deep round pit, stacked ice blocks, a shaft of light ----
    { const inner: THREE.Vector2[] = []; for (let i = 0; i <= 20; i++) { const k = i / 20; inner.push(new THREE.Vector2(1.0 + 9.5 * Math.pow(1 - k, 0.8), k * 18)); }
      const inM = twoTone(new THREE.MeshLambertMaterial({ map: rep(stoneHD("mudIn", ["#8a6440", "#7e5a38", "#946c46", "#74522f"], "#5a3e24"), 4, 4), side: THREE.BackSide }));
      const cone = new THREE.Mesh(new THREE.LatheGeometry(inner, 48), inM); cone.position.set(PIT[0], 0, PIT[2]); cone.receiveShadow = true; R.add(cone);
      const ring = new THREE.Mesh(new THREE.RingGeometry(5.2, 10.6, 48), twoTone(new THREE.MeshLambertMaterial({ map: rep(stoneHD("mudIn", ["#8a6440", "#7e5a38", "#946c46", "#74522f"], "#5a3e24"), 4, 4) })));
      ring.rotation.x = -Math.PI / 2; ring.position.set(PIT[0], 0, PIT[2]); ring.receiveShadow = true; R.add(ring);
      const well = new THREE.Mesh(new THREE.CylinderGeometry(5.2, 5.2, 7, 48, 1, true), inM); well.position.set(PIT[0], -3.5, PIT[2]); R.add(well);
      const fl = new THREE.Mesh(new THREE.CircleGeometry(5.2, 48), twoTone(new THREE.MeshLambertMaterial({ color: "#5a4028" }))); fl.rotation.x = -Math.PI / 2; fl.position.set(PIT[0], -7, PIT[2]); R.add(fl);
      const iceMs = ([["#7fb4dc", 0.04, 0.09, 0.17], ["#a6d2f0", 0.09, 0.17, 0.27], ["#d4f0ff", 0.14, 0.24, 0.34]] as const).map(([c, r, gn, b]) => twoTone(new THREE.MeshLambertMaterial({ color: c, emissive: new THREE.Color(r, gn, b) })));
      const ig = new THREE.BoxGeometry(1.05, 0.55, 0.75);
      for (let layer = 0; layer < 3; layer++) { const cells: [number, number][] = [];
        for (let ix = -4; ix <= 4; ix++) for (let iz = -5; iz <= 5; iz++) { const x = ix * 1.16 + (layer % 2) * 0.3, z = iz * 0.86 + (layer % 2) * 0.22; if (Math.hypot(x, z) <= 3.1 - layer * 0.55) cells.push([x, z]); }
        cells.sort((p1, p2) => Math.hypot(p1[0], p1[1]) - Math.hypot(p2[0], p2[1]));
        for (const [x, z] of cells) { const bk = mesh(ig, iceMs[layer], PIT[0] + x, -7 + 0.28 + layer * 0.56, PIT[2] + z); bk.castShadow = false; this.iceBlocks.push(bk); R.add(bk); } }
      const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 3.2, 24, 32, 1, true), new THREE.MeshBasicMaterial({ color: "#fff3d0", transparent: true, opacity: 0.14, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
      shaft.position.set(PIT[0], 6, PIT[2]); shaft.layers.set(NOINK); R.add(shaft);
      const pl = new THREE.PointLight("#fff0d0", 30, 30, 1.4); pl.position.set(PIT[0], 12, PIT[2]); R.add(pl);
      const lan = new THREE.PointLight("#ffb060", 8, 10, 1.5); lan.position.set(PIT[0] + 4, 1.4, PIT[2] - 4); R.add(lan);
      R.add(mesh(new THREE.SphereGeometry(0.1, 12, 10), this.ember, PIT[0] + 4, 1.3, PIT[2] - 4)); }
    // ---- the mixing trough for the wall recipe (MIX) ----
    R.add(mesh(new THREE.BoxGeometry(2.4, 0.55, 1.1), wood, MIX[0], 0.28, MIX[2]));
    const mudTop = mesh(new THREE.PlaneGeometry(2.2, 0.9), lam("mudMix", () => ({ color: "#8a5a34" })), MIX[0], 0.57, MIX[2]); mudTop.rotation.x = -Math.PI / 2; R.add(mudTop);
    const paddle = mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.3, 8), wood, MIX[0] + 1.0, 0.62, MIX[2] - 0.2); paddle.rotation.z = Math.PI / 2 - 0.2; R.add(paddle);
    // ---- night stars ----
    { const P: number[] = []; for (let i = 0; i < 900; i++) { const a = rr() * Math.PI * 2, el = 0.08 + rr() * 1.3; P.push(Math.cos(a) * Math.cos(el) * 900, Math.sin(el) * 900, Math.sin(a) * Math.cos(el) * 900); }
      const g2 = new THREE.BufferGeometry(); g2.setAttribute("position", new THREE.Float32BufferAttribute(P, 3));
      this.stars = new THREE.Points(g2, new THREE.PointsMaterial({ color: "#ffffff", size: 2.2, sizeAttenuation: false, fog: false })); this.stars.layers.set(NOINK); this.stars.frustumCulled = false; R.add(this.stars); }
    this.moon = new THREE.Mesh(new THREE.SphereGeometry(26, 24, 16), new THREE.MeshBasicMaterial({ color: "#fff6d8", fog: false })); this.moon.position.set(POOL[0] - 220, 300, POOL[2] + 560); this.moon.layers.set(NOINK); R.add(this.moon);
    this.heldIce = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 0.1), mudPlain); this.heldIce.visible = false; R.add(this.heldIce);
    void sandst; void planks; void rope; void terra; void gold; void blue;
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }
  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    const fz = freezeAt(id, f); this.poolW.color.setRGB(0.25 + 0.7 * fz, 0.62 + 0.33 * fz, 0.86 + 0.12 * fz); this.poolW.emissive.setRGB(0.05 + 0.25 * fz, 0.15 + 0.25 * fz, 0.3 + 0.2 * fz);
    (this.frost.material as THREE.MeshBasicMaterial).opacity = 0.85 * fz; this.frost.visible = fz > 0.01; this.flowTex.offset.x = -t * 1.6;
    const nIce = iceIn(id, f); this.iceBlocks.forEach((b, i) => (b.visible = i < nIce));
    this.stars.visible = this.moon.visible = SHOTS[id - 1].light === "night"; this.heldIce.visible = false; for (const g of this.lanterns) g.visible = this.stars.visible;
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
