#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define W 900
#define H 1150
static float a[H][W],b[H][W],c[H][W],mk[H][W],sp[H][W];static unsigned char ld[H][W],out[H*W];
int main(int ac,char**av){int N=atoi(av[1]);float A=atof(av[2]);FILE*f=fopen("land2.bin","rb");fread(ld,1,H*W,f);fclose(f);f=fopen("abs.bin","rb");fread(mk,4,H*W,f);fclose(f);
 const float cs=24,dt=1.f/90;float r=cs*dt;r*=r;const int K=5;float th[]={.30,.36,.25,.40,.22},lam[]={32,26,41,19,52},am[]={1,.5,.5,.22,.3},ph[]={0,1.3,2.9,4.1,.7},kx[5],ky[5],w[5];
 for(int i=0;i<K;i++){float k=6.28318f/lam[i];kx[i]=k*cosf(th[i]);ky[i]=k*sinf(th[i]);w[i]=k*cs;}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int d=x<y?x:y;if(H-1-y<d)d=H-1-y;sp[y][x]=d<40?.35f*(1-d/40.f)*(1-d/40.f):0;}
 int pre=60*90,T=pre+N*3;
 for(int n=0;n<T;n++){float t=n*dt;float g=1+.35f*sinf(t*.55f);
  for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){float l=b[y][x-1]+b[y][x+1]+b[y-1][x]+b[y+1][x]-4*b[y][x];c[y][x]=(2*b[y][x]-a[y][x]+r*l);c[y][x]-=mk[y][x]*(b[y][x]*.5f+(b[y][x]-a[y][x]));}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(sp[y][x]>0){float h=0;for(int i=0;i<K;i++)h+=am[i]*sinf(kx[i]*x+ky[i]*y-w[i]*t+ph[i]);c[y][x]+=sp[y][x]*(g*h-c[y][x]);if(!x||!y||y==H-1)c[y][x]=g*h;}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){a[y][x]=b[y][x];b[y][x]=c[y][x];}
  if(n>=pre&&(n-pre)%3==0){for(int y=0;y<H;y++)for(int x=0;x<W;x++){float v=128+b[y][x]*A*34;out[y*W+x]=v<0?0:v>255?255:v;}fwrite(out,1,H*W,stdout);}}
}
