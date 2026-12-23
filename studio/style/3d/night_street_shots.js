const K = KAZ, T = K.THREE;
K.config({ hud: false });
K.shot({ dur: 1, hud: false, vignette: false, setup(K) {
  const sc = K.outdoor({ mood: 'night', fogNear: 18, fogFar: 75, sunPos: [-6, 12, -10] });
  sc.add(K.road({ width: 7, length: 200, z: -80 }));
  const walls=[0xc9b7e0,0xb8c9e8,0xe8d2b8,0xd8c0c8,0xbfd8c8,0xe0c8a8], roofs=[0x4a3a6a,0x3a4a7a,0x6a3a3a,0x3a5a4a];
  for (let i=0;i<7;i++){ for (const side of [-1,1]){
    const z=-4-i*9, x=side*8.6;
    const h=K.house(x,z,{wall:walls[(i*2+(side>0))%6],roof:roofs[i%4],rot:side>0?-Math.PI/2:Math.PI/2}); sc.add(h);
    for (const dz of [-1.9,1.9]) { const w=K.box(.12,1,1.2,0xffcf7a,x-side*2.55,1.7,z+dz,{emissive:0xffb84a,emissiveIntensity:1.6}); sc.add(w); }
    const pl=new T.PointLight(0xffb060, 6, 9, 1.6); pl.position.set(x-side*3.6,2,z); sc.add(pl);
    sc.add(K.tree(side*5.4, z-4.5, .9, i*3+side));
  } }
  for (let i=0;i<5;i++){ const z=-1-i*12, x=(i%2?1:-1)*4.4;
    sc.add(K.cyl(.09,.12,5.2,0x22263a,x,2.6,z));
    const head=K.box(.9,.25,.5,0xfff1c4,x-(x>0?.4:-.4),5.15,z,{emissive:0xffe0a0,emissiveIntensity:2.5}); sc.add(head);
    const sl=new T.SpotLight(0xffd08a, 40, 16, .75, .6, 1.4); sl.position.set(x,5,z); sl.target.position.set(x-(x>0?1.5:-1.5),0,z); sc.add(sl); sc.add(sl.target); }
  const car=K.car(0xd04a5a); car.position.set(2.4,0,-14); sc.add(car);
  const moonC=document.createElement('canvas'); moonC.width=moonC.height=256; const g=moonC.getContext('2d'); const gr=g.createRadialGradient(128,128,40,128,128,128); gr.addColorStop(0,'rgba(240,240,255,1)'); gr.addColorStop(.32,'rgba(240,240,255,1)'); gr.addColorStop(.36,'rgba(200,210,255,.35)'); gr.addColorStop(1,'rgba(200,210,255,0)'); g.fillStyle=gr; g.fillRect(0,0,256,256);
  const tx=new T.CanvasTexture(moonC); const sp=new T.Sprite(new T.SpriteMaterial({map:tx,transparent:true,fog:false})); sp.scale.set(16,16,1); sp.position.set(-14,26,-90); sc.add(sp);
  const stars=new T.BufferGeometry(); const r=K.rng(3), pts=[]; for(let i=0;i<400;i++){ pts.push((r()-.5)*300, 30+r()*80, -120-r()*30); } stars.setAttribute('position', new T.Float32BufferAttribute(pts,3));
  sc.add(new T.Points(stars, new T.PointsMaterial({color:0xffffff,size:.5,fog:false})));
  sc.add(new T.AmbientLight(0x7080c0, 1.4)); const cam = K.camera(62); cam.position.set(0.3, 1.7, 5); cam.lookAt(0, 2.4, -20);
  return { scene: sc, camera: cam, update(t,k){} };
}});
