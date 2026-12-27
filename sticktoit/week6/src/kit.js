// week 6 kit: a wet neon street, a grey crowd with red eyes of light, one white hero
import {T,W,H,PI,clamp,lerp,ease,eout,ein,seg,rng,tex,std,LINE,inked,P,mix,gait,Man,pts,rain,Film,cam,look,say,operate,cutAt} from '../eng.js';
export * from '../eng.js';
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export function make(o={}){
const film=new Film(document.getElementById('gl')),og=document.getElementById('o').getContext('2d'),C=cam(46);C.far=400;
const S=new T.Scene();S.background=new T.Color(o.bg||'#0a0716');S.fog=new T.Fog(o.fog||'#1a0c22',16,70);
const hemi=new T.HemisphereLight('#8a7ad0','#1c1020',1.15);S.add(hemi);
const key=new T.DirectionalLight('#dfe4ff',1.7);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-11,right:11,top:11,bottom:-11,near:1,far:60});key.shadow.bias=-.0008;S.add(key,key.target);
const rim=new T.DirectionalLight(o.rim||'#ff3b5c',1.5);S.add(rim,rim.target);
const gl=new T.PointLight('#ffffff',0,14,1.2);S.add(gl);const gl2=new T.PointLight('#ffc44a',0,30,1.0);S.add(gl2);
// ---------- street
const gtx=tex(1024,1024,(g,w,h)=>{g.fillStyle='#241c33';g.fillRect(0,0,w,h);const q=rng(4);for(let i=0;i<2600;i++){g.globalAlpha=.25*q();g.fillStyle=q()<.5?'#000':'#6a5a90';g.beginPath();g.arc(q()*w,q()*h,1+3*q(),0,7);g.fill()}g.globalAlpha=1;g.strokeStyle='rgba(0,0,0,.55)';g.lineWidth=6;for(let i=0;i<=8;i++){g.beginPath();g.moveTo(0,i*h/8);g.lineTo(w,i*h/8);g.stroke();g.beginPath();g.moveTo(i*w/8,0);g.lineTo(i*w/8,h);g.stroke()}},14,26);
const floor=new T.Mesh(new T.PlaneGeometry(90,180),std({map:gtx,roughness:.38,metalness:.35}));floor.rotation.x=-PI/2;floor.position.z=-40;floor.receiveShadow=true;S.add(floor);
const win=s=>tex(256,1024,(g,w,h)=>{g.fillStyle='#0d0a18';g.fillRect(0,0,w,h);const q=rng(s);for(let y=20;y<h-20;y+=46)for(let x=16;x<w-30;x+=42){const r=q();g.fillStyle=r<.70?'#181428':r<.86?'#6a3a78':r<.95?'#ff5a74':'#7fd8ff';g.fillRect(x,y,24,28)}});
const WM=[1,2,3,4].map(s=>{const t=win(s*7);return new T.MeshBasicMaterial({map:t,color:new T.Color(.85,.85,.95)})}),dark=std({color:'#141022',roughness:.9});
const city=new T.Group();S.add(city);{const q=rng(31);for(const s of[-1,1])for(let i=0;i<17;i++){const h=9+16*q(),w=3+2*q(),z=6-i*5.2;const b=new T.Mesh(new T.BoxGeometry(w,h,4.4),[WM[i%4],WM[(i+1)%4],dark,dark,WM[(i+2)%4],dark]);b.position.set(s*(7.6+w/2+1.2*q()),h/2,z);city.add(b);
 const n=new T.Mesh(new T.BoxGeometry(.09,.09,4.0),new T.MeshBasicMaterial({color:i%2?new T.Color(3,.35,.8):new T.Color(.35,1.6,3),fog:true}));n.position.set(s*7.45,2.6+(i%3)*1.3,z);city.add(n)}}
const R=rain(1500,[-9,9,0,13,-22,10],.42,'#aab8ff',8,.30);S.add(R);
// ---------- crowd: baked poses, instanced
const mg=L=>{let n=0;const G=L.map(g=>g.index?g.toNonIndexed():g);G.forEach(g=>n+=g.attributes.position.count);const p=new Float32Array(n*3),q=new Float32Array(n*3);let o=0;G.forEach(g=>{p.set(g.attributes.position.array,o*3);q.set(g.attributes.normal.array,o*3);o+=g.attributes.position.count});const r=new T.BufferGeometry();r.setAttribute('position',new T.BufferAttribute(p,3));r.setAttribute('normal',new T.BufferAttribute(q,3));return r},lc=new T.CylinderGeometry(1,1,1,9,1,true),ls=new T.SphereGeometry(1,10,8),lh=new T.SphereGeometry(1,18,13);
const bake=(p,k)=>{const m=new Man(1.75,'#fff');m.set(0,0,0,0,p);const L=[];m.children.forEach(c=>{if((c.material===LINE)!==!!k)return;c.updateMatrix();const g=(c.geometry.type=='CylinderGeometry'?lc:c.scale.x>.1?lh:ls).clone();g.applyMatrix4(c.matrix);L.push(g)});return mg(L)};
const stand=P({hip:.462,lean:.02,head:.02,n:[.03,-.33],f:[0,-.33],nf:[.06,0],ff:[-.06,0]});
const PO={stand,
 point:P({hip:.462,lean:.10,head:0,n:[.34,.02,.04],f:[0,-.32],nf:[.10,0],ff:[-.08,0]}),
 laugh:P({hip:.455,lean:-.20,head:-.35,n:[.14,-.16,.08],f:[.10,-.17,.08],nf:[.09,0],ff:[-.09,0]}),
 cheer:P({hip:.462,lean:-.04,head:-.2,n:[.08,.34,.13],f:[-.02,.34,.13],nf:[.08,0],ff:[-.08,0]}),
 bow:P({hip:.30,lean:.55,head:.35,n:[.14,-.26,.08],f:[.10,-.27,.08],nf:[.18,0],ff:[-.18,0]}),
 throw:P({hip:.45,lean:-.12,head:-.1,n:[-.10,.30,.10],f:[.26,-.02,.06],nf:[.16,0],ff:[-.14,0]}),
 w0:gait(0,1.75),w1:gait(.40,1.75),w2:gait(.80,1.75),w3:gait(1.20,1.75)};
const N=260,cm=std({color:'#fff',roughness:.7}),IM={},nn={};for(const k in PO){IM[k]=[0,1].map(o=>{const m=new T.InstancedMesh(bake(PO[k],o),o?LINE:cm,N);m.setColorAt(0,new T.Color(1,1,1));m.frustumCulled=false;m.castShadow=!o;S.add(m);return m});nn[k]=0}
// eyes of light on the crowd (two small red dashes, never a face)
const eyeM=new T.MeshBasicMaterial({color:new T.Color(3.2,.25,.35)}),eyes=new T.InstancedMesh(new T.BoxGeometry(.012,.026,.052),eyeM,N*2);eyes.frustumCulled=false;S.add(eyes);let ne=0;
const M4=new T.Matrix4(),Q4=new T.Quaternion(),E4=new T.Euler(),CC=new T.Color(),GRY=new T.Color(.20,.19,.27);
// one of the crowd at x,z looking along yaw
const one=(k,x,y,z,yaw,o={})=>{if(nn[k]>=N)return;const s=o.s||1;E4.set(o.rx||0,yaw,0,'YXZ');Q4.setFromEuler(E4);M4.compose(V(x,y,z),Q4,V(s,s,s));IM[k][0].setMatrixAt(nn[k],M4);IM[k][1].setMatrixAt(nn[k],M4);CC.copy(o.col||GRY).multiplyScalar(o.b??1);IM[k][0].setColorAt(nn[k],CC);nn[k]++;
 if(o.eye!==false){const p=PO[k],ha=p.lean*.6+p.head,sx=p.hx+Math.sin(p.lean)*.30,sy=p.hip+Math.cos(p.lean)*.30,hx=(sx+Math.sin(ha)*.12)*1.75,hy=(sy+Math.cos(ha)*.12)*1.75;for(const d of[-1,1]){const v=V((hx+.146)*s,(hy+.012)*s,d*.05*s).applyEuler(E4).add(V(x,y,z));M4.compose(v,Q4,V(s,s,s));eyes.setMatrixAt(ne++,M4)}}};
// ---------- hero
const him=new Man(1.82,'#ffffff',{em:.62,lw:.034});S.add(him);
// ---------- bits, dust
const CH=[];{const q=rng(6),A=[std({color:'#8a7ab0',flatShading:true}),std({color:'#4a3f66',flatShading:true})];for(let i=0;i<110;i++){const s=inked(new T.IcosahedronGeometry(.04+.09*q(),0).scale(.7+.5*q(),.5+.4*q(),.8+.5*q()),A[i%2],.008);s.q=[q()*6.28,q(),q(),q()*6,q()];S.add(s);CH.push(s)}}
const burst=(t,t0,p,v=4,k=1,a=0,b=55,col)=>{const e=t-t0;if(e<=0||e>1.6)return;for(let i=a;i<b;i++){const s=CH[i],w=v*(.25+s.q[1]);s.visible=true;if(col)s.children[0].material=col;s.position.set(p.x+Math.cos(s.q[0])*w*e,Math.max(.05,p.y+(s.q[2]*1.4*v+.5)*e-5.2*e*e),p.z+Math.sin(s.q[0])*w*e);s.rotation.set(e*7+s.q[3],e*5,0);s.scale.setScalar(k*(1-seg(e,1.0,1.6)))}};
const mot=pts(220,[-7,7,0,10,-20,8],.055,'#c8b8ff',9,.55);S.add(mot);
const K={film,og,C,S,hemi,key,rim,gl,gl2,floor,city,R,him,one,burst,CH,PO,lab:[],FLASH:0,FC:'#fff'};
const SH=[],SAY=[];K.shot=(a,z,f)=>SH.push([a,z,f]);K.tx=(a,z,s,sz,c,y,o={})=>SAY.push([a,z,s,sz,c,y,o]);
K.nm=(s,p,sz=40,up=.36,c='#fff')=>K.lab.push([s,p.clone().add(V(0,up,0)),sz,c]);
K.CUT=[];K.WHIP=[];K.HITS=[];const sk=K.sk=(t,L)=>L.reduce((s,[a,k,d])=>s+(t>a?k*Math.exp(-(t-a)*(d||5))*Math.sin((t-a)*62):0),0);
const reset=t=>{K.lab=[];K.FLASH=0;for(const k in nn)nn[k]=0;ne=0;CH.forEach(c=>c.visible=false);him.visible=true;R.fall(t,13,.10);R.visible=true;mot.move(t,.12,.25);gl.intensity=0;gl2.intensity=0;hemi.intensity=1.15;key.intensity=1.7;rim.intensity=1.5;rim.color.set(o.rim||'#ff3b5c');S.fog.color.set(o.fog||'#1a0c22');S.background.set(o.bg||'#0a0716')};
const fin=()=>{for(const k in IM)IM[k].forEach(m=>{m.count=nn[k];m.visible=nn[k]>0;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true});eyes.count=ne;eyes.visible=ne>0;eyes.instanceMatrix.needsUpdate=true};
// go: camera for this frame; lights follow the point looked at
K.go=(t,p,q,x={})=>{fin();C.fov=x.fov||46;const op=operate(t,C,{p,q,fov:C.fov,roll:x.roll||0},K.CUT,K.WHIP,K.HITS);key.target.position.set(q[0],q[1],q[2]);key.position.set(q[0]+3,q[1]+11,q[2]+7);rim.target.position.set(q[0],q[1],q[2]);rim.position.set(q[0]-5,q[1]+5,q[2]-8);key.target.updateMatrixWorld();rim.target.updateMatrixWorld();film.shot(S,C,t,{ex:x.ex??1.35,vg:x.vg??.85,bl:x.bl??.42,fade:x.fade??1,...op})};
K.start=(before)=>{const draw=t=>{og.clearRect(0,0,W,H);reset(t);const q=SH.find(s=>t>=s[0]&&t<s[1])||SH[SH.length-1];q[2](t);og.drawImage(document.getElementById('gl'),0,0);
 for(const[s,v,sz,c]of K.lab){const p=v.clone().project(C);if(p.z<1&&Math.abs(p.x)<1.05&&p.y<.93&&p.y>-.9)say(og,s,(p.x*.5+.5)*W,(-p.y*.5+.5)*H,sz,c,1,4)}
 if(K.FLASH>.01){og.globalCompositeOperation=K.FLASH>.75?'source-over':'screen';og.globalAlpha=clamp(K.FLASH);og.fillStyle=K.FC;og.fillRect(0,0,W,H);og.globalAlpha=1;og.globalCompositeOperation='source-over'}
 for(const[a,z,s,sz,c,y,o]of SAY)if(t>=a&&t<z){const k=1+(a<=0?0:.16*Math.exp(-(t-a)*14));say(og,s,W/2,y,sz*k,c,a<=0?1:Math.min(1,(t-a)/.05),3)}};
 window.frame=t=>{draw(t);return document.getElementById('o').toDataURL('image/jpeg',.95)};document.fonts.load('900 40px Montserrat').then(()=>document.fonts.load('800 40px Montserrat')).then(async()=>{before&&before();draw(0);window.ready=1})};
return K}
// ---------- real human motion (CMU mocap) on the stickman
// fr = [dist, hip, chest, head, armN(sh,el,hand), armF(3), legN(hip,knee,ankle,toe), legF(4)] in units of the man's height
export function moPose(m,fr,x,y,z,yaw,o={}){const h=m.h,P_=k=>new T.Vector3(fr[1+3*k]*h,fr[2+3*k]*h,fr[3+3*k]*h);m.position.set(x,y,z);m.rotation.set(0,yaw,0);
 const hip=P_(0),ch=P_(1),head=P_(2),A=[[P_(3),P_(4),P_(5)],[P_(6),P_(7),P_(8)]],G=[[P_(9),P_(10),P_(11),P_(12)],[P_(13),P_(14),P_(15),P_(16)]];
 if(o.hands)A.forEach((a,i)=>{const w=o.hw??1;if(w<=0)return;const sh=a[0],t=a[2].clone().lerp(o.hands[i].clone().multiplyScalar(h),w),d=t.clone().sub(sh),L=.185*h,l=Math.min(d.length(),L*1.999)||1e-3;d.setLength(l);const hand=sh.clone().add(d),mid=sh.clone().addScaledVector(d,.5),pole=new T.Vector3(-.3,-.25,i?-1:1).normalize(),ax=d.clone().normalize();pole.addScaledVector(ax,-pole.dot(ax)).normalize();a[1]=mid.addScaledVector(pole,Math.sqrt(Math.max(0,L*L-l*l/4)));a[2]=hand});
 m.put(m.B,[hip,ch],m.r*1.12);A.forEach((a,i)=>m.put(m.A[i],a,m.r));G.forEach((g,i)=>m.put(m.G[i],g,m.r));
 for(const[q,e]of[[m.hd[0],0],[m.hd[1],m.ol]]){q.position.copy(head);q.scale.setScalar(.083*h+e)}m.updateMatrixWorld(true);const w=v=>m.localToWorld(v.clone());return{n:w(A[0][2]),f:w(A[1][2]),head:w(head),sh:w(ch),hip:w(hip)}}
export const moAt=(clip,i)=>{i=Math.max(0,Math.min(clip.length-1.001,i));const a=Math.floor(i),u=i-a;return clip[a].map((v,k)=>v+(clip[a+1][k]-v)*u)};
