#include "metal2.c"
static const float*EM[6];static int EW=512,EH=256;static V SUN={0.12f,-0.19f,-0.97f};static float SC[3]={6,3.6f,1.7f};static float EXPO=1;
void setpano(const float*m0,const float*m1,const float*m2,const float*m3,const float*m4,const float*m5,float sx,float sy,float sz,float r,float g,float b){EM[0]=m0;EM[1]=m1;EM[2]=m2;EM[3]=m3;EM[4]=m4;EM[5]=m5;SUN=norm(v(sx,sy,sz));SC[0]=r;SC[1]=g;SC[2]=b;}
static void samp(const float*m,V d,float*o){float u=(0.5f+atan2f(d.x,-d.z)/6.2831853f)*EW-0.5f,w=acosf(cl(-d.y,-1,1))/3.14159265f*EH-0.5f;int x=(int)floorf(u),y=(int)floorf(w);float fx=u-x,fy=w-y;int x1=(x+1+EW)%EW;x=(x+EW)%EW;int y1=y+1;if(y<0)y=0;if(y1<0)y1=0;if(y>EH-1)y=EH-1;if(y1>EH-1)y1=EH-1;
 const float*a=m+3*(y*EW+x),*b=m+3*(y*EW+x1),*c=m+3*(y1*EW+x),*e=m+3*(y1*EW+x1);for(int j=0;j<3;j++)o[j]=(a[j]*(1-fx)+b[j]*fx)*(1-fy)+(c[j]*(1-fx)+e[j]*fx)*fy;}
static void envl(V d,float rgh,float*o){float l=cl(rgh,0,1)*5;int i=(int)l;if(i>4)i=4;float t=l-i;float a[3],b[3];samp(EM[i],d,a);samp(EM[i+1],d,b);for(int j=0;j<3;j++)o[j]=a[j]*(1-t)+b[j]*t;}
// mats 12: r,g,b,rough,emis,metal,ao,pattern,scale,alpha,wear,clear
#define TILE 16
void duel(const float*P,int n,const float*M,const float*lights,int nl,int W,int H,int x0,int y0,int x1,int y1,float jx,float jy,float zmax,float*out,float*zb,float wt,int shadow){
 if(x0<0)x0=0;if(y0<0)y0=0;if(x1>W)x1=W;if(y1>H)y1=H;if(x1<=x0||y1<=y0)return;
 float*bb=(float*)malloc(sizeof(float)*4*n);
 for(int i=0;i<n;i++){const float*p=P+i*NP;float r,ax,ay,bx,by;if(p[0]==0){r=fmaxf(p[9],p[10]);ax=fminf(p[3],p[6]);bx=fmaxf(p[3],p[6]);ay=fminf(p[4],p[7]);by=fmaxf(p[4],p[7]);}
  else{r=sqrtf(p[15]*p[15]+p[16]*p[16]+p[17]*p[17]);if(p[0]==5)r=p[15]+p[16]+p[17];if(p[0]==1)r=p[15]+p[18]+p[16];if(p[0]==3)r=p[15]*1.2f+p[16];if(p[0]==6)r=p[15]+p[16]+p[17]+p[18];ax=bx=p[3];ay=by=p[4];}
  r+=p[2]*0.6f+3;bb[i*4]=ax-r;bb[i*4+1]=ay-r;bb[i*4+2]=bx+r;bb[i*4+3]=by+r;}
 int TX=(x1-x0+TILE-1)/TILE,TY=(y1-y0+TILE-1)/TILE;
 #pragma omp parallel for schedule(dynamic,2)
 for(int ty=0;ty<TY;ty++){float*L=(float*)malloc(sizeof(float)*NP*n),*A=(float*)malloc(sizeof(float)*NP*n);
 for(int tx=0;tx<TX;tx++){int px0=x0+tx*TILE,py0=y0+ty*TILE,px1=px0+TILE<x1?px0+TILE:x1,py1=py0+TILE<y1?py0+TILE:y1;int m=0,ma=0;
  for(int i=0;i<n;i++){const float*b=bb+i*4;if(b[0]<px1&&b[2]>px0&&b[1]<py1&&b[3]>py0){memcpy(L+NP*m++,P+i*NP,sizeof(float)*NP);}
   if(b[0]<px1+34&&b[2]>px0-34&&b[1]<py1+34&&b[3]>py0-34)memcpy(A+NP*ma++,P+i*NP,sizeof(float)*NP);}
  if(!m)continue;
  for(int yy=py0;yy<py1;yy++)for(int xx=px0;xx<px1;xx++){float X=xx+jx,Y=yy+jy;float t=0;int hit=0;
   for(int i=0;i<80;i++){float d=scene(L,m,v(X,Y,zmax-t),0);if(d<0.15f){hit=1;break;}t+=d;if(t>2.2f*zmax)break;}
   if(!hit)continue;V p=v(X,Y,zmax-t);int mm;scene(L,m,p,&mm);const float e=0.45f;
   V k1=v(1,-1,-1),k2=v(-1,-1,1),k3=v(-1,1,-1),k4=v(1,1,1);
   V N=add(add(mul(k1,scene(L,m,add(p,mul(k1,e)),0)),mul(k2,scene(L,m,add(p,mul(k2,e)),0))),add(mul(k3,scene(L,m,add(p,mul(k3,e)),0)),mul(k4,scene(L,m,add(p,mul(k4,e)),0))));N=norm(N);if(N.z<0.03f){N.z=0.03f;N=norm(N);}
   const float*mt=M+mm*12;float b[3]={mt[0],mt[1],mt[2]};float rg=mt[3],metal=mt[5],clr=mt[11];float ex[3]={0,0,0};
   // object-stable noise: anchor to nearest primitive frame (first in list)
   {const float*q=L;float best=1e9;for(int i=0;i<m;i++){float d=prim(L+i*NP,p);if(d<best){best=d;q=L+i*NP;}}
    V lo;if(q[0]==0){V a=v(q[3],q[4],q[5]),c=v(q[6],q[7],q[8]);V ax=sub(c,a);float ln=len(ax);if(ln>2){ax=mul(ax,1/ln);V s=norm(v(-ax.y,ax.x,0.001f));V r=sub(p,a);V tt=v(ax.y*s.z-ax.z*s.y,ax.z*s.x-ax.x*s.z,ax.x*s.y-ax.y*s.x);lo=v(dot(r,ax),dot(r,s),dot(r,tt));}else lo=sub(p,a);}else{V d=sub(p,v(q[3],q[4],q[5]));lo=v(q[6]*d.x+q[7]*d.y+q[8]*d.z,q[9]*d.x+q[10]*d.y+q[11]*d.z,q[12]*d.x+q[13]*d.y+q[14]*d.z);}
    lo=add(lo,v(q[1]*31+91,q[9]*3,57));float sc=mt[8];float n1=fbm(mul(lo,.035f*sc)),n2=vn(v(lo.x*.05f*sc,lo.y*.8f*sc,lo.z*.8f*sc)),n3=vn(mul(lo,.45f*sc));
    float wear=ss(.50f,.72f,n1)*mt[10];rg=cl(rg+.16f*(n1-.4f)+.30f*wear+.05f*(n2-.5f),0.02f,1);for(int j=0;j<3;j++)b[j]*=(1-.45f*wear)*(.88f+.24f*n1);
    float sr=ss(.86f,.93f,n2)*mt[10];rg=cl(rg-.05f*sr,0.02f,1);for(int j=0;j<3;j++)b[j]=mixf(b[j],.62f,sr*.35f);
    N=norm(add(N,mul(v(n3-.5f,n2-.5f,0),.045f*(1+wear))));if(N.z<0.03f)N.z=0.03f;
    if((int)mt[7]==2){float id;V w=mul(lo,.030f*sc);w.x+=fbm(mul(lo,.05f*sc))*.7f;float e1=voro(w,&id);float gate=ss(.40f,.62f,fbm(add(mul(lo,.020f*sc),v(TT,TT*.6f,3))));float cr=ss(.055f,.008f,e1)*(.12f+.88f*gate);float ht=ss(.26f,0,e1)*gate;float fl=.9f;N=norm(add(N,v((id-.5f)*.30f,(hsh((int)(id*999),2,3)-.5f)*.30f,0)));ex[0]=(cr*7.0f+ht*.50f)*fl;ex[1]=(cr*1.55f+ht*.045f)*fl;ex[2]=cr*.16f*fl;for(int j=0;j<3;j++)b[j]*=.65f+.7f*id;}
    if((int)mt[7]==3){float id;float e1=voro(mul(lo,.055f*sc),&id);N=norm(add(N,v((id-.5f)*.9f,(hsh((int)(id*999),5,1)-.5f)*.9f,0)));float l1=ss(.06f,0,e1);ex[0]=.05f*l1;ex[1]=.16f*l1;ex[2]=.30f*l1;}}
   V view=v(0,0,1);V R=sub(mul(N,2*dot(N,view)),view);float sp[3],df[3];envl(R,rg,sp);envl(N,1.0f,df);
   float ao=1,nv=cl(N.z,0,1);for(int i=1;i<=4;i++){float h=i*7.f;float d=scene(A,ma,add(p,mul(N,h)),0);ao-=(h-d)/h*0.17f*mt[6];}ao=cl(ao,0.12f,1);
   float so=cl(ao+.15f,0,1);float fr=powf(1-nv,5)*.30f;float col[3];
   for(int j=0;j<3;j++){float f0=mixf(.045f,b[j],metal);float F=f0+(cl(1.05f-rg*.5f,f0,1)-f0)*fr;col[j]=sp[j]*F*so+df[j]*b[j]*(1-metal*.88f)*ao;}
   // sun with self shadow
   float nl_=dot(N,SUN);if(nl_>0){float sh=1;if(shadow){float s=4;for(int i=0;i<12;i++){float d=scene(A,ma,add(p,mul(SUN,s)),0);sh=fminf(sh,8*d/s);if(sh<.02f)break;s+=cl(d,3,14);if(s>90)break;}sh=cl(sh,0,1);}
    V Hh=norm(add(SUN,view));float a=rg*rg+.004f;float nh=cl(dot(N,Hh),0,1);float D=a*a/(3.1416f*powf(nh*nh*(a*a-1)+1,2));D=fminf(D,14);for(int j=0;j<3;j++){float f0=mixf(.045f,b[j],metal);float F=f0+(1-f0)*powf(1-cl(dot(Hh,view),0,1),5);col[j]+=SC[j]*sh*nl_*(b[j]*(1-metal*.85f)/3.14f+F*D*.25f/(fmaxf(nl_,.1f)*fmaxf(nv,.1f)+.05f)*.35f);}}
   // edge light wrapping from the low sun behind
   {float rim=powf(1-nv,3.2f)*cl(.55f+.9f*(N.x*SUN.x*2.f-N.y*.55f),0,1.4f)*so;for(int j=0;j<3;j++)col[j]+=SC[j]*.13f*rim*mixf(.6f,b[j]+.35f,metal*.5f);}
   if(clr>0){float cc[3];envl(R,.04f,cc);float F=.04f+.96f*fr;for(int j=0;j<3;j++)col[j]+=cc[j]*F*clr*so;}
   for(int i=0;i<nl;i++){const float*l=lights+i*7;V d=sub(v(l[0],l[1],l[2]),p);float r2=dot(d,d),dl=sqrtf(r2);V u=mul(d,1/dl);float at=1/(1+r2/(l[6]*l[6]));float dd=cl(dot(N,u)*.8f+.2f,0,1);V Hh=norm(add(u,view));float s=powf(cl(dot(N,Hh),0,1),mixf(90,8,rg))*mixf(2.2f,.4f,rg);for(int j=0;j<3;j++){float f0=mixf(.045f,b[j],metal);col[j]+=l[3+j]*at*ao*(dd*b[j]*mixf(.8f,.35f,metal)+s*(f0*.9f+.1f));}}
   float em=mt[4];for(int j=0;j<3;j++)col[j]=(col[j]+ex[j])*(1-cl(em,0,1))+mt[j]*em;
   size_t id=(size_t)yy*W+xx;float*o=out+4*id;for(int j=0;j<3;j++)o[j]+=fminf(col[j],40)*wt;o[3]+=wt;if(zb&&p.z>zb[id])zb[id]=p.z;}
 }free(L);free(A);}free(bb);}
// cloth: verts xyz, normals, uv; triangles; two sided, back-lit
void cloth(const float*V_,const float*N_,const float*UV,const int*T,int nt,int W,int H,float jx,float jy,const float*c0,const float*c1,const float*lights,int nl,float*out,float wt,float*zt){
 for(int i=0;i<W*H;i++)zt[i]=-1e9f;int*own=(int*)malloc(sizeof(int)*W*H);float*ba=(float*)malloc(sizeof(float)*2*W*H);memset(own,255,sizeof(int)*W*H);
 for(int k=0;k<nt;k++){const float*a=V_+3*T[3*k],*b=V_+3*T[3*k+1],*c=V_+3*T[3*k+2];float ar=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);if(fabsf(ar)<1e-4f)continue;int X0=(int)floorf(fminf(a[0],fminf(b[0],c[0])))-1,X1=(int)ceilf(fmaxf(a[0],fmaxf(b[0],c[0])))+1,Y0=(int)floorf(fminf(a[1],fminf(b[1],c[1])))-1,Y1=(int)ceilf(fmaxf(a[1],fmaxf(b[1],c[1])))+1;if(X0<0)X0=0;if(Y0<0)Y0=0;if(X1>W)X1=W;if(Y1>H)Y1=H;
  for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){float px=x+jx,py=y+jy;float w1=((px-a[0])*(c[1]-a[1])-(py-a[1])*(c[0]-a[0]))/ar,w2=((b[0]-a[0])*(py-a[1])-(b[1]-a[1])*(px-a[0]))/ar;if(w1<-1e-4f||w2<-1e-4f||w1+w2>1.0001f)continue;float z=a[2]*(1-w1-w2)+b[2]*w1+c[2]*w2;int id=y*W+x;if(z>zt[id]){zt[id]=z;own[id]=k;ba[2*id]=w1;ba[2*id+1]=w2;}}}
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int id=y*W+x;if(own[id]<0)continue;const int*t=T+3*own[id];float w1=ba[2*id],w2=ba[2*id+1],w0=1-w1-w2;V N=norm(v(N_[3*t[0]]*w0+N_[3*t[1]]*w1+N_[3*t[2]]*w2,N_[3*t[0]+1]*w0+N_[3*t[1]+1]*w1+N_[3*t[2]+1]*w2,N_[3*t[0]+2]*w0+N_[3*t[1]+2]*w1+N_[3*t[2]+2]*w2));if(N.z<0)N=mul(N,-1);
  float u=UV[2*t[0]]*w0+UV[2*t[1]]*w1+UV[2*t[2]]*w2,q=UV[2*t[0]+1]*w0+UV[2*t[1]+1]*w1+UV[2*t[2]+1]*w2;float weave=.90f+.10f*sinf(u*900)*sinf(q*1300);float dirt=.75f+.5f*fbm(v(u*7,q*9,3));float bd=(u<.045f||u>.955f||q>.955f)?1:0;float bl=(u>.06f&&u<.075f)||(u>.925f&&u<.94f)||(q>.925f&&q<.94f)?1:0;float b[3];for(int j=0;j<3;j++)b[j]=(bd+bl>0?c1[j]:c0[j])*weave*dirt;
  float df[3],bk[3];envl(N,1,df);envl(mul(N,-1),1,bk);float nl_=dot(N,SUN),tr=cl(-nl_,0,1);float tl=powf(fabsf(nl_),.8f);V p=v(x+jx,y+jy,zt[id]);float col[3];float fz=powf(1-cl(N.z,0,1),2.5f);
  for(int j=0;j<3;j++){col[j]=df[j]*b[j]*.95f+bk[j]*b[j]*.45f+SC[j]*b[j]*((nl_>0?nl_:0)*.32f+ (nl_<0?tl:0)*.26f)+df[j]*fz*.10f;}
  for(int i=0;i<nl;i++){const float*l=lights+i*7;V d=sub(v(l[0],l[1],l[2]),p);float r2=dot(d,d);V uu=mul(d,1/sqrtf(r2));float at=1/(1+r2/(l[6]*l[6]));for(int j=0;j<3;j++)col[j]+=l[3+j]*at*b[j]*(fabsf(dot(N,uu))*.7f+.2f);}
  if(bd+bl>0){V R=sub(v(0,0,0),v(0,0,1));R=add(R,mul(N,2*N.z));float s[3];envl(R,.35f,s);for(int j=0;j<3;j++)col[j]+=s[j]*c1[j]*.5f;}
  float*o=out+4*id;for(int j=0;j<3;j++)o[j]+=col[j]*wt;o[3]+=wt;}
 free(own);free(ba);}
