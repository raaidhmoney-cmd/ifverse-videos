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
  return 1e9f;
}
static float scene(const float*P,int n,V q,int*mat){
  float d=1e9f;int m=0;
  for(int i=0;i<n;i++){const float*p=P+i*NP;float e=prim(p,q);float k=p[2];
    if(k>0&&d<1e8f){float h=cl(0.5f+0.5f*(d-e)/k,0,1);if(e<d)m=(int)p[1];d=mixf(d,e,h)-k*h*(1-h);}
    else if(e<d){d=e;m=(int)p[1];}}
  if(mat)*mat=m;return d;}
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
  o[0]=L*0.985f;o[1]=L*0.995f;o[2]=L*1.02f;
}
// mats: 7 floats each: r,g,b, rough, emis, coat, ao
void render(const float*P,int n,const float*M,const float*lights,int nl,int x0,int y0,int x1,int y1,int S,float zmax,float*out,float*zb,int stride){
  float inv=1.f/S;
  #pragma omp parallel for schedule(dynamic,8)
  for(int yy=y0*S;yy<y1*S;yy++)for(int xx=x0*S;xx<x1*S;xx++){
    V q=v((xx+0.5f)*inv,(yy+0.5f)*inv,zmax);float t=0;int hit=0;
    for(int i=0;i<90;i++){float d=scene(P,n,v(q.x,q.y,zmax-t),0);if(d<0.12f){hit=1;break;}t+=d;if(t>2*zmax)break;}
    if(!hit)continue;
    V p=v(q.x,q.y,zmax-t);int m;scene(P,n,p,&m);const float e=0.5f;
    V k1=v(1,-1,-1),k2=v(-1,-1,1),k3=v(-1,1,-1),k4=v(1,1,1);
    V N=add(add(mul(k1,scene(P,n,add(p,mul(k1,e)),0)),mul(k2,scene(P,n,add(p,mul(k2,e)),0))),
            add(mul(k3,scene(P,n,add(p,mul(k3,e)),0)),mul(k4,scene(P,n,add(p,mul(k4,e)),0))));N=norm(N);
    if(N.z<0.02f){N.z=0.02f;N=norm(N);}
    V view=v(0,0,1);V R=sub(mul(N,2*dot(N,view)),view);
    const float*mt=M+m*7;float c[3];env(R,mt[3],c);
    float ao=1;for(int i=1;i<=4;i++){float h=i*9.f;float d=scene(P,n,add(p,mul(N,h)),0);ao-=(h-d)/h*0.17f*mt[6];}ao=cl(ao,0.25f,1);
    float fr=powf(1-cl(N.z,0,1),4);float up=0.5f-0.5f*N.y;float col[3];
    for(int j=0;j<3;j++){float tint=mt[j];float f=tint+(1-tint)*fr*0.75f;
      col[j]=f*c[j]*(0.86f)+tint*(0.10f+0.22f*up);}
    // clear coat highlight
    V L=norm(v(0.38f,-0.72f,0.62f));V Hh=norm(add(L,view));float sp=powf(cl(dot(N,Hh),0,1),160)*1.6f*mt[5]+powf(cl(dot(N,Hh),0,1),22)*0.16f*mt[5];
    for(int j=0;j<3;j++)col[j]=col[j]*ao+sp;
    for(int i=0;i<nl;i++){const float*l=lights+i*7;V d=sub(v(l[0],l[1],l[2]),p);float r2=dot(d,d);float dl=sqrtf(r2);V u=mul(d,1/dl);
      float at=1/(1+r2/(l[6]*l[6]));float df=cl(dot(N,u)*0.75f+0.25f,0,1);V hv=norm(add(u,view));float s=powf(cl(dot(N,hv),0,1),30);
      for(int j=0;j<3;j++)col[j]+=l[3+j]*at*(df*(0.25f+0.75f*mt[j])*0.8f+s*0.9f)*(0.5f+0.5f*ao);}
    for(int j=0;j<3;j++)col[j]=mixf(col[j],mt[j]*1.6f,mt[4]);
    float*o=out+4*((size_t)yy*stride+xx);
    for(int j=0;j<3;j++){float x=fmaxf(col[j],0);x=x<0.8f?x:0.8f+0.2f*(1-expf(-(x-0.8f)/0.2f));o[j]=x;}
    o[3]=1;zb[(size_t)yy*stride+xx]=p.z;
  }
}
