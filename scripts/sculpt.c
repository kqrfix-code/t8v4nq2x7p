// A body is modelled from tapered elliptical limbs, then ONE hard light is thrown on it. What the light touches becomes a shape; the rest is not drawn.
#include <math.h>
#include <stdlib.h>
#define API __attribute__((visibility("default")))
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V r={x,y,z};return r;}
static inline V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sb(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);} static inline V ml(V a,float k){return v(a.x*k,a.y*k,a.z*k);}
static inline float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);} static inline V nz(V a){return ml(a,1.f/sqrtf(dt(a,a)+1e-12f));}
static inline float cl(float a,float l,float h){return a<l?l:a>h?h:a;}
static float hs(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u; n=(n^(n>>13))*1274126177u; return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z); float a=p.x-x,b=p.y-y,c=p.z-z; a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c); float r=0; for(int i=0;i<8;i++){int X=i&1,Y=i>>1&1,Z=i>>2; r+=hs(x+X,y+Y,z+Z)*(X?a:1-a)*(Y?b:1-b)*(Z?c:1-c);} return r*2-1;}
// prim: 0-2 a,3-5 b,6 r1,7 r2,8-10 side,11 flat,12 blend,13 mat,14 type(0 limb,1 ring,2 slab),15 op(+1 add,-1 cut),16 cap(flat ends),17 fold depth,18 fold count,19 fold slant
#define NP 20
#define NM 8
typedef struct{V a,b,s,w,d;float L,r1,r2,fl,k,fa,ff,fs;int m,ty,op,cap;}P;
static float prim(const P*q,V p,int fine){
  V r=sb(p,q->a); float pd=dt(r,q->d),ps=dt(r,q->s),pw=dt(r,q->w)/q->fl,d;
  if(q->ty==1){float R=sqrtf(ps*ps+pw*pw)-q->r1; return (sqrtf(R*R+pd*pd)-q->r2)*fminf(1,q->fl);}
  if(q->ty==2){float x=fabsf(ps)-q->r1,y=fabsf(pw)-q->r1,z=fabsf(pd-q->L/2)-q->L/2; float X=fmaxf(x,0),Y=fmaxf(y,0),Z=fmaxf(z,0); return (sqrtf(X*X+Y*Y+Z*Z)+fminf(fmaxf(x,fmaxf(y,z)),0)-q->r2)*fminf(1,q->fl);}
  float t=q->L>1e-5f?cl(pd/q->L,0,1):0,h=pd-t*q->L; d=sqrtf(ps*ps+pw*pw+h*h)-(q->r1+(q->r2-q->r1)*t); d*=fminf(1,q->fl);
  if(q->cap){float e=fmaxf(-pd,pd-q->L); d=fmaxf(d,e);}
  if(q->fa>0&&fine&&d<q->fa*3){ // cloth: creases that run round the limb, slanted, broken, deeper near the joint
    float an=atan2f(pw,ps); V u=v(pd/q->L*q->ff+q->fs*sinf(an+.6f)+q->a.x*7,1.1f*cosf(an)+q->b.y*5,1.1f*sinf(an)); float n=ns(u)+.45f*ns(ml(u,2.1f)); n=1-fabsf(n)*2.2f; float j=.45f+.55f*fabsf(2*t-1); d-=q->fa*n*j;
  } return d;}
static float map(const P*q,int n,V p,int*mat,int fine){
  float D[NM]; for(int i=0;i<NM;i++)D[i]=1e3f;
  for(int i=0;i<n;i++){float d=prim(q+i,p,fine),*o=D+q[i].m,k=q[i].k; if(q[i].op>0){float h=k>0?fmaxf(k-fabsf(d-*o),0)/k:0; *o=fminf(d,*o)-h*h*k*.25f;} else {d=-d; float h=k>0?fmaxf(k-fabsf(d-*o),0)/k:0; *o=fmaxf(d,*o)+h*h*k*.25f;}}
  float b=1e3f; int m=0; for(int i=0;i<NM;i++) if(D[i]<b){b=D[i];m=i;} if(mat)*mat=m; return b;}
API void sculpt(const float*F,int n,int W,int H,float x0,float y1,float px,const float*C,const float*Lp,int nl,unsigned char*M,float*N,float*Z,float*S){ // C: right,up,back axes. Lp: per light x y z (position if w=1, direction if 0)
  P*q=malloc(sizeof(P)*n); for(int i=0;i<n;i++){const float*f=F+i*NP;P*o=q+i;o->a=v(f[0],f[1],f[2]);o->b=v(f[3],f[4],f[5]);V d=sb(o->b,o->a);o->L=sqrtf(dt(d,d));o->d=o->L>1e-5f?ml(d,1/o->L):v(0,1,0);V s=v(f[8],f[9],f[10]);s=nz(sb(s,ml(o->d,dt(s,o->d))));o->s=s;o->w=cr(o->d,s);o->r1=f[6];o->r2=f[7];o->fl=f[11];o->k=f[12];o->m=f[13];o->ty=f[14];o->op=f[15];o->cap=f[16];o->fa=f[17];o->ff=f[18];o->fs=f[19];}
  V R=v(C[0],C[1],C[2]),U=v(C[3],C[4],C[5]),B=v(C[6],C[7],C[8]);
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=y*W+x; float a=x0+(x+.5f)*px,b=y1-(y+.5f)*px; V o=ad(ad(ml(R,a),ml(U,b)),ml(B,8)); float t=0; int m=255,h=0; M[i]=255;Z[i]=-99;
    for(int s=0;s<220;s++){V p=sb(o,ml(B,t)); float d=map(q,n,p,&m,1); if(d<px*.4f){h=1;break;} t+=d*.7f; if(t>16)break;}
    if(!h)continue; V p=sb(o,ml(B,t)); float e=px*1.6f; V g=nz(v(map(q,n,ad(p,v(e,0,0)),0,1)-map(q,n,sb(p,v(e,0,0)),0,1),map(q,n,ad(p,v(0,e,0)),0,1)-map(q,n,sb(p,v(0,e,0)),0,1),map(q,n,ad(p,v(0,0,e)),0,1)-map(q,n,sb(p,v(0,0,e)),0,1)));
    M[i]=m;Z[i]=8-t;N[i*3]=dt(g,R);N[i*3+1]=dt(g,U);N[i*3+2]=dt(g,B);
    for(int l=0;l<nl;l++){const float*Q=Lp+4*l; V L=v(Q[0],Q[1],Q[2]); float far=30; if(Q[3]>.5f){L=sb(L,p);far=sqrtf(dt(L,L));} L=nz(L); float nd=dt(g,L),sh=1; if(nd>0){V s0=ad(p,ml(g,px*4)); float tt=px*4; for(int s=0;s<90;s++){float d=map(q,n,ad(s0,ml(L,tt)),0,0); if(d<px*.3f){sh=0;break;} tt+=fmaxf(d*.8f,px); if(tt>far||tt>14)break;}} S[i*nl+l]=nd*sh+(nd<0?0:0);}
  } free(q);}
