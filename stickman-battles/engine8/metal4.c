// Orthographic SDF metal renderer. Units = output px. x right, y down, z toward viewer.
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){float l=len(a);return mul(a,1.f/(l>1e-9f?l:1e-9f));}
static inline float cl(float x,float a,float b){return x<a?a:(x>b?b:x);}
static inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t);}
static inline float mixf(float a,float b,float t){return a+(b-a)*t;}
#define NP 24
// prim: [0]type [1]mat [2]k(smooth) ; capsule: a3 b3 ra rb at 3..10 ; others: c3(3..5) R9(6..14) dims(15..19)
static float prim(const float*p,V q){
  int t=(int)p[0];
  if(t==0){V a=v(p[3],p[4],p[5]),b=v(p[6],p[7],p[8]);V pa=sub(q,a),ba=sub(b,a);
    float h=cl(dot(pa,ba)/(dot(ba,ba)+1e-6f),0,1);return len(sub(pa,mul(ba,h)))-mixf(p[9],p[10],h);}
  V d=sub(q,v(p[3],p[4],p[5]));
  V l=v(p[6]*d.x+p[7]*d.y+p[8]*d.z,p[9]*d.x+p[10]*d.y+p[11]*d.z,p[12]*d.x+p[13]*d.y+p[14]*d.z);
  const float*D=p+15;
  if(t==1){ // gear R,h,teeth,tooth,hole
    float r=sqrtf(l.x*l.x+l.y*l.y),a=atan2f(l.y,l.x);
    float s=cosf(a*D[2]);float w=ss(-0.25f,0.35f,s);
    float R=D[0]+D[3]*w;float d2=r-R;d2=fmaxf(d2,D[4]-r);
    // round lightening holes
    float sec=6.2831853f/5;float aa=a-sec*floorf(a/sec+0.5f);float mr=(D[4]+D[0])*0.5f;
    float hx=r*cosf(aa)-mr,hy=r*sinf(aa);d2=fmaxf(d2,(D[0]-D[4])*0.24f-sqrtf(hx*hx+hy*hy));
    float rim=fmaxf(0,D[1]-0.28f*D[1]*ss(D[0]*0.80f,D[0]*0.74f,r)*ss(D[4]*1.3f,D[4]*1.42f,r));
    float dz=fabsf(l.z)-rim;float e=2.2f;
    float ax=fmaxf(d2+e,0),az=fmaxf(dz+e,0);return (fminf(fmaxf(d2+e,dz+e),0)+sqrtf(ax*ax+az*az)-e)*0.7f;}
  if(t==2){ // rounded box
    float r=D[3];V e=v(fabsf(l.x)-D[0]+r,fabsf(l.y)-D[1]+r,fabsf(l.z)-D[2]+r);
    V m=v(fmaxf(e.x,0),fmaxf(e.y,0),fmaxf(e.z,0));return len(m)+fminf(fmaxf(e.x,fmaxf(e.y,e.z)),0)-r;}
  if(t==3){ // hex nut R,h,hole
    float ax=fabsf(l.x),ay=fabsf(l.y);float dh=fmaxf(ax*0.8660254f+ay*0.5f,ay)-D[0];
    float r=sqrtf(l.x*l.x+l.y*l.y);float cham=(r-D[0]*1.02f)*0.6f+(fabsf(l.z)-D[1]*0.75f)*0.8f;
    dh=fmaxf(dh,D[2]-r);dh=fmaxf(dh,cham);float dz=fabsf(l.z)-D[1];float e=1.6f;
    float x=fmaxf(dh+e,0),z=fmaxf(dz+e,0);return (fminf(fmaxf(dh+e,dz+e),0)+sqrtf(x*x+z*z)-e)*0.85f;}
  if(t==4){ // blade: half width D0, half length D1, half thick D2, tip length D3 (tip at +y)
    float w=D[0]*cl((D[1]-l.y)/D[3],0,1);w=fmaxf(w,0.6f);float ax=fabsf(l.x);
    float th=D[2]*cl(w/D[0],0.05f,1);
    float nx=th,nz=w,il=1/sqrtf(nx*nx+nz*nz);
    float d1=(ax*nx+fabsf(l.z)*nz-w*th)*il;
    float ful=(D[2]*0.34f)*ss(D[0]*0.20f,D[0]*0.10f,ax)*ss(D[1]*0.55f,D[1]*0.45f,l.y);
    return fmaxf(d1+ful,fabsf(l.y)-D[1])*0.75f;}
  if(t==5){ // chain link: half straight D0, R D1, r D2
    V m=v(l.x,fmaxf(fabsf(l.y)-D[0],0),l.z);float a=sqrtf(m.x*m.x+m.y*m.y)-D[1];return sqrtf(a*a+m.z*m.z)-D[2];}
  if(t==6){ // horseshoe magnet: R, half w, half h, leg ; opens to -y... legs toward +x
    float x=l.x,y=l.y;float d2;if(x>0){float yy=fabsf(y)-D[0];d2=fmaxf(fabsf(yy)-D[1],x-D[3]);}
    else d2=fabsf(sqrtf(x*x+y*y)-D[0])-D[1];
    float e=4;float a=fmaxf(d2+e,0),b=fmaxf(fabsf(l.z)-D[2]+e,0);return fminf(fmaxf(d2+e,fabsf(l.z)-D[2]+e),0)+sqrtf(a*a+b*b)-e;}
  if(t==7){ // domed disc (shield): R, depth, half thickness ; local z = outward normal
    float R=D[0],de=D[1],Rs=(R*R+de*de)/(2*de);float r=sqrtf(l.x*l.x+l.y*l.y);float zz=l.z-(de-Rs);
    float d1=fabsf(sqrtf(r*r+zz*zz)-Rs)-D[2];if(zz<0)d1=fmaxf(d1,-zz);return fmaxf(d1,r-R)*0.8f;}
  if(t==8){ // cut ball: R, plane (keeps local y < D1)
    float d1=len(l)-D[0];float e=2;float a=fmaxf(d1+e,0),b=fmaxf(l.y-D[1]+e,0);return fminf(fmaxf(d1+e,l.y-D[1]+e),0)+sqrtf(a*a+b*b)-e;}
  return 1e9f;
}
static float scene(const float*P,int n,V q,int*mat){
  float d=1e9f;int m=0;
  for(int i=0;i<n;i++){const float*p=P+i*NP;float e=prim(p,q);float k=p[2];
    if(k>0&&d<1e8f){float h=cl(0.5f+0.5f*(d-e)/k,0,1);if(e<d)m=(int)p[1];d=mixf(d,e,h)-k*h*(1-h);}
    else if(e<d){d=e;m=(int)p[1];}}
  if(mat)*mat=m;return d;}
static inline float hsh(int x,int y,int z){unsigned h=(unsigned)(x*374761393+y*668265263+z*2147483647);h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
static float vn(V p){int x=(int)floorf(p.x),y=(int)floorf(p.y),z=(int)floorf(p.z);float fx=p.x-x,fy=p.y-y,fz=p.z-z;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
 float r=0;for(int k=0;k<2;k++)for(int j=0;j<2;j++)for(int i=0;i<2;i++)r+=hsh(x+i,y+j,z+k)*(i?fx:1-fx)*(j?fy:1-fy)*(k?fz:1-fz);return r;}
static float fbm(V p){float a=.5f,r=0;for(int i=0;i<5;i++){r+=a*vn(p);p=mul(p,2.03f);p.x+=17;a*=.5f;}return r;}
// voronoi: returns edge distance, cell id
static float voro(V p,float*id){int X=(int)floorf(p.x),Y=(int)floorf(p.y),Z=(int)floorf(p.z);float a=9,b=9;for(int k=-1;k<2;k++)for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){int x=X+i,y=Y+j,z=Z+k;
 V c=v(x+hsh(x,y,z),y+hsh(x+7,y,z+3),z+hsh(x,y+5,z+9));V d=sub(c,p);float q=len(d);if(q<a){b=a;a=q;*id=hsh(x+3,y+11,z+1);}else if(q<b)b=q;}return b-a;}
static float ENV[12]={1,1,1, .62,.62,.62, 0,0,0, 1,1,1}; // key tint, ground tint, rim colour, strip tint
void setenv3(const float*e){for(int i=0;i<12;i++)ENV[i]=e[i];}
static float TT=0;
// studio environment (u = up)
static void env(V r,float rough,float*o){
  float u=-r.y;float w=0.03f+rough*0.35f;
  float L=mixf(0.62f,1.10f,ss(-0.05f,0.95f,u));
  if(u<0)L=mixf(0.62f,0.95f,ss(-0.25f,-0.95f,u));
  float dark=ss(-0.34f-w,-0.10f+w*0.3f,u)*(1-ss(0.02f,0.12f+w,u));
  L*=1-0.90f*(1-rough*0.6f)*dark;
  float side=ss(0.50f-w,0.72f+w,fabsf(r.x))*ss(-0.45f,0.25f,u);L*=1-0.55f*side;
  float strip=ss(0.10f-w,0.20f,r.x)*(1-ss(0.44f,0.54f+w,r.x))*ss(0.22f-w,0.36f+w,u)*(1-ss(0.90f,0.99f,u));
  L+=1.7f*(1-rough*0.7f)*strip;
  float s2=ss(-0.80f-w,-0.70f,r.x)*(1-ss(-0.58f,-0.50f+w,r.x))*ss(-0.2f-w,0.05f,u)*(1-ss(0.5f,0.7f,u));
  L+=1.0f*(1-rough*0.6f)*s2;
  float cam=ss(0.80f,1.0f,r.z);L*=1-0.30f*cam;
  float sb=(1-rough*0.6f)*strip*1.7f,gk=ss(0.05f,-0.25f,u);
  for(int j=0;j<3;j++)o[j]=(L-sb)*mixf(ENV[j],ENV[3+j]*1.4f,gk)+sb*ENV[9+j]+ENV[6+j]*ss(0.15f,-0.75f,r.z)*1.6f;
}
// mats 12: r,g,b,rough,emis,coat,ao, pattern,scale,alpha,p2r?
void render(const float*P0,int n0,const float*M,const float*lights,int nl,int x0,int y0,int x1,int y1,int S,float zmax,float*out,float*zb,int stride){
  float inv=1.f/S;
  const int TS=8; int nx=(x1-x0+TS-1)/TS,ny=(y1-y0+TS-1)/TS;
  float*BB=(float*)malloc(sizeof(float)*4*n0);
  for(int i=0;i<n0;i++){const float*p=P0+i*NP;float m=24+p[2];if((int)p[0]==0){float r=fmaxf(p[9],p[10])+m;BB[4*i]=fminf(p[3],p[6])-r;BB[4*i+1]=fminf(p[4],p[7])-r;BB[4*i+2]=fmaxf(p[3],p[6])+r;BB[4*i+3]=fmaxf(p[4],p[7])+r;}
    else{float r=(fabsf(p[15])+fabsf(p[16])+fabsf(p[18]))*1.5f+m;BB[4*i]=p[3]-r;BB[4*i+1]=p[4]-r;BB[4*i+2]=p[3]+r;BB[4*i+3]=p[4]+r;}}
  #pragma omp parallel for schedule(dynamic,2)
  for(int tl=0;tl<nx*ny;tl++){int tx=x0+(tl%nx)*TS,ty=y0+(tl/nx)*TS;int ex=tx+TS<x1?tx+TS:x1,ey=ty+TS<y1?ty+TS:y1;
   float P[200*NP];int n=0;for(int i=0;i<n0&&n<200;i++)if(BB[4*i]<ex&&BB[4*i+2]>tx&&BB[4*i+1]<ey&&BB[4*i+3]>ty){memcpy(P+n*NP,P0+i*NP,sizeof(float)*NP);n++;}
   if(!n)continue;
   float zn=1e9f;for(int i=0;i<n;i++){const float*p=P+i*NP;float r;float z;if((int)p[0]==0){r=fmaxf(p[9],p[10]);z=fminf(p[5],p[8]);}else{r=(fabsf(p[15])+fabsf(p[16])+fabsf(p[18]))*1.5f;z=p[5];}zn=fminf(zn,z-r-p[2]-4);}float tm=zmax-zn;float ts0=0;{float cx=tx+TS*.5f,cy=ty+TS*.5f;int em=0;for(int i=0;i<80;i++){float d=scene(P,n,v(cx,cy,zmax-ts0),0)-(TS*.7072f+.3f);if(d<0.4f)break;ts0+=d;if(ts0>tm){em=1;break;}}if(em)continue;}
  for(int yy=ty*S;yy<ey*S;yy++)for(int xx=tx*S;xx<ex*S;xx++){
    V q=v((xx+0.5f)*inv,(yy+0.5f)*inv,zmax);float t=ts0;int hit=0;
    for(int i=0;i<90;i++){float d=scene(P,n,v(q.x,q.y,zmax-t),0);if(d<0.12f){hit=1;break;}t+=d;if(t>tm)break;}
    if(!hit)continue;
    V p=v(q.x,q.y,zmax-t);int m;scene(P,n,p,&m);const float e=0.5f;
    V k1=v(1,-1,-1),k2=v(-1,-1,1),k3=v(-1,1,-1),k4=v(1,1,1);
    V N=add(add(mul(k1,scene(P,n,add(p,mul(k1,e)),0)),mul(k2,scene(P,n,add(p,mul(k2,e)),0))),
            add(mul(k3,scene(P,n,add(p,mul(k3,e)),0)),mul(k4,scene(P,n,add(p,mul(k4,e)),0))));N=norm(N);
    if(N.z<0.02f){N.z=0.02f;N=norm(N);}
    V view=v(0,0,1);V R;
    const float*mt=M+m*12;float c[3];float base[3]={mt[0],mt[1],mt[2]};float rgh=mt[3],emi=mt[4],coat=mt[5];int pat=(int)mt[7];float sc=mt[8];float ex[3]={0,0,0};float alpha=mt[9];
    if(pat==1){float n1=vn(v(p.x*.06f*sc,p.y*.9f*sc,p.z*.06f)),n2=fbm(mul(p,.03f*sc));rgh+=.10f*n2;N=norm(add(N,v(0,(n1-.5f)*.05f,0)));for(int j=0;j<3;j++)base[j]*=.90f+.2f*n2;}
    if(pat==2){float id;V w=mul(p,sc);w.x+=fbm(mul(p,sc*1.3f))*.5f;float e1=voro(w,&id);float cr=ss(.16f,.02f,e1);float ht=ss(.35f,.0f,e1)*.5f;float fl=.6f+.6f*fbm(mul(p,sc*.8f));
      N=norm(add(N,v((id-.5f)*.35f,(hsh((int)(id*999),2,3)-.5f)*.35f,0)));for(int j=0;j<3;j++)base[j]*=.7f+.6f*id;ex[0]=(cr*2.2f+ht*.55f)*fl;ex[1]=(cr*.95f+ht*.08f)*fl;ex[2]=cr*.18f*fl;}
    if(pat==3){float id;float e1=voro(mul(p,sc),&id);N=norm(add(N,v((id-.5f)*1.0f,(hsh((int)(id*999),5,1)-.5f)*1.0f,0)));float l1=ss(.07f,.0f,e1);for(int j=0;j<3;j++)ex[j]=l1*.30f+.10f*(1-N.z)*(j==2?1.6f:(j==1?1.1f:.6f));}
    if(pat==4){V w=mul(p,sc);float h0=fbm(w),hx=fbm(add(w,v(.06f,0,0))),hy=fbm(add(w,v(0,.06f,0)));N=norm(add(N,v((h0-hx)*7,(h0-hy)*7,0)));float id;float e1=voro(mul(w,.55f),&id);float g=ss(.0f,.10f,e1);for(int j=0;j<3;j++)base[j]*=(.55f+.9f*h0)*(.35f+.65f*g);}
    if(pat==5){V w=mul(p,sc);w.y+=TT;float h0=fbm(w),hx=fbm(add(w,v(.05f,0,0))),hy=fbm(add(w,v(0,.05f,0)));N=norm(add(N,v((h0-hx)*4.5f,(h0-hy)*4.5f,0)));float ca=powf(1-fabsf(2*fbm(mul(w,1.7f))-1),9);ex[0]=ca*.25f;ex[1]=ca*.45f;ex[2]=ca*.5f;}
    if(pat==6){V w=mul(p,sc);w.y+=TT;float h0=fbm(w);float g=ss(.30f,.72f,h0+.22f*(N.z-.5f));ex[0]=.95f*g+.25f;ex[1]=.62f*g*g+.05f;ex[2]=.16f*g*g*g;}
    if(N.z<0.02f){N.z=0.02f;N=norm(N);}R=sub(mul(N,2*dot(N,view)),view);env(R,rgh,c);
    float ao=1;for(int i=1;i<=4;i++){float h=i*6.5f;float d=scene(P,n,add(p,mul(N,h)),0);ao-=(h-d)/h*0.17f*mt[6];}ao=cl(ao,0.25f,1);
    float fr=powf(1-cl(N.z,0,1),4);float up=0.5f-0.5f*N.y;float col[3];
    for(int j=0;j<3;j++){float tint=base[j];float f=tint+(1-tint)*fr*0.75f;
      col[j]=f*c[j]*(0.86f)+tint*(0.10f+0.22f*up);}
    // clear coat highlight
    V L=norm(v(0.38f,-0.72f,0.62f));V Hh=norm(add(L,view));float sp=powf(cl(dot(N,Hh),0,1),160)*1.6f*coat+powf(cl(dot(N,Hh),0,1),22)*0.16f*coat;
    for(int j=0;j<3;j++)col[j]=col[j]*ao+sp;
    for(int i=0;i<nl;i++){const float*l=lights+i*7;V d=sub(v(l[0],l[1],l[2]),p);float r2=dot(d,d);float dl=sqrtf(r2);V u=mul(d,1/dl);
      float at=1/(1+r2/(l[6]*l[6]));float df=cl(dot(N,u)*0.75f+0.25f,0,1);V hv=norm(add(u,view));float s=powf(cl(dot(N,hv),0,1),30);
      for(int j=0;j<3;j++)col[j]+=l[3+j]*at*(df*(0.25f+0.75f*base[j])*0.8f+s*0.9f)*(0.5f+0.5f*ao);}
    for(int j=0;j<3;j++)col[j]=mixf(col[j]+ex[j],mt[j]*1.6f,emi);
    float*o=out+4*((size_t)yy*stride+xx);
    for(int j=0;j<3;j++){float x=fmaxf(col[j],0);x=x<0.8f?x:0.8f+0.2f*(1-expf(-(x-0.8f)/0.2f));o[j]=x;}
    float A=cl(alpha+(1-alpha)*(fr*1.2f+cl(sp,0,1)+.35f*powf(1-N.z,2)),0,1);for(int j=0;j<3;j++)o[j]*=A;o[3]=A;zb[(size_t)yy*stride+xx]=p.z;
  }}
  free(BB);
}

void settime(float t){TT=t;}
