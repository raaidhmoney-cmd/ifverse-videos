// The Roman building site as one three.js scene, lit with the template's two-tone light rig.
import * as THREE from "three";
import { lam, V } from "../bridge/build";
import { rep, ctex, stoneHD, grassHD, cobbleHD, planksHD, beamHD, cloudHD } from "../bridge/paint";
import { LIGHTS as BL, LOOK as BK } from "../bridge/lights";
const LIGHTS: any = { ...BL,
  day: { ...BL.day, lit: [1.6, 1.42, 1.15], shade: [0.42, 0.35, 0.3], lift: [0.06, 0.05, 0.055] }, // warm sun; with the per-shot azimuths the stone stays cream all film
  golden: { ...BL.golden, lit: [1.6, 1.27, 0.95], shade: [0.42, 0.31, 0.22], lift: [0.075, 0.052, 0.045], charTint: [1.0, 0.9, 0.82] },
  night: { ...BL.day, el: 38, lit: [1.34, 1.2, 1.0], shade: [0.4, 0.34, 0.27], lift: [0.05, 0.05, 0.055], charTint: [0.62, 0.7, 1.0], charShade: 0.8, sideTint: [0.85, 0.85, 0.95], blob: [0.5, 0.5, 0.7],
    fog: "#2a3a66", fogNear: 20, fogFar: 160, sunCol: "#dfe4f2", sunI: 1.6, sky: "#8f9ab8", ground: "#4a4038", hemiI: 0.45 },
  overcast: { ...BL.day, el: 55, lit: [1.3, 1.2, 1.05], shade: [0.46, 0.4, 0.36], lift: [0.07, 0.065, 0.065], charTint: [0.93, 0.92, 0.9], fog: "#aab4c4", fogNear: 25, fogFar: 260, sunCol: "#e8ecf5", sunI: 1.6, hemiI: 0.8 },
};
const LOOK: any = { ...BK,
  night: { ...BK.day, sky: { c: ["#3a4a80", "#2c3a70", "#1f2c5c", "#182450", "#101a3c"], e: [0, 3, 8, 16, 40] }, cloud: { lit: "#6a78a8", mid: "#4a5888", shade: "#323e6a" }, sat: 0.95 },
  overcast: { ...BK.day, sky: { c: ["#c8d0dc", "#b8c2d2", "#a8b4c8", "#98a6bc", "#8898b0"], e: [0, 3, 8, 16, 40] }, cloud: { lit: "#e6e9ef", mid: "#ccd2dc", shade: "#aeb6c6" }, sat: 0.9 },
};
import { TONE, CHAR, untone, twoTone } from "../bridge/shade";
import { NOINK } from "../bridge/ink";
import { Pool, Actor, Fx } from "../bridge/cast";
import { SHOTS, FPS, camAt, stageAt, domeAt } from "./story";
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
  private site = new THREE.Group(); private scaff = new THREE.Group(); private plaza = new THREE.Group(); private fin = new THREE.Group(); private gilt = new THREE.Group(); private bands: THREE.Mesh[] = []; private cap: THREE.Mesh;
  constructor() {
    const R = this.root; R.add(this.site, this.scaff, this.plaza, this.fin, this.gilt);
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
    const grass = lam("grassHD", () => ({ map: rep(grassHD(), 60, 60) }));
    const dirt = lam("romanDirt", () => ({ map: rep(ctex("romanDirt", 1024, 1024, (g, r) => { g.fillStyle = "#d9b47e"; g.fillRect(0, 0, 1024, 1024);
      for (let i = 0; i < 90; i++) { const x = r() * 1024, y = r() * 1024, R = 40 + r() * 110, gr = g.createRadialGradient(x, y, 0, x, y, R); const c = i % 2 ? "180,130,78" : "244,214,164"; gr.addColorStop(0, `rgba(${c},0.45)`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.fillRect(x - R, y - R, R * 2, R * 2); }
      for (let i = 0; i < 7000; i++) { g.fillStyle = ["rgba(199,156,98,.55)", "rgba(230,198,147,.55)", "rgba(184,138,86,.45)", "rgba(239,211,162,.6)"][i % 4]; const s = .8 + r() * 1.8; g.beginPath(); g.arc(r() * 1024, r() * 1024, s, 0, 7); g.fill(); }
      for (let i = 0; i < 260; i++) { const x = r() * 1024, y = r() * 1024, s = 4 + r() * 7; g.fillStyle = "rgba(120,80,50,0.45)"; g.beginPath(); g.ellipse(x + 2, y + 3, s, s * .7, 0, 0, 7); g.fill(); g.fillStyle = ["#cfae80", "#b99668", "#e9d2a8"][i % 3]; g.beginPath(); g.ellipse(x, y, s, s * .7, 0, 0, 7); g.fill(); } }), 8, 8) }));
    const travertine = lam("travHD", () => ({ map: stoneHD("travHD", ["#efe4cf", "#e6d9c0", "#f3ead8", "#dccfb4"], "#b8a888") }));
    const brick = lam("romBrick", () => ({ map: rep(ctex("romBrick", 1024, 1024, (g, r) => { g.fillStyle = "#d9b08c"; g.fillRect(0, 0, 1024, 1024);
      for (let y = 0; y < 1024; y += 32) for (let x = -96 + (y / 32 % 2) * 48; x < 1024; x += 96) { g.fillStyle = ["#c0784f", "#a85f40", "#b8704a", "#9c5638", "#cc865a"][Math.floor(r() * 5)]; g.fillRect(x + 3, y + 3, 90, 26); g.fillStyle = "rgba(255,226,190,0.38)"; g.fillRect(x + 3, y + 3, 90, 4); g.fillStyle = "rgba(60,20,30,0.32)"; g.fillRect(x + 3, y + 24, 90, 5); for (let i = 0; i < 9; i++) { g.fillStyle = i % 2 ? "rgba(70,30,20,0.3)" : "rgba(255,210,170,0.3)"; g.fillRect(x + 6 + r() * 80, y + 6 + r() * 18, 3 + r() * 5, 2 + r() * 3); } }
      for (let i = 0; i < 26; i++) { const x = r() * 1024, y = r() * 1024, R = 50 + r() * 100, gr = g.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, i % 2 ? "rgba(80,40,40,0.28)" : "rgba(255,225,190,0.22)"); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(x - R, y - R, R * 2, R * 2); } }), 5, 2) }));
    const wood = lam("beamHD", () => ({ map: beamHD() }));
    const planks = lam("planksHD", () => ({ map: rep(planksHD(), 2, 2) }));
    const mortar = lam("mortar", () => ({ map: ctex("mortar", 512, 512, (g, r) => { g.fillStyle = "#a9a59c"; g.fillRect(0, 0, 512, 512); for (let i = 0; i < 1800; i++) { g.fillStyle = ["#9a968c", "#b8b4aa", "#8f8b82"][i % 3]; g.fillRect(r() * 512, r() * 512, 3, 3); } }) }));
    const limeM = lam("limeLump", () => ({ color: "#f6f1e4" }));
    const leaf = lam("cypress", () => ({ color: "#3f7a3a" })), leaf2 = lam("pine", () => ({ color: "#5a9a44" })), bark = lam("bark", () => ({ color: "#7a5032" }));
    this.ember = twoTone(new THREE.MeshLambertMaterial({ color: "#ff7a20", emissive: new THREE.Color(1.5, 0.55, 0.08) }));
    // ---- ground ----
    const g0 = mesh(new THREE.PlaneGeometry(1800, 1800), grass); g0.rotation.x = -Math.PI / 2; R.add(g0);
    const site = mesh(new THREE.CircleGeometry(70, 64), dirt, 0, 0.02, -30); site.rotation.x = -Math.PI / 2; this.site.add(site);
    const cob = lam("cobble", () => ({ map: rep(cobbleHD(), 30, 30) })); const pz0 = mesh(new THREE.CircleGeometry(70, 64), cob, 0, 0.02, -30); pz0.rotation.x = -Math.PI / 2; this.plaza.add(pz0);
    // ---- the rotunda (drum + half-built dome with the oculus ring) + portico ----
    const [dx, , dz] = DOME, rr = 21;
    R.add(mesh(new THREE.CylinderGeometry(rr, rr, 15, 72, 1, true), brick, dx, 7.5, dz));
    R.add(mesh(new THREE.CylinderGeometry(rr + .6, rr + .6, 1.2, 72, 1, true), travertine, dx, 15.2, dz));
    // dome: 9 travertine courses that appear as the build progresses, then the ring around the oculus
    for (let i = 0; i < 9; i++) { const a0 = Math.PI * (0.5 - (i + 1) * 0.0445), g = new THREE.SphereGeometry(rr, 72, 3, 0, Math.PI * 2, a0, Math.PI * 0.0445 + 0.004); const m = mesh(g, travertine, dx, 15.6, dz); this.bands.push(m); R.add(m); }
    this.cap = mesh(new THREE.TorusGeometry(rr * Math.sin(Math.PI * 0.1), 0.5, 8, 48), travertine, dx, 15.6 + rr * Math.cos(Math.PI * 0.1), dz); this.cap.rotation.x = Math.PI / 2; R.add(this.cap);
    // wooden centering ribs over the unfinished dome + scaffold ring on the drum
    for (let i = 0; i < 16; i++) { const rib = mesh(new THREE.TorusGeometry(rr - 0.3, 0.22, 6, 28, Math.PI / 2), wood, dx, 15.6, dz); rib.rotation.y = (i / 16) * Math.PI * 2; this.scaff.add(rib); }
    for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2; for (const h of [4, 9, 14, 19]) { const r2 = rr + 1.4; this.scaff.add(mesh(new THREE.BoxGeometry(.28, 5.2, .28), wood, dx + Math.cos(a) * r2, h - 1.8, dz + Math.sin(a) * r2)); { const pl = mesh(new THREE.BoxGeometry(5.2, .18, 1.1), planks, dx + Math.cos(a) * r2, h + .8, dz + Math.sin(a) * r2); pl.rotation.y = -a + Math.PI / 2; this.scaff.add(pl); } } }
    // portico: 8 columns + pediment facing the camera (+z)
    const pz = dz + rr + 6;
    R.add(mesh(new THREE.BoxGeometry(34, 1.2, 14), travertine, dx, .6, pz - 2));
    for (let i = 0; i < 8; i++) { const cx = dx - 14 + i * 4; R.add(mesh(new THREE.CylinderGeometry(.95, 1.1, 12, 28), travertine, cx, 7.2, pz + 3.5)); R.add(mesh(new THREE.BoxGeometry(2.4, .6, 2.4), travertine, cx, 1.5, pz + 3.5)); R.add(mesh(new THREE.BoxGeometry(2.4, .6, 2.4), travertine, cx, 13.5, pz + 3.5)); }
    R.add(mesh(new THREE.BoxGeometry(33, 1.6, 9), travertine, dx, 14.6, pz + 1));
    const ped = new THREE.Shape(); ped.moveTo(-16.5, 0); ped.lineTo(0, 5.2); ped.lineTo(16.5, 0); ped.closePath(); const pg = new THREE.ExtrudeGeometry(ped, { depth: 8.6, bevelEnabled: false }); pg.translate(0, 0, -4.3); R.add(mesh(pg, travertine, dx, 15.4, pz + 1));
    // ---- finished look (after the build): same building, plus bronze doors, cornice bands, pediment trim and a gilded dome ----
    { const bronze = lam("bronze", () => ({ color: "#b77a33" })), gold = lam("gilt", () => ({ color: "#e2ab45" })), dark = lam("doorGap", () => ({ color: "#3a2414" }));
      const wz = dz + rr + .35;
      this.fin.add(mesh(new THREE.CylinderGeometry(rr + .12, rr + .12, 13.6, 48, 1, true, -.78, 1.56), travertine, dx, 7.2, dz));
      this.fin.add(mesh(new THREE.BoxGeometry(7.4, 11, .3), travertine, dx, 6.7, wz)); this.fin.add(mesh(new THREE.BoxGeometry(6.2, 10, .3), dark, dx, 6.2, wz + .12));
      for (const sx of [-1.52, 1.52]) { this.fin.add(mesh(new THREE.BoxGeometry(2.9, 9.8, .2), bronze, dx + sx, 6.15, wz + .3)); for (let j = 0; j < 4; j++) for (const bx of [-.75, .75]) this.fin.add(mesh(new THREE.SphereGeometry(.17, 10, 8), gold, dx + sx + bx, 2.6 + j * 2.35, wz + .45)); }
      for (const h of [4, 12.4]) this.fin.add(mesh(new THREE.CylinderGeometry(rr + .28, rr + .28, .55, 72, 1, true), travertine, dx, h, dz));
      for (const side of [-1, 1]) { const t = mesh(new THREE.BoxGeometry(17.4, .28, .25), gold, dx + side * 8.25, 18.1, pz + 5.45); t.rotation.z = -side * Math.atan2(5.2, 16.5); this.fin.add(t); }
      this.fin.add(mesh(new THREE.BoxGeometry(33, .22, .2), gold, dx, 15.55, pz + 5.55)); this.fin.add(mesh(new THREE.BoxGeometry(33, .22, .2), gold, dx, 13.95, pz + 5.6));
      this.fin.add(mesh(new THREE.TorusGeometry(1.25, .26, 10, 36), gold, dx, 17.5, pz + 5.45)); this.fin.add(mesh(new THREE.CircleGeometry(.75, 32), gold, dx, 17.5, pz + 5.5));
      // gilded bronze tiles on the top of the dome, leaving the oculus open
      this.gilt.add(mesh(new THREE.SphereGeometry(rr + .14, 72, 14, 0, Math.PI * 2, Math.PI * .1, Math.PI * .2), gold, dx, 15.6, dz));
      for (let i = 0; i < 24; i++) { const g = new THREE.TorusGeometry(rr + .22, .09, 6, 18, Math.PI * .2); g.rotateZ(Math.PI * .2); const m = mesh(g, bronze, dx, 15.6, dz); m.rotation.y = i / 24 * Math.PI * 2; this.gilt.add(m); }
    }
    // ---- the mortar pit near the camera, with lumpy hot lime and a glowing lime kiln ----
    const [px, , pz2] = PIT;
    this.site.add(mesh(new THREE.BoxGeometry(3.6, .5, .25), planks, px, .25, pz2 + 1.3)); this.site.add(mesh(new THREE.BoxGeometry(3.6, .5, .25), planks, px, .25, pz2 - 1.3)); this.site.add(mesh(new THREE.BoxGeometry(.25, .5, 2.8), planks, px - 1.8, .25, pz2)); this.site.add(mesh(new THREE.BoxGeometry(.25, .5, 2.8), planks, px + 1.8, .25, pz2));
    this.site.add(mesh(new THREE.BoxGeometry(3.4, .3, 2.5), mortar, px, .3, pz2));
    for (let i = 0; i < 26; i++) { const s = .07 + (i % 5) * .025; this.site.add(mesh(new THREE.SphereGeometry(s, 12, 8), limeM, px - 1.5 + ((i * 37) % 30) / 10, .45, pz2 - 1.1 + ((i * 53) % 22) / 10)); }
    const kx = px - 4.2, kz = pz2 - 2.5;
    this.site.add(mesh(new THREE.CylinderGeometry(1.1, 1.4, 1.6, 20), brick, kx, .8, kz)); this.site.add(mesh(new THREE.SphereGeometry(.9, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), this.ember, kx, 1.5, kz));
    for (let i = 0; i < 46; i++) { const a = i * 2.4, el = 0.12 + (i / 46) * 1.35, s = .15 + (i % 3) * .025; const m = mesh(new THREE.SphereGeometry(s, 12, 8), limeM, kx + Math.cos(a) * Math.cos(el) * .86, 1.5 + Math.sin(el) * .86, kz + Math.sin(a) * Math.cos(el) * .86); m.scale.y = .75; this.site.add(m); }
    for (let i = 0; i < 3; i++) this.site.add(mesh(new THREE.CylinderGeometry(.3, .26, .5, 16), planks, px + 2.6 + i * .7, .25, pz2 + .6 - i * .3));
    // stone blocks, brick stacks, a treadwheel crane
    for (let i = 0; i < 9; i++) this.site.add(mesh(new THREE.BoxGeometry(1.4, .9, 1), i % 3 ? travertine : brick, -7 + (i % 3) * 1.5, .45 + Math.floor(i / 3) * .9, -6 - (i % 2) * .3));
    const crane = new THREE.Group(); const wheel = mesh(new THREE.TorusGeometry(2.4, .18, 10, 40), wood); wheel.rotation.y = Math.PI / 2; wheel.position.set(0, 2.6, 0); crane.add(wheel);
    for (let i = 0; i < 8; i++) { const sp = mesh(new THREE.BoxGeometry(.12, 4.8, .12), wood, 0, 2.6, 0); sp.rotation.x = i / 8 * Math.PI; crane.add(sp); }
    const boom = mesh(new THREE.BoxGeometry(.35, 14, .35), wood, 0, 7.5, -1.5); boom.rotation.x = -.35; crane.add(boom); crane.add(mesh(new THREE.BoxGeometry(.3, 5, .3), wood, .8, 2.5, 0)); crane.add(mesh(new THREE.BoxGeometry(.3, 5, .3), wood, -.8, 2.5, 0));
    crane.position.set(10, 0, -18); crane.rotation.y = -.5; this.site.add(crane);
    // cypress + umbrella pines + far hills
    const trees: [number, number, number, number][] = [[-14, -4, 1.2, 0], [14, -2, 1.1, 1], [-18, -20, 1.4, 0], [19, -30, 1.3, 1], [-26, -40, 1.5, 0], [28, -48, 1.4, 1], [-9, 10, 1, 0], [12, 12, 1, 1]];
    for (const [x, z, s, kind] of trees) { if (kind === 0) { R.add(mesh(new THREE.CylinderGeometry(.18 * s, .24 * s, 1.2 * s, 8), bark, x, .6 * s, z)); const c = mesh(new THREE.SphereGeometry(1.3 * s, 16, 12), leaf, x, 4 * s, z); c.scale.y = 2.6; R.add(c); }
      else { R.add(mesh(new THREE.CylinderGeometry(.22 * s, .32 * s, 5 * s, 8), bark, x, 2.5 * s, z)); const c = mesh(new THREE.SphereGeometry(3 * s, 18, 12), leaf2, x, 5.6 * s, z); c.scale.y = .42; R.add(c); } }
    // carts and amphorae on the site
    for (let i = 0; i < 3; i++) { const c = new THREE.Group(); c.add(mesh(new THREE.BoxGeometry(2.2, .6, 1.3), planks, 0, 1.0, 0)); for (const sz of [-1, 1]) c.add(mesh(new THREE.TorusGeometry(.55, .1, 8, 20), wood, 0, .58, sz * .72)); c.add(mesh(new THREE.BoxGeometry(2.0, .4, 1.1), travertine, 0, 1.45, 0)); c.position.set(-9 + i * 7, 0, -9 - i * 3); c.rotation.y = i * .7; this.site.add(c); }
    const amph = new THREE.LatheGeometry([[0, 0], [.18, .05], [.3, .35], [.32, .6], [.2, .95], [.1, 1.05], [.13, 1.2], [0, 1.2]].map(([x, y]) => new THREE.Vector2(x, y)), 16);
    const terra = lam("terra", () => ({ color: "#c8743e" }));
    for (let i = 0; i < 7; i++) this.site.add(mesh(amph, terra, -4.2 + (i % 4) * .7, 0, -1.5 - Math.floor(i / 4) * .7));
    // modern overpass pillar (x = 300), grey concrete, with fallen chunks
    const grey = lam("concGrey", () => ({ map: stoneHD("concGrey", ["#9a9a98", "#a4a4a2", "#8f8f8d", "#acacaa"], "#7e7e7c") }));
    const asph = lam("asph", () => ({ color: "#4a4c52" }));
    const rd = mesh(new THREE.PlaneGeometry(200, 200), asph, 300, 0.03, 0); rd.rotation.x = -Math.PI / 2; R.add(rd);
    R.add(mesh(new THREE.BoxGeometry(2.6, 10, 2.6), grey, 300, 5, 0)); R.add(mesh(new THREE.BoxGeometry(46, 1.4, 8), grey, 300, 10.7, 0)); R.add(mesh(new THREE.BoxGeometry(2.6, 10, 2.6), grey, 316, 5, 0));
    for (let i = 0; i < 9; i++) R.add(mesh(new THREE.DodecahedronGeometry(.25 + (i % 3) * .12), grey, 298.5 + (i * 0.37) % 3, .2, 1.6 + (i % 2) * .5));
    // foreground detail: pebbles and dry grass tufts around the work yard
    { let s = 91; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
      const peb = ["#cdb08a", "#a98a66", "#e4cfa8"].map((c, i) => lam("peb" + i, () => ({ color: c }))), tuft = lam("tuft", () => ({ color: "#8fa24a" }));
      const clear = (x: number, z: number) => Math.hypot(x + 1.3, z - 3.4) > .9 && Math.hypot(x + .15, z - 5.3) > .9 && !(Math.abs(x - PIT[0]) < 2.3 && Math.abs(z - PIT[2]) < 1.8);
      for (let i = 0; i < 150; i++) { const x = -11 + rnd() * 22, z = -10 + rnd() * 19, k = .035 + rnd() * .07; if (!clear(x, z)) continue; const m = mesh(new THREE.DodecahedronGeometry(k), peb[i % 3], x, k * .45, z); m.scale.y = .6; m.rotation.y = rnd() * 3; this.site.add(m); }
      for (let i = 0; i < 46; i++) { const x = -11 + rnd() * 22, z = -10 + rnd() * 17; if (!clear(x, z)) continue; for (let j = 0; j < 5; j++) { const h = .14 + rnd() * .16, b = mesh(new THREE.ConeGeometry(.022, h, 5), tuft, x + (j - 2) * .045, h * .45, z + (j % 2) * .04); b.rotation.z = (2 - j) * .22; this.site.add(b); } } }
    // lab (x = -300): walls, floor, table, microscope, a lumpy sample, a chalkboard
    const wallM = lam("labWall", () => ({ color: "#d4efff" })), floorM = lam("labFloor", () => ({ color: "#6d95c9" })), metal = lam("metal", () => ({ color: "#3d4656" })), white = lam("labWhite", () => ({ color: "#f4f4f0" }));
    const lf = mesh(new THREE.PlaneGeometry(14, 14), floorM, -300, 0.04, 0); lf.rotation.x = -Math.PI / 2; R.add(lf);
    R.add(mesh(new THREE.BoxGeometry(14, 7, .3), wallM, -300, 3.5, -4)); R.add(mesh(new THREE.BoxGeometry(.3, 7, 10), wallM, -306, 3.5, 0)); R.add(mesh(new THREE.BoxGeometry(.3, 7, 10), wallM, -294, 3.5, 0));
    R.add(mesh(new THREE.BoxGeometry(1.15, .1, .8), white, -300.42, .95, -1)); for (const [lx, lz] of [[-.52, -.33], [.52, -.33], [-.52, .33], [.52, .33]]) R.add(mesh(new THREE.BoxGeometry(.08, .95, .08), metal, -300.42 + lx, .47, -1 + lz));
    R.add(mesh(new THREE.CylinderGeometry(.14, .19, .08, 20), metal, -300.52, 1.05, -1)); R.add(mesh(new THREE.BoxGeometry(.07, .3, .1), metal, -300.62, 1.23, -1)); const tube = mesh(new THREE.CylinderGeometry(.055, .07, .27, 16), metal, -300.52, 1.3, -1); tube.rotation.z = .5; R.add(tube);
    
    const shelfM = lam("labShelf", () => ({ color: "#a9744a" })), jars = ["#e0685a", "#5ab7c9", "#e8c45a", "#7fbf7a"];
    for (const [sy, sx] of [[2.55, -300.66], [1.95, -300.78]]) { R.add(mesh(new THREE.BoxGeometry(1.25, .07, .3), shelfM, sx, sy, -3.7));
      jars.forEach((c, i) => { R.add(mesh(new THREE.CylinderGeometry(.035, .12, .2, 18), lam("jar" + c, () => ({ color: c })), sx - .42 + i * .28, sy + .135, -3.7)); R.add(mesh(new THREE.CylinderGeometry(.035, .035, .12, 12), white, sx - .42 + i * .28, sy + .29, -3.7)); /* conical lab flasks */ }); }
    R.add(mesh(new THREE.DodecahedronGeometry(.15), grey, -300.12, 1.13, -.85)); for (let i = 0; i < 4; i++) R.add(mesh(new THREE.SphereGeometry(.035, 8, 6), limeM, -300.12 + [.09, -.07, .035, -.1][i], 1.16 + [.08, .02, -.06, .1][i], -.7));
    { const frame = lam("labFrame", () => ({ color: "#f4f4f0" }));
      R.add(mesh(new THREE.PlaneGeometry(1.7, 1.9), frame, -299.0, 2.75, -3.82));
      R.add(mesh(new THREE.PlaneGeometry(1.5, 1.7), lam("labSky", () => ({ map: ctex("labSky", 256, 256, (g, r) => { const gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "#6fb6f0"); gr.addColorStop(1, "#d8efff"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); g.fillStyle = "#ffffff"; for (let i = 0; i < 14; i++) { g.beginPath(); g.arc(40 + r() * 180, 60 + r() * 50, 12 + r() * 22, 0, 7); g.fill(); } g.fillStyle = "#7fae5a"; g.beginPath(); g.ellipse(70, 262, 140, 60, 0, 0, 7); g.fill(); g.fillStyle = "#97bd68"; g.beginPath(); g.ellipse(220, 268, 130, 52, 0, 0, 7); g.fill(); }) })), -299.0, 2.75, -3.79));
      R.add(mesh(new THREE.PlaneGeometry(.06, 1.7), frame, -299.0, 2.75, -3.75)); R.add(mesh(new THREE.PlaneGeometry(1.5, .06), frame, -299.0, 2.75, -3.74));
      const glass = lam("flask", () => ({ color: "#58c8b0" }));
      R.add(mesh(new THREE.ConeGeometry(.13, .24, 16), glass, -300.95, 1.13, -.95)); R.add(mesh(new THREE.CylinderGeometry(.035, .035, .12, 12), glass, -300.95, 1.28, -.95)); }
    for (let i = 0; i < 8; i++) { const h = mesh(new THREE.SphereGeometry(80 + (i % 3) * 30, 32, 16), lam("hill" + (i % 3), () => ({ color: ["#7fae5a", "#8ab866", "#9bbd72"][i % 3] })), -300 + i * 90, -50, -380 - (i % 2) * 60); h.scale.y = .45; h.castShadow = false; R.add(h); }
  }
  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }
  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const t = f / FPS, s = SHOTS[id - 1], L = LIGHTS[s.light], K = LOOK[s.light];
    const prog = domeAt(id, f), era = s.era ?? "build";
    this.site.visible = era !== "today"; this.plaza.visible = era === "today"; this.scaff.visible = era === "build" && prog < 0.999; this.fin.visible = era !== "build"; this.gilt.visible = era === "done";
    this.bands.forEach((b, i) => (b.visible = prog >= (i + 1) / 9 - 1e-3)); this.cap.visible = prog >= 0.999;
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
    this.ember.emissive.setRGB(1.5 + Math.sin(t * 9) * .25, .55 + Math.sin(t * 7) * .1, .08);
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
