// heightfield ocean + island renderer
#include <cmath>
#include <algorithm>
#include <vector>
#include <cstring>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}static inline V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);}static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V nz(V a){return a*(1/sqrtf(dot(a,a)+1e-12f));}static inline V cr(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}static inline V mix(V a,V b,float t){return a*(1-t)+b*t;}
static const int GW=900,GH=1150;
extern "C"{
struct P{int W,H;float cam[3],R[9],foc;float time;float moon[3];float mcol[3];float flash,fx,fz;float storm;float amp;float fog;float expo;
 int nl;float L[40*7];int nt;float T[2*16];float day;};
}
static const float*TB,*SH,*VG,*OH,*OF,*NZ,*CN,*TT[2];static int TW[2],THh[2];static float OL=200;
static inline float wrap(const float*a,int N,float u,float v){u-=floorf(u);v-=floorf(v);u*=N;v*=N;int x=(int)u,y=(int)v;float fx=u-x,fy=v-y;x&=N-1;y&=N-1;int X=(x+1)&(N-1),Y=(y+1)&(N-1);return (a[y*N+x]*(1-fx)+a[y*N+X]*fx)*(1-fy)+(a[Y*N+x]*(1-fx)+a[Y*N+X]*fx)*fy;}
static inline float grid(const float*a,float x,float z){x=cl(x,0,GW-1.01f);z=cl(z,0,GH-1.01f);int i=(int)x,j=(int)z;float fx=x-i,fz=z-j;const float*p=a+j*GW+i;return (p[0]*(1-fx)+p[1]*fx)*(1-fz)+(p[GW]*(1-fx)+p[GW+1]*fx)*fz;}
static inline float terr(float x,float z){float b=grid(TB,x,z);if(b<-2.5f)return b;float v=grid(VG,x,z);return b+wrap(NZ,1024,x/38,z/38)*1.0f*cl(b*.5f+1.2f,0,1)+wrap(CN,1024,x/52,z/52)*2.6f*v;}
static float g_amp;
static inline float sea(float x,float z,float lod){float s=grid(SH,x,z);if(x<0||z<0||z>GH)s=1;float h=wrap(OH,512,x/OL,z/OL)*g_amp*s;h*=1-.97f*ss(240,560,lod);if(lod<260)h+=wrap(OH,512,x/41.3f+.31f,z/41.3f)*.17f*(.5f+.5f*s)*g_amp*.55f*(1-lod/260);return h;}
struct Hit{float t;int k;};
static Hit march(V o,V d,float t0,float tm,int N,float q){float t=t0;const float top=26;if(o.y>top){if(d.y>=0)return{1e9,0};t=max(t,(o.y-top)/-d.y);}float pt=t;
 for(int i=0;i<N&&t<tm;i++){V p=o+d*t;if(p.y>top&&d.y>0)return{1e9,0};float hs=sea(p.x,p.z,t),ht=terr(p.x,p.z);float h=max(hs,ht);float g=p.y-h;
  if(g<0){float a=pt,b=t;for(int j=0;j<6;j++){float m=(a+b)/2;V r=o+d*m;float hh=max(sea(r.x,r.z,m),terr(r.x,r.z));if(r.y<hh)b=m;else a=m;}V r=o+d*b;return{b,terr(r.x,r.z)>sea(r.x,r.z,b)?2:1};}
  pt=t;t+=max(g*q,.05f+t*.0045f);}
 if(d.y<-.0005f){float tp=o.y/-d.y;if(tp<6000)return{tp,1};}return{1e9,0};}
static const P*G;
static V sky(V d,bool rf){float y=max(d.y,0.f);float D=G->day;V z=mix(V(.010f,.020f,.036f),V(.09f,.20f,.38f),D),h=mix(V(.060f,.096f,.125f),V(.50f,.58f,.62f),D);V md(G->moon[0],G->moon[1],G->moon[2]);float m=max(dot(d,md),0.f);V c=mix(h,z,powf(y,.42f));V mc(G->mcol[0],G->mcol[1],G->mcol[2]);
 float k=1/(y+.16f);float u=d.x*k*.09f+G->time*.0035f,v=d.z*k*.09f;float n=wrap(NZ,1024,u,v)*.62f+wrap(NZ,1024,u*2.7f+.3f,v*2.7f)*.28f+(rf?0:wrap(NZ,1024,u*6.1f,v*6.1f+.2f)*.14f);float cd=ss(-.35f,.75f,n+G->storm*.5f);
 float mg=powf(m,9)*.35f+powf(m,60)*.8f;c=c+mc*mg*(1-.72f*cd);V cc=mix(mix(V(.012f,.019f,.028f),V(.26f,.31f,.36f),D),mix(V(.075f,.098f,.115f),V(.74f,.74f,.72f),D)+mc*(powf(m,14)*.9f),cl(.5f-n*.62f));c=mix(c,cc,cd*(.86f-.16f*D));
 if(!rf){float disc=ss(.99955f,.9998f,dot(d,md));c=c+mc*disc*7*(1-cd*.8f);}
 if(G->flash>0){V fd=nz(V(G->fx,.16f,G->fz));float f=powf(max(dot(d,fd),0.f),5);c=c+V(.75f,.88f,1.1f)*G->flash*(f*.80f+.045f)*(.45f+.75f*cl(.5f+n*.7f));}
 return c;}
static V fogc(V d){V md(G->moon[0],G->moon[1],G->moon[2]);V a=nz(V(d.x,0,d.z)),b=nz(V(md.x,0,md.z));float m=max(dot(a,b),0.f);V c=mix(V(.050f,.078f,.100f),V(.42f,.49f,.53f),G->day)+V(G->mcol[0],G->mcol[1],G->mcol[2])*(powf(m,8)*.13f);V f=nz(V(G->fx,0,G->fz));return c+V(.75f,.88f,1.1f)*(G->flash*(.05f+.30f*powf(max(dot(a,f),0.f),4)));}
static bool text(V o,V d,float&tb,V&col){bool any=false;for(int q=0;q<G->nt;q++){const float*T=G->T+q*16;V c(T[0],T[1],T[2]),r(T[3],T[4],T[5]),u(T[6],T[7],T[8]);float w=T[9],h=T[10],dp=T[11];V n=nz(cr(r,u));V cf(T[12],T[13],T[14]);float al=T[15];if(al<=0)continue;const int K=22;for(int i=0;i<K;i++){V pc=c-n*(dp*i/K);float dn=dot(d,n);if(fabsf(dn)<1e-4f)break;float t=dot(pc-o,n)/dn;if(t<.1f||t>tb)continue;V p=o+d*t-pc;float a=dot(p,r)/w+.5f,b=.5f-dot(p,u)/h;if(a<0||a>=1||b<0||b>=1)continue;int X=(int)(a*TW[q]),Y=(int)(b*THh[q]);if(TT[q][Y*TW[q]+X]>.5f){tb=t;float k=i?(.20f+.16f*(1-(float)i/K)):1;float g=i?1:(1.12f-.35f*b);col=cf*(k*g*al);any=true;break;}}}return any;}
static V lights(V p,V n,V v,float sp,float pw,float df){V c;for(int i=0;i<G->nl;i++){const float*L=G->L+i*7;V l=V(L[0],L[1],L[2])-p;float d2=dot(l,l);V ln=l*(1/sqrtf(d2));float a=L[6]/(d2+3);float nl=max(dot(n,ln),0.f);V h=nz(ln+v);float s=powf(max(dot(n,h),0.f),pw)*sp;c=c+V(L[3],L[4],L[5])*(a*nl*df+s*L[6]/(sqrtf(d2)*9+12));}return c;}
static V shade(V o,V d,Hit h,V&alb){V p=o+d*h.t;V md(G->moon[0],G->moon[1],G->moon[2]),mc(G->mcol[0],G->mcol[1],G->mcol[2]);V v=d*-1;float t=h.t;
 if(h.k==2){float e=.18f+t*.0016f;V n=nz(V(terr(p.x-e,p.z)-terr(p.x+e,p.z),2*e,terr(p.x,p.z-e)-terr(p.x,p.z+e)));float b=grid(TB,p.x,p.z),vg=grid(VG,p.x,p.z);float cn=wrap(CN,1024,p.x/52,p.z/52),nn=wrap(NZ,1024,p.x/9,p.z/9);V rock=V(.115f,.105f,.095f)*(1+.35f*nn),veg=mix(V(.035f,.062f,.028f),V(.075f,.090f,.042f),cl(cn*.8f+nn*.12f)),sand(.32f,.27f,.19f);V a=mix(rock,veg,ss(.15f,.6f,vg));if(vg<.0f)a=mix(a,sand,cl(-vg));
  float wet=ss(1.6f,.0f,p.y);a=a*(1-.55f*wet);float sh=1;{float s=.5f;for(int i=0;i<22;i++){V q=p+md*s+V(0,.12f,0);float g=q.y-terr(q.x,q.z);sh=min(sh,cl(.5f+5*g/s));if(sh<=.01f)break;s+=max(.35f,g*.6f);if(q.y>27)break;}}
  float ao=cl(.28f+cn*.75f*vg+(1-vg)*.55f);V c=a*(mc*(max(dot(n,md),0.f)*sh*2.3f)+mix(V(.055f,.082f,.108f),V(.36f,.44f,.52f),G->day)*(1.55f*ao*(.55f+.45f*n.y)));c=c+a*V(.8f,.95f,1.15f)*(G->flash*.9f*max(dot(n,nz(V(G->fx,.45f,G->fz))),0.f)*ao);V vl=lights(p,n,v,0,1,1);c=c+a*vl;
  float rim=powf(1-max(dot(n,v),0.f),3)*max(-dot(d,md)*-1,0.f);c=c+mc*(rim*.10f*sh);
  float fo=ss(.9f+G->amp*.25f,.05f,p.y-sea(p.x,p.z,0))*cl(.35f+nn*.6f+.35f);c=mix(c,V(.30f,.36f,.40f)*(.55f+2.2f*max(mc.x,.05f))+V(.8f,.9f,1.f)*(G->flash*.3f),fo*.55f);return c;}
 // sea
 float e=.10f+t*.0030f;float s=grid(SH,p.x,p.z);V n=nz(V(sea(p.x-e,p.z,t)-sea(p.x+e,p.z,t),2*e,sea(p.x,p.z-e,t)-sea(p.x,p.z+e,t)));
 n=nz(mix(n,V(0,1,0),ss(220,800,t)*.93f));float rf=cl(1-t/170)*(.055f+.05f*G->amp);n=nz(n+V(wrap(NZ,1024,p.x/7+G->time*.05f,p.z/7)*rf+wrap(NZ,1024,p.x/2.3f-G->time*.09f,p.z/2.3f+G->time*.04f)*rf*.6f,0,wrap(NZ,1024,p.z/7+.4f,p.x/7+G->time*.045f)*rf+wrap(NZ,1024,p.z/2.3f+.7f,p.x/2.3f)*rf*.6f));
 float nv=max(dot(n,v),.02f);float F=.02f+.98f*powf(1-nv,5);F=min(F,.93f);V r=d-n*(2*dot(d,n));if(r.y<.015f)r.y=.015f;r=nz(r);V rc=sky(r,true);
 V po=p+V(0,.05f,0);float tt=1e8;V tc;bool th=text(po,r,tt,tc);
 if(t<420){Hit rh=march(po,r,.8f,190,34,.75f);if(rh.k==2&&rh.t<tt){V q=po+r*rh.t;float vg=grid(VG,q.x,q.z);rc=mix(V(.016f,.021f,.024f),V(.012f,.019f,.016f),cl(vg))+V(.10f,.12f,.14f)*(G->flash*.35f);th=false;}}
 if(th)rc=tc*.85f;
 V deep=V(.004f,.017f,.024f)*(1+3.2f*G->day),sc=V(.006f,.040f,.045f)*(1+2.6f*G->day);float cre=cl((p.y+.4f)*.42f);V bc=mix(deep,sc,cre*.75f)*(1+1.1f*G->flash)+sc*(mc.x*cre*.5f*max(dot(d,md),0.f));V c=bc*(1-F)+rc*F;
 V hv=nz(md+v);float sp=powf(max(dot(n,hv),0.f),260)*3.2f+powf(max(dot(n,hv),0.f),40)*.16f;c=c+mc*sp;c=c+lights(p,n,v,1.5f,150,.02f);
 // foam
 float f=wrap(OF,512,p.x/OL,p.z/OL)*s*s;float fn=wrap(NZ,1024,p.x/11,p.z/11)*.5f+wrap(NZ,1024,p.x/3.1f,p.z/3.1f)*.5f;float fq=wrap(NZ,1024,p.x/1.15f+.2f,p.z/1.15f)*cl(1.3f-t/60);float fm=ss(.30f,1.15f,f*1.45f+(fn*.45f+fq*.38f)*cl(f*4));float tb=grid(TB,p.x,p.z);fm*=1-ss(300,800,t);float shr=ss(-2.4f,.2f,tb+fn*.5f+p.y*.35f)*(.25f+.75f*s)*cl(.45f+.4f*sinf(G->time*1.7f+p.x*.13f+p.z*.17f)+.3f);fm=max(fm,shr*.85f*cl(.55f+fn*.6f));
 V fc=V(.17f,.205f,.225f)*(1+1.8f*G->day)+mc*.62f*max(n.y*.5f+dot(n,md)*.8f,.1f)+V(.85f,.95f,1.1f)*G->flash*.32f+lights(p,n,v,0,1,1.2f)*.6f;c=mix(c,fc,cl(fm)*.82f);return c;}
extern "C"{
void setmaps(const float*tb,const float*sh,const float*vg,const float*nzz,const float*cn){TB=tb;SH=sh;VG=vg;NZ=nzz;CN=cn;}
void setocean(const float*h,const float*f,float L){OH=h;OF=f;OL=L;}
void settext(int i,const float*a,int w,int h){TT[i]=a;TW[i]=w;THh[i]=h;}
float seah(float x,float z,float amp){g_amp=amp;return sea(x,z,0);}
void render(const P*p,float*rgb,float*dep){G=p;g_amp=p->amp;V o(p->cam[0],p->cam[1],p->cam[2]);const float*R=p->R;
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<p->H;y++)for(int x=0;x<p->W;x++){float u=(x+.5f-p->W*.5f)/p->foc,v=(p->H*.5f-y-.5f)/p->foc;V d=nz(V(R[0],R[1],R[2])*u+V(R[3],R[4],R[5])*v+V(R[6],R[7],R[8]));
  Hit h=march(o,d,.4f,1500,190,.55f);V a;V c;float t=h.k?h.t:1e9;V sk=sky(d,false);{float hz=expf(-max(d.y,0.f)*26);sk=mix(sk,fogc(d),hz*.85f);}if(h.k)c=shade(o,d,h,a);else c=sk;float tt=t;V tc;if(text(o,d,tt,tc)){c=tc;t=tt;}
  if(t<1e8){V fc=fogc(d);float f=1-expf(-t*p->fog);c=mix(c,fc,f);}
  float*q=rgb+(y*p->W+x)*3;q[0]=c.x;q[1]=c.y;q[2]=c.z;dep[y*p->W+x]=t;}}
// triangles: 9 pos + 3 col + emis + mode(0 solid,1 add)
void tris(const P*p,const float*T,int n,float*rgb,float*dep){G=p;V o(p->cam[0],p->cam[1],p->cam[2]);const float*R=p->R;V X(R[0],R[1],R[2]),Y(R[3],R[4],R[5]),Z(R[6],R[7],R[8]);V md(p->moon[0],p->moon[1],p->moon[2]),mc(p->mcol[0],p->mcol[1],p->mcol[2]);
 for(int i=0;i<n;i++){const float*t=T+i*14;V w[3];float sx[3],sy[3],iz[3];bool ok=true;for(int k=0;k<3;k++){w[k]=V(t[k*3],t[k*3+1],t[k*3+2]);V c=w[k]-o;float z=dot(c,Z);if(z<.3f){ok=false;break;}sx[k]=p->W*.5f+dot(c,X)/z*p->foc;sy[k]=p->H*.5f-dot(c,Y)/z*p->foc;iz[k]=1/z;}if(!ok)continue;
  V N=nz(cr(w[1]-w[0],w[2]-w[0]));V m=(w[0]+w[1]+w[2])*(1/3.f);V v=nz(o-m);if(dot(N,v)<0)N=N*-1;V a(t[9],t[10],t[11]);V c;if(t[12]<-.5f&&t[12]>-1.5f)N=nz(V(N.x,0,N.z)+V(v.x,0,v.z)*1.2f);if(t[12]>0)c=a*t[12];else{c=a*(mc*(max(dot(N,md),0.f)*(t[12]<-.5f&&t[12]>-1.5f?.75f:2.2f))+V(.07f,.10f,.13f)*((1.1f+.5f*N.y)*(1+4.2f*p->day))+V(.8f,.95f,1.1f)*(p->flash*.8f))+a*lights(m+N*.1f,N,v,0,1,t[12]<-1.5f?.22f:t[12]<-.5f?.05f:1.f);}
  int x0=max(0,(int)floorf(min({sx[0],sx[1],sx[2]}))),x1=min(p->W-1,(int)ceilf(max({sx[0],sx[1],sx[2]}))),y0=max(0,(int)floorf(min({sy[0],sy[1],sy[2]}))),y1=min(p->H-1,(int)ceilf(max({sy[0],sy[1],sy[2]})));float A=(sx[1]-sx[0])*(sy[2]-sy[0])-(sx[2]-sx[0])*(sy[1]-sy[0]);if(fabsf(A)<1e-6f)continue;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f;float b1=((px-sx[0])*(sy[2]-sy[0])-(sx[2]-sx[0])*(py-sy[0]))/A,b2=((sx[1]-sx[0])*(py-sy[0])-(px-sx[0])*(sy[1]-sy[0]))/A,b0=1-b1-b2;if(b0<0||b1<0||b2<0)continue;float z=1/(b0*iz[0]+b1*iz[1]+b2*iz[2]);float u=(px-p->W*.5f)/p->foc,vv=(p->H*.5f-py)/p->foc;float tt=z*sqrtf(1+u*u+vv*vv);int q=y*p->W+x;if(tt>dep[q]+(t[13]>0?.6f:.0f))continue;if(t[13]>0){float g=t[13]==2?1:1;rgb[q*3]+=c.x*g;rgb[q*3+1]+=c.y*g;rgb[q*3+2]+=c.z*g;}else{float f=1-expf(-tt*p->fog);V fc=fogc(m-o);V k=mix(c,fc,f);rgb[q*3]=k.x;rgb[q*3+1]=k.y;rgb[q*3+2]=k.z;dep[q]=tt;}}}}
// soft particles: x y z r(world) alpha bright
void parts(const P*p,const float*S,int n,float*rgb,const float*dep){V o(p->cam[0],p->cam[1],p->cam[2]);const float*R=p->R;V X(R[0],R[1],R[2]),Y(R[3],R[4],R[5]),Z(R[6],R[7],R[8]);
 for(int i=0;i<n;i++){const float*s=S+i*6;V c=V(s[0],s[1],s[2])-o;float z=dot(c,Z);if(z<2)continue;float sx=p->W*.5f+dot(c,X)/z*p->foc,sy=p->H*.5f-dot(c,Y)/z*p->foc,r=max(s[3]/z*p->foc,.7f);if(r>140||sx<-r||sy<-r||sx>p->W+r||sy>p->H+r)continue;float tt=sqrtf(dot(c,c));float al=s[4]*expf(-tt*p->fog)*min(1.f,s[3]/z*p->foc/.7f);V col=(V(.30f,.36f,.40f)*(1+.8f*p->day)+V(p->mcol[0],p->mcol[1],p->mcol[2])*.55f+V(.85f,.95f,1.1f)*p->flash*.9f)*s[5];
  for(int y=max(0,(int)(sy-r));y<=min(p->H-1,(int)(sy+r));y++)for(int x=max(0,(int)(sx-r));x<=min(p->W-1,(int)(sx+r));x++){float dx=(x+.5f-sx)/r,dy=(y+.5f-sy)/r,d2=dx*dx+dy*dy;if(d2>1)continue;int q=y*p->W+x;if(tt>dep[q]+s[3])continue;float g=wrap(NZ,1024,(dx+i*.37f)*.021f*9,(dy+i*.61f)*.021f*9);float a=al*(1-d2)*(1-d2)*cl(.75f+g*1.1f,.05f,1.6f);a=min(a,.95f);rgb[q*3]+=(col.x-rgb[q*3])*a;rgb[q*3+1]+=(col.y-rgb[q*3+1])*a;rgb[q*3+2]+=(col.z-rgb[q*3+2])*a;}}}
}
