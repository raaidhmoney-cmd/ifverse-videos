
// ================= lib2: cinematic post (DOF + grade + grain), puppets, rounded boxes =================
const RW = K.W, RH = K.H;
function makePost(renderer, { grade = {}, maxCoc = 16 } = {}) {
  const rt = new T.WebGLRenderTarget(RW, RH, { type: T.HalfFloatType, samples: 4 });
  rt.depthTexture = new T.DepthTexture(RW, RH); rt.depthTexture.type = T.UnsignedIntType;
  const mat = new T.ShaderMaterial({
    uniforms: { tCol: { value: rt.texture }, tDep: { value: rt.depthTexture }, near: { value: .05 }, far: { value: 400 },
      focus: { value: 5 }, aper: { value: .9 }, res: { value: new T.Vector2(RW, RH) }, maxCoc: { value: maxCoc * RW / 1440 },
      lift: { value: new T.Vector3(...(grade.lift || [0.0, 0.01, 0.03])) }, gain: { value: new T.Vector3(...(grade.gain || [1.04, 1.0, .96])) },
      sat: { value: grade.sat ?? 1.12 }, con: { value: grade.con ?? 1.08 }, vig: { value: grade.vig ?? .32 }, seed: { value: 0 }, exposure: { value: grade.exp ?? 1 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }',
    fragmentShader: `#include <packing>
      uniform sampler2D tCol, tDep; uniform float near, far, focus, aper, maxCoc, sat, con, vig, seed, exposure; uniform vec2 res; uniform vec3 lift, gain; varying vec2 vUv;
      float vz(vec2 uv){ float d=texture2D(tDep,uv).x; return -perspectiveDepthToViewZ(d,near,far); }
      float coc(float z){ return clamp(abs(1.0/focus - 1.0/z)*aper*focus, 0.0, 1.0); }
      void main(){
        float z=vz(vUv), c=coc(z); vec3 acc=texture2D(tCol,vUv).rgb; float wsum=1.0;
        if (c*maxCoc > .6) {
          for (int i=1;i<28;i++){ float fi=float(i); float r=sqrt(fi/27.0)*c*maxCoc; float a=fi*2.39996;
            vec2 o=vec2(cos(a),sin(a))*r/res; float zs=vz(vUv+o); float cs=coc(zs);
            float w = (zs < z) ? smoothstep(0.0,.15,cs) : 1.0;  // nearer samples only bleed when they are blurred too
            acc+=texture2D(tCol,vUv+o).rgb*w; wsum+=w; }
        }
        gl_FragColor=vec4(acc/wsum*exposure,1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        vec3 col=gl_FragColor.rgb;
        col = col*gain + lift*(1.0-col);
        float l=dot(col,vec3(.2126,.7152,.0722)); col=mix(vec3(l),col,sat);
        col=(col-.5)*con+.5;
        vec2 q=vUv-.5; col*=1.0-vig*dot(q*vec2(1.0,1.3),q*vec2(1.0,1.3))*2.2;
        float n=fract(sin(dot(vUv*res+seed,vec2(12.9898,78.233)))*43758.5453); col+=(n-.5)*.035;
        gl_FragColor=vec4(clamp(col,0.0,1.0),1.0);
      }`,
    depthTest: false, depthWrite: false });
  const quad = new T.Mesh(new T.PlaneGeometry(2, 2), mat); quad.frustumCulled = false; const qs = new T.Scene(); qs.add(quad); const qc = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  return {
    u: mat.uniforms,
    render(scene, cam, focusDist, aperture = .9) { mat.uniforms.near.value = cam.near; mat.uniforms.far.value = cam.far; mat.uniforms.focus.value = Math.max(.3, focusDist); mat.uniforms.aper.value = aperture; mat.uniforms.seed.value = (mat.uniforms.seed.value + 17.3) % 1000;
      renderer.setRenderTarget(rt); renderer.render(scene, cam); renderer.setRenderTarget(null); renderer.render(qs, qc); }
  };
}
// redrawn-per-frame character card (animated limbs, faces, lip flap)
function puppet(sc, drawFn, h, x, y, z, { lit = .5, w = 700, hh = 1360 } = {}) {
  const c = cv(w, hh), tx = new T.CanvasTexture(c); tx.colorSpace = T.SRGBColorSpace; tx.anisotropy = 8;
  const geo = new T.PlaneGeometry(h * w / hh, h); geo.translate(0, h / 2, 0);
  const m = new T.MeshStandardMaterial({ map: tx, alphaTest: .5, side: T.DoubleSide, roughness: 1, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: lit });
  const p = new T.Mesh(geo, m); p.position.set(x, y, z); p.castShadow = true;
  p.customDepthMaterial = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking, map: tx, alphaTest: .5 });
  sc.add(p); let key = '';
  return { mesh: p, draw(params) { const k = JSON.stringify(params); if (k === key) return; key = k; const src = drawFn(params); const g = c.getContext('2d'); g.clearRect(0, 0, w, hh); g.drawImage(src, 0, 0, w, hh); tx.needsUpdate = true; },
    face(cam) { const wp = p.getWorldPosition(new T.Vector3()); p.lookAt(cam.position.x, wp.y, cam.position.z); if (p.parent && p.parent !== sc) { /* parented: face in world */ const q = p.parent.getWorldQuaternion(new T.Quaternion()).invert(); p.quaternion.premultiply(q); } } };
}
function rbox(w, h, d, r, seg = 4) {
  const g = new T.BoxGeometry(w, h, d, seg * 2, seg * 2, seg * 2), p = g.attributes.position, v = new T.Vector3(), inner = new T.Vector3(w / 2 - r, h / 2 - r, d / 2 - r);
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const cl = new T.Vector3(Math.max(-inner.x, Math.min(inner.x, v.x)), Math.max(-inner.y, Math.min(inner.y, v.y)), Math.max(-inner.z, Math.min(inner.z, v.z)));
    const dlt = v.clone().sub(cl); if (dlt.lengthSq() > 1e-9) { dlt.normalize().multiplyScalar(r); v.copy(cl).add(dlt); } p.setXYZ(i, v.x, v.y, v.z); }
  g.computeVertexNormals(); return g;
}
const ampAt = gt => AMP[Math.max(0, Math.min(AMP.length - 1, Math.round(gt * 30)))] || 0;
