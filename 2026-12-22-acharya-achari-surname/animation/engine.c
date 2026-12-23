// Carved-stone engine: shapes write a height map, then one low light, real cast shadows and hollows make the relief.
// build: gcc -O3 -march=native -ffast-math -shared -fPIC -o engine.so engine.c -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NP 40
static inline float cl(float v,float a,float b){return v<a?a:v>b?b:v;}
static float *H,*C[3],*G,*S,*A1,*A2,*T,*RG; static int cw=0,ch=0;
static void alloc_(int W,int Ht){ if(W==cw&&Ht==ch) return; cw=W;ch=Ht; size_t n=(size_t)W*Ht; H=realloc(H,n*4);for(int i=0;i<3;i++)C[i]=realloc(C[i],n*4);G=realloc(G,n*4);S=realloc(S,n*4);A1=realloc(A1,n*4);A2=realloc(A2,n*4);T=realloc(T,n*4);RG=realloc(RG,n*4);}
// prim: 0 type(0 ellipsoid 1 capsule 2 polygon 3 polyline 4 sprite) 1 mode(0 max 1 add 2 sub 3 over 4 paint) 2 k 3 prof(0 round 1 linear 2 smooth) 4-6 rgb 7 colour amount 8 gloss
// 9.. shape: ell cx cy a b cos sin z h | cap x1 y1 r1 x2 y2 r2 z1 z2 flat | poly z h bevel i0 n | line z h w i0 n | sprite cx cy scale cos sin z h bevel off w hgt
// 28 groove type 29 amp 30 freq 31 gx 32 gy 33 cos 34 sin 35 curve
static void row_combine(const float*p,int W,int y,int x0,int x1,float*hp,float*m,const float*base){
  int mode=p[1]; float k=p[2],ca=p[7]; size_t o=(size_t)y*W; float *h=H+o,*r=C[0]+o,*g=C[1]+o,*b=C[2]+o,*gl=G+o;
  if(p[28]>0){ int gt=p[28]; float am=p[29],f=p[30],gx=p[31],gy=p[32],c=p[33],s=p[34],cv=p[35];
    for(int x=x0;x<x1;x++){ float dx=x-gx,dy=y-gy,ph; if(gt==1){float u=dx*c+dy*s,v=-dx*s+dy*c; ph=f*(u+cv*v*v);} else if(gt==2) ph=f*atan2f(dy,dx); else ph=f*sqrtf(dx*dx+dy*dy);
      float q=fabsf(sinf(ph)); hp[x]-=am*(1-q)*(1-q); } }
  float cr=base[0]+(p[4]-base[0])*ca,cg=base[1]+(p[5]-base[1])*ca,cb=base[2]+(p[6]-base[2])*ca,gs=p[8],rg=p[36]; float*ro=RG+o;
  if(mode==0){ if(k<=.01f) for(int x=x0;x<x1;x++){ int t=m[x]>0&&hp[x]>h[x]; h[x]=t?hp[x]:h[x]; r[x]=t?cr:r[x]; g[x]=t?cg:g[x]; b[x]=t?cb:b[x]; gl[x]=t?gs:gl[x]; ro[x]=t?rg:ro[x]; }
    else for(int x=x0;x<x1;x++){ float w=cl(.5f+.5f*(hp[x]-h[x])/k,0,1); w=m[x]>0?w:0; h[x]=h[x]+(hp[x]-h[x])*w+(m[x]>0?k*w*(1-w):0); r[x]+=(cr-r[x])*w; g[x]+=(cg-g[x])*w; b[x]+=(cb-b[x])*w; gl[x]+=(gs-gl[x])*w; ro[x]+=(rg-ro[x])*w; } }
  else if(mode==3) for(int x=x0;x<x1;x++){ float w=cl(m[x],0,1); h[x]+=(hp[x]-h[x])*w; r[x]+=(cr-r[x])*w; g[x]+=(cg-g[x])*w; b[x]+=(cb-b[x])*w; gl[x]+=(gs-gl[x])*w; ro[x]+=(rg-ro[x])*w; }
  else { float sg=mode==1?1:mode==2?-1:0; for(int x=x0;x<x1;x++){ float w=cl(m[x],0,1),q=w*ca; h[x]+=sg*(m[x]>0?hp[x]:0); r[x]+=(p[4]-r[x])*q; g[x]+=(p[5]-g[x])*q; b[x]+=(p[6]-b[x])*q; gl[x]+=(gs-gl[x])*q; if(p[36]<ro[x]) ro[x]+=(p[36]-ro[x])*q; } }
}
static inline float prof(int pf,float t){ t=cl(t,0,1); return pf==0?sqrtf(1-(1-t)*(1-t)):pf==1?t:t*t*(3-2*t); }
static void draw(const float*p,const float*pts,const float*atlas,int W,int Ht,const float*base){
  int ty=p[0],pf=p[3]; const float*q=p+9; float hp[W],m[W],d2[W]; float in[W];
  if(ty==0){ float a=q[2],b=q[3],c=q[4],s=q[5]; float ex=sqrtf(a*a*c*c+b*b*s*s),ey=sqrtf(a*a*s*s+b*b*c*c); int x0=cl(q[0]-ex-1,0,W),x1=cl(q[0]+ex+2,0,W),y0=cl(q[1]-ey-1,0,Ht),y1=cl(q[1]+ey+2,0,Ht); float mn=a<b?a:b;
    for(int y=y0;y<y1;y++){ for(int x=x0;x<x1;x++){ float dx=x-q[0],dy=y-q[1],u=(dx*c+dy*s)/a,v=(-dx*s+dy*c)/b,r2=u*u+v*v,t=1-r2; float pr=pf==0?sqrtf(t>0?t:0):pf==1?1-sqrtf(r2):t*t; m[x]=t>0?cl((1-sqrtf(r2))*mn+.3f,.01f,1):0; hp[x]=q[6]+q[7]*(t>0?pr:0);} row_combine(p,W,y,x0,x1,hp,m,base);} }
  else if(ty==1){ float R=q[2]>q[5]?q[2]:q[5]; int x0=cl(fminf(q[0],q[3])-R-1,0,W),x1=cl(fmaxf(q[0],q[3])+R+2,0,W),y0=cl(fminf(q[1],q[4])-R-1,0,Ht),y1=cl(fmaxf(q[1],q[4])+R+2,0,Ht); float dx=q[3]-q[0],dy=q[4]-q[1],L=dx*dx+dy*dy+1e-6f;
    for(int y=y0;y<y1;y++){ for(int x=x0;x<x1;x++){ float px=x-q[0],py=y-q[1],t=cl((px*dx+py*dy)/L,0,1),ux=px-t*dx,uy=py-t*dy,r=q[2]+t*(q[5]-q[2]),d=sqrtf(ux*ux+uy*uy),e=1-d*d/(r*r); m[x]=e>0?cl(r-d+.3f,.01f,1):0; hp[x]=q[6]+t*(q[7]-q[6])+(e>0?r*q[8]*sqrtf(e):0);} row_combine(p,W,y,x0,x1,hp,m,base);} }
  else if(ty==2||ty==3){ int n=q[4]; const float*P=pts+2*(int)q[3]; float w=ty==3?q[2]:0; float X0=1e9,X1=-1e9,Y0=1e9,Y1=-1e9; for(int i=0;i<n;i++){X0=fminf(X0,P[2*i]);X1=fmaxf(X1,P[2*i]);Y0=fminf(Y0,P[2*i+1]);Y1=fmaxf(Y1,P[2*i+1]);}
    int x0=cl(X0-w-1,0,W),x1=cl(X1+w+2,0,W),y0=cl(Y0-w-1,0,Ht),y1=cl(Y1+w+2,0,Ht); if(x1<=x0) return; int ne=ty==2?n:n-1;
    for(int y=y0;y<y1;y++){ for(int x=x0;x<x1;x++){d2[x]=1e12f;in[x]=-1;}
      for(int i=0;i<ne;i++){ int j=(i+1)%n; float ax=P[2*i],ay=P[2*i+1],ex=P[2*j]-ax,ey=P[2*j+1]-ay,L=1/(ex*ex+ey*ey+1e-6f),py=y-ay; 
        if(ty==3){ float lo=fminf(ay,ay+ey),hi=fmaxf(ay,ay+ey); if(y<lo-w-1||y>hi+w+1) continue; }
        for(int x=x0;x<x1;x++){ float px=x-ax,t=(px*ex+py*ey)*L; t=t<0?0:t>1?1:t; float ux=px-t*ex,uy=py-t*ey,d=ux*ux+uy*uy; d2[x]=d<d2[x]?d:d2[x]; }
        if(ty==2){ float by=ay+ey; if((ay>y)!=(by>y)){ float xi=ax+ex*(y-ay)/ey; for(int x=x0;x<x1;x++) in[x]=x<xi?-in[x]:in[x]; } } }
      for(int x=x0;x<x1;x++){ float d=sqrtf(d2[x]); if(ty==2){ m[x]=in[x]>0?cl(d+.5f,.01f,1):0; hp[x]=q[0]+q[1]*prof(pf,d/q[2]); } else { float e=1-d/w; m[x]=e>0?cl(w-d+.2f,.01f,1):0; hp[x]=q[0]+q[1]*prof(pf,e); } }
      row_combine(p,W,y,x0,x1,hp,m,base);} }
  else if(ty==4){ float s=q[2],c=q[3],sn=q[4]; int w=q[9],h=q[10]; const float*a=atlas+(size_t)((double)q[8]*1024.0); float ex=(w*fabsf(c)+h*fabsf(sn))*s/2,ey=(w*fabsf(sn)+h*fabsf(c))*s/2; int x0=cl(q[0]-ex-1,0,W),x1=cl(q[0]+ex+2,0,W),y0=cl(q[1]-ey-1,0,Ht),y1=cl(q[1]+ey+2,0,Ht);
    for(int y=y0;y<y1;y++){ for(int x=x0;x<x1;x++){ float dx=x-q[0],dy=y-q[1],u=(dx*c+dy*sn)/s+w*.5f,v=(-dx*sn+dy*c)/s+h*.5f; float D=0; if(u>=0&&v>=0&&u<w-1&&v<h-1){ int iu=u,iv=v; float fu=u-iu,fv=v-iv; const float*e=a+(size_t)iv*w+iu; D=(e[0]*(1-fu)+e[1]*fu)*(1-fv)+(e[w]*(1-fu)+e[w+1]*fu)*fv; } m[x]=D>0?cl(D*s,.01f,1):0; hp[x]=q[5]+q[6]*prof(pf,D/q[7]); } row_combine(p,W,y,x0,x1,hp,m,base);} }
}
static void boxblur(const float*in,float*out,float*tmp,int w,int h,int r){ float iv=1.f/(2*r+1); for(int y=0;y<h;y++){ const float*a=in+y*w; float*b=tmp+y*w; float s=a[0]*(r+1); for(int i=1;i<=r;i++) s+=a[i<w?i:w-1]; for(int x=0;x<w;x++){ b[x]=s*iv; s+=a[x+r+1<w?x+r+1:w-1]-a[x-r>0?x-r:0]; } }
  float*s=calloc(w,4); for(int i=-r;i<=r;i++){ int y=i<0?0:i>=h?h-1:i; for(int x=0;x<w;x++) s[x]+=tmp[y*w+x]; } for(int y=0;y<h;y++){ const float*a=tmp+(y+r+1<h?y+r+1:h-1)*w,*c=tmp+(y-r>0?y-r:0)*w; float*b=out+y*w; for(int x=0;x<w;x++){ b[x]=s[x]*iv; s[x]+=a[x]-c[x]; } } free(s); }
// blurred heights at 1/4 size
static void occl(float*out,int W,int Ht,int r){ int w=(W+3)/4,h=(Ht+3)/4; float*a=malloc(w*h*4),*b=malloc(w*h*4),*c=malloc(w*h*4); for(int y=0;y<h;y++)for(int x=0;x<w;x++){ int X=x*4+1<W?x*4+1:W-1,Y=y*4+1<Ht?y*4+1:Ht-1; int X2=X+2<W?X+2:X,Y2=Y+2<Ht?Y+2:Y; a[y*w+x]=.25f*(H[(size_t)Y*W+X]+H[(size_t)Y2*W+X]+H[(size_t)Y*W+X2]+H[(size_t)Y2*W+X2]); }
  int q=r/4; if(q<1)q=1; boxblur(a,b,c,w,h,q); boxblur(b,a,c,w,h,q);
  for(int y=0;y<Ht;y++){ float v=(y-1.5f)/4; v=cl(v,0,h-1.001f); int iv=v; float fv=v-iv; float*o=out+(size_t)y*W; const float*e=a+iv*w,*e2=iv+1<h?e+w:e; for(int x=0;x<W;x++){ float u=cl((x-1.5f)/4,0,w-1.001f); int iu=u; float fu=u-iu; int j=iu+1<w?iu+1:iu; o[x]=(e[iu]*(1-fu)+e[j]*fu)*(1-fv)+(e2[iu]*(1-fu)+e2[j]*fu)*fv; } } free(a);free(b);free(c); }
// g: 0-2 base rgb 3 texScale 4 tx 5 ty 6 texAmp 7-9 light dir(to light) 10-12 key rgb 13-15 ambient rgb 16 soft 17 ao1 18 ao2 19 npoint 20 vign 21 S 22 reveal type(0 none 1 radial 2 linear) 23 rx 24 ry 25 progress px 26 width 27 noise 28 flat height 29 albedo variation 30 exposure 31 shadow strength 32 rough amp ; 40+8i point x y z r,g,b,range,_
void render(int W,int Ht,const float*prims,int n,const float*pts,const float*atlas,const float*texH,const float*texA,int TS,const float*g,uint8_t*out){
  alloc_(W,Ht); size_t N=(size_t)W*Ht; float SS=g[21];
  for(size_t i=0;i<N;i++){H[i]=0;C[0][i]=g[0];C[1][i]=g[1];C[2][i]=g[2];G[i]=0;RG[i]=1;}
  for(int i=0;i<n;i++) draw(prims+i*NP,pts,atlas,W,Ht,g);
  float ts=g[3]; int rt=g[22]; int msk=TS-1;
  for(int y=0;y<Ht;y++){ float*h=H+(size_t)y*W; float v=y*ts+g[5]; int iv=(int)floorf(v); float fv=v-iv; const float*a=texH+(size_t)(iv&msk)*TS,*b=texH+(size_t)((iv+1)&msk)*TS; float amp=g[6];
    const float*n1=texA+(size_t)((iv>>1)&msk)*TS;
    for(int x=0;x<W;x++){ float u=x*ts+g[4]; int iu=(int)floorf(u); float fu=u-iu; int i0=iu&msk,i1=(iu+1)&msk; float th=(a[i0]*(1-fu)+a[i1]*fu)*(1-fv)+(b[i0]*(1-fu)+b[i1]*fu)*fv;
      T[(size_t)y*W+x]=0;
      if(rt){ float d=rt==1?sqrtf((x-g[23])*(x-g[23])+(y-g[24])*(y-g[24])):(x-W*.5f)*g[23]+(y-Ht*.5f)*g[24]; float r=cl((g[25]-d+(n1[(iu>>1)&msk]-.5f)*g[27])/g[26],0,1); r=r*r*(3-2*r); h[x]=g[28]+(h[x]-g[28])*r; for(int c=0;c<3;c++){ float*q=C[c]+(size_t)y*W+x; *q=g[c]+(*q-g[c])*r; } G[(size_t)y*W+x]*=r; h[x]+=th*g[32]*(1-r)*amp; T[(size_t)y*W+x]=4*r*(1-r); }
      h[x]+=th*amp*RG[(size_t)y*W+x]; } }
  // cast shadows: sweep the highest shadow line away from the light
  float lx=g[7],ly=g[8],lz=g[9]; int dir=ly<0?1:-1; float dx=lx/fabsf(ly); float drop=sqrtf(1+dx*dx)*lz/sqrtf(lx*lx+ly*ly); 
  for(int k=0;k<Ht;k++){ int y=dir>0?k:Ht-1-k; float*s=S+(size_t)y*W,*h=H+(size_t)y*W; if(k==0){memcpy(s,h,W*4);continue;} const float*sp=S+(size_t)(y-dir)*W; int id=(int)floorf(dx); float f=dx-id; for(int x=0;x<W;x++){ int a=x+id,b=a+1; a=a<0?0:a>=W?W-1:a; b=b<0?0:b>=W?W-1:b; float v=sp[a]*(1-f)+sp[b]*f-drop; s[x]=v>h[x]?v:h[x]; } }
  float sf=1/(g[16]*SS); for(size_t i=0;i<N;i++) S[i]=1-cl((S[i]-H[i])*sf,0,1); boxblur(S,A1,A2,W,Ht,(int)(1.5f*SS)); memcpy(S,A1,N*4);
  occl(A1,W,Ht,(int)(10*SS)); occl(A2,W,Ht,(int)(46*SS));
  int npt=g[19]; float ex=g[30]; float a1=g[17]/(10*SS),a2=g[18]/(46*SS);
  for(int y=0;y<Ht;y++){ int yu=y?y-1:0,yd=y<Ht-1?y+1:y; const float*hu=H+(size_t)yu*W,*hd=H+(size_t)yd*W,*h=H+(size_t)y*W; size_t o=(size_t)y*W; float v=y*ts+g[5]; int iv=((int)floorf(v))&msk; const float*ta=texA+(size_t)iv*TS; uint8_t*q=out+o*3; float vy=(y-Ht*.5f)/(Ht*.5f);
    for(int x=0;x<W;x++){ int xl=x?x-1:0,xr=x<W-1?x+1:x; float gx=(h[xr]-h[xl])*.5f,gy=(hd[x]-hu[x])*.5f; float il=1/sqrtf(gx*gx+gy*gy+1); float nx=-gx*il,ny=-gy*il,nz=il;
      float ndl=nx*lx+ny*ly+nz*lz; ndl=ndl>0?ndl:0; float sh=1-(1-S[o+x])*g[31]; float o1=(A1[o+x]-h[x])*a1,o2=(A2[o+x]-h[x])*a2; float ao=1/(1+(o1>0?o1:0)*1.5f+(o2>0?o2:0)*1.5f); float hi=1+.16f*cl(-o1,0,1);
      float k=ndl*sh*(.45f+.55f*ao); float am=ao*(.62f+.38f*nz-.12f*ny); float L0=g[10]*k+g[13]*am,L1=g[11]*k+g[14]*am,L2=g[12]*k+g[15]*am;
      float gl=G[o+x],sp=0; float hz=lz+1,hx=lx,hy=ly; float hl=1/sqrtf(hx*hx+hy*hy+hz*hz); float ndh=(nx*hx+ny*hy+nz*hz)*hl; ndh=ndh>0?ndh:0; float n2=ndh*ndh; n2*=n2;n2*=n2;n2*=n2; sp=n2*n2*sh;
      for(int i=0;i<npt;i++){ const float*P=g+40+8*i; float px=P[0]-x,py=P[1]-y,pz=P[2]-h[x]; float D2=px*px+py*py+pz*pz,id=1/sqrtf(D2); float nd=(nx*px+ny*py+nz*pz)*id; nd=nd*.85f+.15f; nd=nd>0?nd:0; float at=1/(1+D2/(P[6]*P[6])); at*=at; nd*=at*ao; L0+=P[3]*nd;L1+=P[4]*nd;L2+=P[5]*nd; }
      float ux=(x-W*.5f)/(W*.5f); float vg=1-g[20]*cl(ux*ux*.35f+vy*vy*.55f,0,1); vg*=ex*hi; float al=1+(ta[(int)floorf(x*ts+g[4])&msk]-.5f)*g[29]; float tr=1+T[o+x]*.25f;
      float r=(C[0][o+x]*al*L0*tr+gl*sp*g[10]*.9f)*vg,gg=(C[1][o+x]*al*L1*tr+gl*sp*g[11]*.85f)*vg,b=(C[2][o+x]*al*L2*tr+gl*sp*g[12]*.6f)*vg;
      #define TM(c) (uint8_t)(255*powf(cl((c)*(1+(c)*.10f)/(1+(c)*.35f)*1.12f,0,1),.4545f)+.5f)
      q[3*x]=TM(r);q[3*x+1]=TM(gg);q[3*x+2]=TM(b); } }
}
