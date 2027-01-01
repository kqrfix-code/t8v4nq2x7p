// CPU film renderer: 4x MSAA visibility buffer, per-vertex baked GI, SH-lit moving objects,
// planar reflection, depth of field, bloom, 2D overlays + the GI baker itself.
#include <sys/mman.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include <immintrin.h>
#include <omp.h>
#define EX __attribute__((visibility("default")))
#define AI static inline __attribute__((always_inline))
AI float clampf(float x,float a,float b){return x<a?a:(x>b?b:x);}
AI float minf(float a,float b){return a<b?a:b;}
AI float maxf(float a,float b){return a>b?a:b;}
static void* al(size_t n){void*p; if(posix_memalign(&p,64,n+256))exit(9); memset(p,0,n+256); return p;}
#define FA(n) ((float*)al((size_t)(n)*4))
#define IA(n) ((int*)al((size_t)(n)*4))

/* ---------------- arena ---------------- */
#define NG 4
static int MAXV,MAXT,W0,H0;
static float *vPX,*vPY,*vPZ,*vNX,*vNY,*vNZ,*vU,*vV,*vCR,*vCG,*vCB,*vIR,*vIG,*vIB,*cX,*cY,*cW;
static float *gI[NG][3];
static int *tV,*tM,*tDr;
static int sV=0,sT=0,nV=0,nT=0;            // static end, current end
typedef struct{int v0,nv,t0,nt,G;}Slot; static Slot slot[256]; static int nslot=0;

typedef struct{int w,h,sw; float*dep; int*id; float*r,*g,*b,*z;}Target;
static Target TG,TR; static float *rfR,*rfG,*rfB;

typedef struct __attribute__((aligned(64))){float a0,b0,c0,a1,b1,c1,a2,b2,c2; int v0,v1,v2,mat,dr,p0,p1;}Tri;
static Tri*TS; static short*BB; static int nTS=0;

/* materials */
#define NM 4096
static float mTR[NM],mTGc[NM],mTB[NM],mER[NM],mEG[NM],mEB[NM],mF0[NM],mMetal[NM],mLit[NM],mMir[NM],mAl[NM],mAdd[NM],mSpec[NM];
static int mTex[NM],mRgh[NM],mTwo[NM];
/* textures */
#define NTX 1024
static uint32_t*TEX; static size_t texN=16,texCap=0;
static int tOff[NTX*14],tLW[NTX],tLH[NTX],tMax[NTX],tCl[NTX];
/* env */
#define ES 128
#define EL 6
static uint32_t*ENV; static int nenv=0; static float ENVSC=16.f;
/* draws */
#define ND 8192
static float dTR[ND],dTG[ND],dTB[ND],dER[ND],dEG[ND],dEB[ND],dAl[ND];
/* dynamic meshes */
typedef struct{int nv,nt; float*P,*N,*UV,*C,*A; int*T,*M;}Mesh; static Mesh mesh[2048];

EX void eng_init(int w,int h,int maxv,int maxt){
  W0=w;H0=h;MAXV=maxv;MAXT=maxt;
  float**f[]={&vPX,&vPY,&vPZ,&vNX,&vNY,&vNZ,&vU,&vV,&vCR,&vCG,&vCB,&vIR,&vIG,&vIB,&cX,&cY,&cW};
  for(int i=0;i<17;i++)*f[i]=FA(maxv);
  for(int g=0;g<NG;g++)for(int c=0;c<3;c++)gI[g][c]=FA(maxv);
  tV=IA(maxt*3);tM=IA(maxt);tDr=IA(maxt);TS=(Tri*)al((size_t)maxt*sizeof(Tri));BB=(short*)al((size_t)maxt*8);
  Target*ts[2]={&TG,&TR};
  for(int k=0;k<2;k++){Target*T=ts[k];T->w=k?w/2:w;T->h=k?h/2:h;T->sw=(T->w+7)&~3;
    T->dep=FA(T->sw*T->h*4);T->id=IA(T->sw*T->h*4);int n=T->w*T->h;T->r=FA(n);T->g=FA(n);T->b=FA(n);T->z=FA(n);}
  rfR=FA(TR.w*TR.h);rfG=FA(TR.w*TR.h);rfB=FA(TR.w*TR.h);
  texCap=(size_t)520<<20; TEX=(uint32_t*)mmap(0,texCap*4,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE,-1,0); if(TEX==MAP_FAILED)exit(9); for(int i=0;i<16;i++)TEX[i]=0xffffffffu;
  ENV=(uint32_t*)al((size_t)64*EL*ES*ES*4);
  for(int l=0;l<14;l++)tOff[l]=0; tLW[0]=tLH[0]=0;tMax[0]=0;tCl[0]=0;
}
/* rgba sRGB straight -> sqrt(linear) coded with alpha, full mip chain. power of two sizes */
EX void eng_tex(int id,int w,int h,const uint8_t*src,int clampmode){
  int lw=0,lh=0;while((1<<lw)<w)lw++;while((1<<lh)<h)lh++;
  tLW[id]=lw;tLH[id]=lh;tCl[id]=clampmode;int mx=lw>lh?lw:lh;if(mx>12)mx=12;tMax[id]=mx;
  float*cur=(float*)malloc((size_t)w*h*16);
  static float s2l[256];static int in=0;if(!in){for(int i=0;i<256;i++){float c=i/255.f;s2l[i]=c<=0.04045f?c/12.92f:powf((c+0.055f)/1.055f,2.4f);}in=1;}
  for(int i=0;i<w*h;i++){for(int c=0;c<3;c++)cur[i*4+c]=s2l[src[i*4+c]];cur[i*4+3]=src[i*4+3]/255.f;}
  for(int l=0;l<14;l++){
    if(l>mx){tOff[id*14+l]=tOff[id*14+mx];continue;}
    tOff[id*14+l]=(int)texN;
    for(int i=0;i<w*h;i++){uint32_t p=0;for(int c=0;c<3;c++)p|=(uint32_t)(sqrtf(cur[i*4+c])*255.f+.5f)<<(8*c);p|=(uint32_t)(cur[i*4+3]*255.f+.5f)<<24;TEX[texN+i]=p;}
    texN+=w*h; if(texN>texCap-(1<<23)){fprintf(stderr,"tex memory full\n");exit(8);}
    int nw=w>1?w/2:1,nh=h>1?h/2:1;float*nx=(float*)malloc((size_t)nw*nh*16);
    for(int y=0;y<nh;y++)for(int x=0;x<nw;x++){int x0=w>1?2*x:0,x1=w>1?2*x+1:0,y0=h>1?2*y:0,y1=h>1?2*y+1:0;
      float a=0,cc[3]={0,0,0};int q[4]={y0*w+x0,y0*w+x1,y1*w+x0,y1*w+x1};
      for(int k=0;k<4;k++){float al_=cur[q[k]*4+3]+1e-4f;a+=al_;for(int c=0;c<3;c++)cc[c]+=cur[q[k]*4+c]*al_;}
      for(int c=0;c<3;c++)nx[(y*nw+x)*4+c]=cc[c]/a;nx[(y*nw+x)*4+3]=clampf(a/4-1e-4f,0,1);}
    free(cur);cur=nx;w=nw;h=nh;
  }
  free(cur);
}
EX size_t eng_texmark(void){return texN;} EX void eng_texreset(size_t n){texN=n;}
EX void eng_mat(int i,const float*p,int tex,int rough,int two){
  mTR[i]=p[0];mTGc[i]=p[1];mTB[i]=p[2];mER[i]=p[3];mEG[i]=p[4];mEB[i]=p[5];mF0[i]=p[6];mMetal[i]=p[7];mLit[i]=p[8];mMir[i]=p[9];mAl[i]=p[10];mAdd[i]=p[11];mSpec[i]=p[12];
  mTex[i]=tex;mRgh[i]=rough;mTwo[i]=two;}
EX void eng_env(int i,const float*rgb){ // EL*ES*ES*3
  uint32_t*o=ENV+(size_t)i*EL*ES*ES;for(int k=0;k<EL*ES*ES;k++){uint32_t p=0;for(int c=0;c<3;c++){float v=sqrtf(clampf(rgb[k*3+c]/ENVSC,0,1));p|=(uint32_t)(v*1023.f+.5f)<<(10*c);}o[k]=p;}}
EX void eng_static_reset(void){nslot=0;sV=sT=0;}
EX int eng_static(int nv,const float*P,const float*N,const float*UV,const float*C,int nt,const int*T,const int*M,int G,const float*I){
  if(sV+nv>MAXV||sT+nt>MAXT){fprintf(stderr,"arena full %d %d\n",sV+nv,sT+nt);exit(7);}
  int o=sV;for(int i=0;i<nv;i++){int k=o+i;vPX[k]=P[3*i];vPY[k]=P[3*i+1];vPZ[k]=P[3*i+2];vNX[k]=N[3*i];vNY[k]=N[3*i+1];vNZ[k]=N[3*i+2];
    vU[k]=UV[2*i];vV[k]=UV[2*i+1];vCR[k]=C[3*i];vCG[k]=C[3*i+1];vCB[k]=C[3*i+2];
    for(int g=0;g<G;g++)for(int c=0;c<3;c++)gI[g][c][k]=I[(i*G+g)*3+c];}
  for(int i=0;i<nt;i++){for(int j=0;j<3;j++)tV[(sT+i)*3+j]=T[3*i+j]+o;tM[sT+i]=M[i];}
  slot[nslot]=(Slot){o,nv,sT,nt,G};sV+=nv;sT+=nt;return nslot++;}
EX void eng_mesh(int id,int nv,const float*P,const float*N,const float*UV,const float*C,const float*A,int nt,const int*T,const int*M){
  Mesh*m=&mesh[id];if(m->nv){free(m->P);free(m->N);free(m->UV);free(m->C);free(m->A);free(m->T);free(m->M);}
  m->nv=nv;m->nt=nt;
#define CP(d,s,n) d=malloc((n)*4);memcpy(d,s,(n)*4)
  CP(m->P,P,nv*3);CP(m->N,N,nv*3);CP(m->UV,UV,nv*2);CP(m->C,C,nv*3);CP(m->A,A,nv);CP(m->T,T,nt*3);CP(m->M,M,nt);}

/* ---------------- raster ---------------- */
static int setup(const float*sx,const float*sy,const float*sw,int t0,int t1,int W,int H,int flip,int refl,int out){
  const float NEAR=0.04f;
  for(int t=t0;t<t1;t++){
    int a=tV[3*t],b=tV[3*t+1],c=tV[3*t+2];int m=tM[t];if(m<0)continue;
    if(refl&&(mMir[m]>0||mAl[m]<1))continue;
    float w0=sw[a],w1=sw[b],w2=sw[c];if(w0<NEAR&&w1<NEAR&&w2<NEAR)continue;
    float mnx,mxx,mny,mxy;
    if(w0>=NEAR&&w1>=NEAR&&w2>=NEAR){
      float x0=sx[a]/w0,x1=sx[b]/w1,x2=sx[c]/w2,y0=sy[a]/w0,y1=sy[b]/w1,y2=sy[c]/w2;
      mnx=minf(x0,minf(x1,x2));mxx=maxf(x0,maxf(x1,x2));mny=minf(y0,minf(y1,y2));mxy=maxf(y0,maxf(y1,y2));
    }else{
      mnx=mny=1e9f;mxx=mxy=-1e9f;int q[3]={a,b,c};
      for(int k=0;k<3;k++){int p=q[k],r=q[(k+1)%3];float wp=sw[p],wr=sw[r];
        if(wp>=NEAR){float x=sx[p]/wp,y=sy[p]/wp;mnx=minf(mnx,x);mxx=maxf(mxx,x);mny=minf(mny,y);mxy=maxf(mxy,y);}
        if((wp<NEAR)!=(wr<NEAR)){float s=(NEAR-wp)/(wr-wp);float x=(sx[p]+s*(sx[r]-sx[p]))/NEAR,y=(sy[p]+s*(sy[r]-sy[p]))/NEAR;mnx=minf(mnx,x);mxx=maxf(mxx,x);mny=minf(mny,y);mxy=maxf(mxy,y);}}
    }
    if(mxx<0||mxy<0||mnx>=W||mny>=H)continue;
    double X0=sx[a],Y0=sy[a],Z0=w0,X1=sx[b],Y1=sy[b],Z1=w1,X2=sx[c],Y2=sy[c],Z2=w2;
    double a0=Y1*Z2-Z1*Y2,b0=Z1*X2-X1*Z2,c0=X1*Y2-Y1*X2;
    double det=X0*a0+Y0*b0+Z0*c0; if(flip)det=-det;
    if(det==0)continue; if(det>0&&!mTwo[m])continue; if(flip)det=-det;
    double id=1.0/det;
    double a1=Y2*Z0-Z2*Y0,b1=Z2*X0-X2*Z0,c1=X2*Y0-Y2*X0,a2=Y0*Z1-Z0*Y1,b2=Z0*X1-X0*Z1,c2=X0*Y1-Y0*X1;
    int x0=(int)clampf(floorf(mnx),0,W-1),x1=(int)clampf(floorf(mxx),0,W-1),y0=(int)clampf(floorf(mny),0,H-1),y1=(int)clampf(floorf(mxy),0,H-1);
    Tri*T=&TS[out];T->a0=a0*id;T->b0=b0*id;T->c0=c0*id;T->a1=a1*id;T->b1=b1*id;T->c1=c1*id;T->a2=a2*id;T->b2=b2*id;T->c2=c2*id;
    T->v0=a;T->v1=b;T->v2=c;T->mat=m;T->dr=tDr[t];
    short*B=BB+out*4;B[0]=x0&~3;B[1]=y0;B[2]=x1;B[3]=y1;out++;
  }
  return out;}
static void raster(Target*T,int t0,int t1,int yb0,int yb1,int wr){
  const __m512 SX=_mm512_setr_ps(.375f,.875f,.125f,.625f,1.375f,1.875f,1.125f,1.625f,2.375f,2.875f,2.125f,2.625f,3.375f,3.875f,3.125f,3.625f);
  const __m512 SY=_mm512_setr_ps(.125f,.375f,.625f,.875f,.125f,.375f,.625f,.875f,.125f,.375f,.625f,.875f,.125f,.375f,.625f,.875f);
  const __m512 MX=_mm512_set1_ps(25.f);
  for(int t=t0;t<t1;t++){
    short*B=BB+t*4;int y0=B[1]>yb0?B[1]:yb0,y1=B[3]<yb1-1?B[3]:yb1-1;if(y0>y1)continue;int x0=B[0],x1=B[2];Tri*r=&TS[t];
    __m512 A0=_mm512_set1_ps(r->a0),A1=_mm512_set1_ps(r->a1),A2=_mm512_set1_ps(r->a2),B0=_mm512_set1_ps(r->b0),B1=_mm512_set1_ps(r->b1),B2=_mm512_set1_ps(r->b2);
    __m512 E0=_mm512_set1_ps(-.002f*(fabsf(r->a0)+fabsf(r->b0))),E1=_mm512_set1_ps(-.002f*(fabsf(r->a1)+fabsf(r->b1))),E2=_mm512_set1_ps(-.002f*(fabsf(r->a2)+fabsf(r->b2)));
    __m512 C0=_mm512_fmadd_ps(A0,SX,_mm512_set1_ps(r->c0)),C1=_mm512_fmadd_ps(A1,SX,_mm512_set1_ps(r->c1)),C2=_mm512_fmadd_ps(A2,SX,_mm512_set1_ps(r->c2));
    __m512i ID=_mm512_set1_epi32(t);
    for(int y=y0;y<=y1;y++){
      __m512 fy=_mm512_add_ps(_mm512_set1_ps((float)y),SY);
      __m512 q0=_mm512_fmadd_ps(B0,fy,C0),q1=_mm512_fmadd_ps(B1,fy,C1),q2=_mm512_fmadd_ps(B2,fy,C2);
      float*D=T->dep+((size_t)y*T->sw+x0)*4;int*I=T->id+((size_t)y*T->sw+x0)*4;
      for(int x=x0;x<=x1;x+=4,D+=16,I+=16){
        __m512 X=_mm512_set1_ps((float)x);
        __m512 e0=_mm512_fmadd_ps(A0,X,q0),e1=_mm512_fmadd_ps(A1,X,q1),e2=_mm512_fmadd_ps(A2,X,q2);
        __mmask16 m=_mm512_cmp_ps_mask(e0,E0,_CMP_GE_OQ);m=_mm512_mask_cmp_ps_mask(m,e1,E1,_CMP_GE_OQ);m=_mm512_mask_cmp_ps_mask(m,e2,E2,_CMP_GE_OQ);
        if(!m)continue;
        __m512 iw=_mm512_add_ps(e0,_mm512_add_ps(e1,e2));
        m=_mm512_mask_cmp_ps_mask(m,iw,_mm512_load_ps(D),_CMP_GT_OQ);m=_mm512_mask_cmp_ps_mask(m,iw,MX,_CMP_LT_OQ);
        if(!m)continue;
        if(wr)_mm512_mask_store_ps(D,m,iw);
        _mm512_mask_store_epi32(I,m,ID);
      }}}}

/* ---------------- shading ---------------- */
typedef struct{float eye[3],rt[3],up[3],fw[3],fx,fy,cx,cy;}Cam;
typedef struct{float bgT[3],bgB[3],fog[3],fogK,fogZ;int env,mirror,refl;float mirY;}FP;
#define FN 16384
typedef struct{int t[FN],px[FN];float x[FN],y[FN],w[FN],r[FN],g[FN],b[FN],a[FN],ad[FN];}Frag;
static __thread Frag*FG=0,*FL=0;
AI void tfetch(const uint32_t*TEXP,int off,int w,int h,int cl,float u,float v,float*r,float*g,float*b,float*a){
#define T_ TEXP
  float fu=u*w-.5f,fv=v*h-.5f;float iu=floorf(fu),iv=floorf(fv);float du=fu-iu,dv=fv-iv;int xi=(int)iu,yi=(int)iv;
  int mu=w-1,mv=h-1;
  int x0c=xi<0?0:(xi>mu?mu:xi),x1c=xi+1<0?0:(xi+1>mu?mu:xi+1),y0c=yi<0?0:(yi>mv?mv:yi),y1c=yi+1<0?0:(yi+1>mv?mv:yi+1);
  int x0=cl?x0c:(xi&mu),x1=cl?x1c:((xi+1)&mu),y0=cl?y0c:(yi&mv),y1=cl?y1c:((yi+1)&mv);
  uint32_t p=T_[off+y0*w+x0],q=T_[off+y0*w+x1],s=T_[off+y1*w+x0],t=T_[off+y1*w+x1];
  float w00=(1-du)*(1-dv),w10=du*(1-dv),w01=(1-du)*dv,w11=du*dv;
  *r=(int)(p&255)*w00+(int)(q&255)*w10+(int)(s&255)*w01+(int)(t&255)*w11;
  *g=(int)((p>>8)&255)*w00+(int)((q>>8)&255)*w10+(int)((s>>8)&255)*w01+(int)((t>>8)&255)*w11;
  *b=(int)((p>>16)&255)*w00+(int)((q>>16)&255)*w10+(int)((s>>16)&255)*w01+(int)((t>>16)&255)*w11;
  *a=(int)(p>>24)*w00+(int)(q>>24)*w10+(int)(s>>24)*w01+(int)(t>>24)*w11;
}
AI float ilog2f(float x){ // fast log2
  int32_t ui;__builtin_memcpy(&ui,&x,4);float e=(float)((ui>>23)-127);ui=(ui&0x7fffff)|0x3f800000;float m;__builtin_memcpy(&m,&ui,4);return e+(-1.7417939f+(2.8212026f+(-1.4699568f+(0.44717955f-0.056570851f*m)*m)*m)*m);}
AI void shade_core(Frag*F,int n,const Cam*C,const FP*P,const int TEXD){
  const int env=P->env*EL*ES*ES;const int hasM=P->mirror?1:0;const float hasMf=hasM;const int RW=TR.w,RH=TR.h;
  const float ex=C->eye[0],ey=C->eye[1],ez=C->eye[2];
  const float fr=P->fog[0],fg=P->fog[1],fb=P->fog[2],fk=P->fogK,fz=P->fogZ;const int refl=P->refl;const float twoY=2*P->mirY;
  const uint32_t*TX=TEX;const uint32_t*EV=ENV+env;const Tri*TT=TS;
#pragma omp simd
  for(int i=0;i<n;i++){
    const Tri*t=TT+F->t[i];float x=F->x[i],y=F->y[i];
    float e0=t->a0*x+t->b0*y+t->c0,e1=t->a1*x+t->b1*y+t->c1,e2=t->a2*x+t->b2*y+t->c2;
    float w=1.f/(e0+e1+e2),b0=e0*w,b1=e1*w,b2=e2*w;int v0=t->v0,v1=t->v1,v2=t->v2,m=t->mat,d=t->dr;
#define IP(A) (b0*A[v0]+b1*A[v1]+b2*A[v2])
    float u=IP(vU),v=IP(vV),ir=IP(vIR),ig=IP(vIG),ib=IP(vIB);
    float tr=1.f,tg=1.f,tb=1.f,ta=1.f;
    if(TEXD){
    float dw=t->a0+t->a1+t->a2,dh=t->b0+t->b1+t->b2;
    float ux=(t->a0*vU[v0]+t->a1*vU[v1]+t->a2*vU[v2]-u*dw)*w,vx=(t->a0*vV[v0]+t->a1*vV[v1]+t->a2*vV[v2]-v*dw)*w;
    float uy=(t->b0*vU[v0]+t->b1*vU[v1]+t->b2*vU[v2]-u*dh)*w,vy=(t->b0*vV[v0]+t->b1*vV[v1]+t->b2*vV[v2]-v*dh)*w;
    int tx=mTex[m];int lw=1<<tLW[tx],lh=1<<tLH[tx];
    ux*=lw;uy*=lw;vx*=lh;vy*=lh;
    float l1=ux*ux+vx*vx,l2=uy*uy+vy*vy;float mx=maxf(l1,l2),mn=minf(l1,l2);
    float ar=mx*maxf(mn,mx*.08f)+1e-12f; // between area and major axis
    const int tmx=tMax[tx];float lod=.25f*ilog2f(ar)-.35f;lod=clampf(lod,0.f,(float)tmx);int L=(int)lod;float lf=lod-L;int L1=L+1;L1=L1>tmx?tmx:L1;
    int wa=lw>>L,ha=lh>>L,wb=lw>>L1,hb=lh>>L1;wa=wa<1?1:wa;ha=ha<1?1:ha;wb=wb<1?1:wb;hb=hb<1?1:hb;
    float r0,g0,bb0,a0,r1,g1,bb1,a1;
    tfetch(TX,tOff[tx*14+L],wa,ha,tCl[tx],u,v,&r0,&g0,&bb0,&a0);
    tfetch(TX,tOff[tx*14+L1],wb,hb,tCl[tx],u,v,&r1,&g1,&bb1,&a1);
    const float K=1.f/255.f;
    tr=(r0+(r1-r0)*lf)*K;tg=(g0+(g1-g0)*lf)*K;tb=(bb0+(bb1-bb0)*lf)*K;ta=(a0+(a1-a0)*lf)*K;tr*=tr;tg*=tg;tb*=tb;
    }
    float ar_=tr*mTR[m]*dTR[d]*IP(vCR),ag=tg*mTGc[m]*dTG[d]*IP(vCG),ab=tb*mTB[m]*dTB[d]*IP(vCB);
    float lit=mLit[m];ir=ir*lit+1.f-lit;ig=ig*lit+1.f-lit;ib=ib*lit+1.f-lit;
    float px=IP(vPX),py=IP(vPY),pz=IP(vPZ),nx=IP(vNX),ny=IP(vNY),nz=IP(vNZ);
    float il=1.f/sqrtf(nx*nx+ny*ny+nz*nz+1e-12f);nx*=il;ny*=il;nz*=il;
    float vx_=ex-px,vy_=ey-py,vz_=ez-pz;float ivl=1.f/sqrtf(vx_*vx_+vy_*vy_+vz_*vz_+1e-12f);vx_*=ivl;vy_*=ivl;vz_*=ivl;
    float nv=nx*vx_+ny*vy_+nz*vz_;float sg=nv<0?-1.f:1.f;nv*=sg;nx*=sg;ny*=sg;nz*=sg;nv=minf(nv,1.f);
    float rx=2*nv*nx-vx_,ry=2*nv*ny-vy_,rz=2*nv*nz-vz_;
    float l1n=1.f/(fabsf(rx)+fabsf(ry)+fabsf(rz)+1e-9f);float ox=rx*l1n,oz=rz*l1n;
    float ox2=(1.f-fabsf(oz))*(ox<0?-1.f:1.f),oz2=(1.f-fabsf(ox))*(oz<0?-1.f:1.f);ox=ry<0?ox2:ox;oz=ry<0?oz2:oz;
    float eu=clampf((ox*.5f+.5f)*ES-.5f,0.f,ES-1.001f),ev=clampf((oz*.5f+.5f)*ES-.5f,0.f,ES-1.001f);int ei=(int)eu,ej=(int)ev;float ea=eu-ei,eb=ev-ej;
    int eo=mRgh[m]*ES*ES+ej*ES+ei;uint32_t q0=EV[eo],q1=EV[eo+1],q2=EV[eo+ES],q3=EV[eo+ES+1];
    float f0=(1-ea)*(1-eb),f1=ea*(1-eb),f2=(1-ea)*eb,f3=ea*eb;const float K2=4.f/1023.f;
    float sr=((int)(q0&1023)*f0+(int)(q1&1023)*f1+(int)(q2&1023)*f2+(int)(q3&1023)*f3)*K2;
    float sG=((int)((q0>>10)&1023)*f0+(int)((q1>>10)&1023)*f1+(int)((q2>>10)&1023)*f2+(int)((q3>>10)&1023)*f3)*K2;
    float sb=((int)((q0>>20)&1023)*f0+(int)((q1>>20)&1023)*f1+(int)((q2>>20)&1023)*f2+(int)((q3>>20)&1023)*f3)*K2;
    sr*=sr;sG*=sG;sb*=sb;
    float om=1.f-nv;float o2=om*om;float fz_=o2*o2*om;float f=mF0[m]+(1.f-mF0[m])*fz_;f*=mSpec[m];
    float me=mMetal[m];
    float cr=ar_*ir*(1-me)+sr*(f*(1-me)+me*ar_)+(mER[m]+dER[d])*tr;
    float cg=ag*ig*(1-me)+sG*(f*(1-me)+me*ag)+(mEG[m]+dEG[d])*tg;
    float cb=ab*ib*(1-me)+sb*(f*(1-me)+me*ab)+(mEB[m]+dEB[d])*tb;
    int rxi=(int)(x*.5f),ryi=(int)(y*.5f);rxi=rxi>=RW?RW-1:rxi;ryi=ryi>=RH?RH-1:ryi;int ro=(ryi*RW+rxi)*hasM;
    float mi=mMir[m]*(.18f+.82f*fz_)*hasMf;
    cr=cr*(1-mi)+rfR[ro]*mi;cg=cg*(1-mi)+rfG[ro]*mi;cb=cb*(1-mi)+rfB[ro]*mi;
    float fo=maxf(w-fz,0.f)*fk;fo=fo/(1.f+fo);fo*=(1.f-mAdd[m]);
    F->r[i]=cr+(fr-cr)*fo;F->g[i]=cg+(fg-cg)*fo;F->b[i]=cb+(fb-cb)*fo;F->a[i]=ta*mAl[m]*dAl[d];F->ad[i]=mAdd[m];
  }}
static float toonB[4]={.16f,.50f,.40f,1.0f};
static float TL[5]={.03f,.30f,.72f,1.f,0.f};EX void eng_tone(const float*p){for(int i=0;i<5;i++)TL[i]=p[i];}
AI float stp(float x,float a,float w){float k=(x-a)/w+.5f;k=k<0?0:k>1?1:k;return k*k*(3-2*k);}
/* pen strokes on a surface: world-locked, slanted, the same density near and far (two octaves blend) */
AI float wavef(float t){t=t-floorf(t)-.5f;return t*(16.f*fabsf(t)-8.f);} /* a sine good enough for a hand's wobble, and it runs sixteen at a time */
AI float hatchf(float X,float Y,float Z,float w,float fx){float a=X+Z+.9f*Y+.004f*wavef(1.114f*(X-Z)+.796f*Y);float L=ilog2f(7.5f*w/fx);float Lf=floorf(L),f=L-Lf;int32_t b=(int32_t)((Lf+127.f))<<23;float s;__builtin_memcpy(&s,&b,4);
  float q=a/s;q=fabsf((q-floorf(q))*2-1);float r=a/(2*s);r=fabsf((r-floorf(r))*2-1);float d0=(q-.66f)*5.f,d1=(r-.80f)*9.f;d0=d0<0?0:d0>1?1:d0;d1=d1<0?0:d1>1?1:d1;return d0*(1-f)>d1?d0*(1-f):d1;}
AI void toon_core(Frag*F,int n,const Cam*C,const FP*P,const int TEXD){
  const int env=P->env*EL*ES*ES;const int hasM=P->mirror?1:0;const float hasMf=hasM;const int RW=TR.w,RH=TR.h;
  const float ex=C->eye[0],ey=C->eye[1],ez=C->eye[2];
  const float fr=P->fog[0],fg=P->fog[1],fb=P->fog[2],fk=P->fogK,fz=P->fogZ;const int refl=P->refl;const float twoY=2*P->mirY;
  const uint32_t*TX=TEX;const uint32_t*EV=ENV+env;const Tri*TT=TS;
#pragma omp simd
  for(int i=0;i<n;i++){
    const Tri*t=TT+F->t[i];float x=F->x[i],y=F->y[i];
    float e0=t->a0*x+t->b0*y+t->c0,e1=t->a1*x+t->b1*y+t->c1,e2=t->a2*x+t->b2*y+t->c2;
    float w=1.f/(e0+e1+e2),b0=e0*w,b1=e1*w,b2=e2*w;int v0=t->v0,v1=t->v1,v2=t->v2,m=t->mat,d=t->dr;
#define IP(A) (b0*A[v0]+b1*A[v1]+b2*A[v2])
    float u=IP(vU),v=IP(vV),ir=IP(vIR),ig=IP(vIG),ib=IP(vIB);
    float tr=1.f,tg=1.f,tb=1.f,ta=1.f;
    if(TEXD){
    float dw=t->a0+t->a1+t->a2,dh=t->b0+t->b1+t->b2;
    float ux=(t->a0*vU[v0]+t->a1*vU[v1]+t->a2*vU[v2]-u*dw)*w,vx=(t->a0*vV[v0]+t->a1*vV[v1]+t->a2*vV[v2]-v*dw)*w;
    float uy=(t->b0*vU[v0]+t->b1*vU[v1]+t->b2*vU[v2]-u*dh)*w,vy=(t->b0*vV[v0]+t->b1*vV[v1]+t->b2*vV[v2]-v*dh)*w;
    int tx=mTex[m];int lw=1<<tLW[tx],lh=1<<tLH[tx];
    ux*=lw;uy*=lw;vx*=lh;vy*=lh;
    float l1=ux*ux+vx*vx,l2=uy*uy+vy*vy;float mx=maxf(l1,l2),mn=minf(l1,l2);
    float ar=mx*maxf(mn,mx*.08f)+1e-12f; // between area and major axis
    const int tmx=tMax[tx];float lod=.25f*ilog2f(ar)-.35f;lod=clampf(lod,0.f,(float)tmx);int L=(int)lod;float lf=lod-L;int L1=L+1;L1=L1>tmx?tmx:L1;
    int wa=lw>>L,ha=lh>>L,wb=lw>>L1,hb=lh>>L1;wa=wa<1?1:wa;ha=ha<1?1:ha;wb=wb<1?1:wb;hb=hb<1?1:hb;
    float r0,g0,bb0,a0,r1,g1,bb1,a1;
    tfetch(TX,tOff[tx*14+L],wa,ha,tCl[tx],u,v,&r0,&g0,&bb0,&a0);
    tfetch(TX,tOff[tx*14+L1],wb,hb,tCl[tx],u,v,&r1,&g1,&bb1,&a1);
    const float K=1.f/255.f;
    tr=(r0+(r1-r0)*lf)*K;tg=(g0+(g1-g0)*lf)*K;tb=(bb0+(bb1-bb0)*lf)*K;ta=(a0+(a1-a0)*lf)*K;tr*=tr;tg*=tg;tb*=tb;
    }
    float ar_=tr*mTR[m]*dTR[d]*IP(vCR),ag=tg*mTGc[m]*dTG[d]*IP(vCG),ab=tb*mTB[m]*dTB[d]*IP(vCB);
    float lit=mLit[m];ir=ir*lit+1.f-lit;ig=ig*lit+1.f-lit;ib=ib*lit+1.f-lit;
    float px=IP(vPX),py=IP(vPY),pz=IP(vPZ),nx=IP(vNX),ny=IP(vNY),nz=IP(vNZ);
    float il=1.f/sqrtf(nx*nx+ny*ny+nz*nz+1e-12f);nx*=il;ny*=il;nz*=il;
    float il_=.3f*ir+.5f*ig+.2f*ib;float s_=mLit[m];const float keep=mSpec[m]>0.f?1.f:0.f,ir0=ir,ig0=ig,ib0=ib;
    int hx=(int)(x*.5f),hy=(int)(y*.5f);unsigned hh=(unsigned)hx*374761393u+(unsigned)hy*668265263u;hh=(hh^(hh>>13))*1274126177u;float rn=(float)((hh>>8)&65535u)*(1.f/65535.f)-.5f; /* the edge of the light breaks into grains, like a silk-screen print */
    float l_=TL[0]+TL[1]*stp(il_+rn*.02f*TL[3],.17f,.02f)+TL[2]*stp(il_+rn*.03f*TL[3],.50f,.03f);float iq=1.f/(il_+.02f);
    float r1=l_*(ir+.02f)*iq,g1_=l_*(ig+.02f)*iq,b1_=l_*(ib+.02f)*iq;r1=r1>1.5f?1.5f:r1;g1_=g1_>1.5f?1.5f:g1_;b1_=b1_>1.5f?1.5f:b1_;ir=r1*s_+1.f-s_;ig=g1_*s_+1.f-s_;ib=b1_*s_+1.f-s_;
    float mk_=il_*2.3f;mk_=mk_>.93f?.93f:mk_;ir+=(mk_*ir0*iq-ir)*keep;ig+=(mk_*ig0*iq-ig)*keep;ib+=(mk_*ib0*iq-ib)*keep;
    {float zn=1.f-stp(il_,.50f,.10f);float hk=1.f-TL[4]*s_*zn*(1.f-keep)*hatchf(px,py,pz,w,C->fx);ir*=hk;ig*=hk;ib*=hk;}
    float cr=ar_*ir+(mER[m]+dER[d])*tr,cg=ag*ig+(mEG[m]+dEG[d])*tg,cb=ab*ib+(mEB[m]+dEB[d])*tb;
    {float g_=rn*.9f;int rxi=(int)(x*.5f+g_*3.f),ryi=(int)(y*.5f+g_*7.f);rxi=rxi<0?0:rxi>=RW?RW-1:rxi;ryi=ryi<0?0:ryi>=RH?RH-1:ryi;int ro=(ryi*RW+rxi)*hasM;float mi=mMir[m]*hasMf*.80f;cr=cr*(1-mi*.6f)+rfR[ro]*mi;cg=cg*(1-mi*.6f)+rfG[ro]*mi;cb=cb*(1-mi*.6f)+rfB[ro]*mi;}
    float fo=maxf(w-fz,0.f)*fk;fo=fo/(1.f+fo);fo*=(1.f-mAdd[m]);
    F->r[i]=cr+(fr-cr)*fo;F->g[i]=cg+(fg-cg)*fo;F->b[i]=cb+(fb-cb)*fo;F->a[i]=ta*mAl[m]*dAl[d];F->ad[i]=mAdd[m];
  }}
static int GFX=0;EX void eng_gfx(int g){GFX=g;}
static void shade(Frag*F,int n,const Cam*C,const FP*P){if(GFX)toon_core(F,n,C,P,1);else shade_core(F,n,C,P,1);}
static void shade_flat(Frag*F,int n,const Cam*C,const FP*P){if(GFX)toon_core(F,n,C,P,0);else shade_core(F,n,C,P,0);}
static void shade_rows(Target*T,int y0,int y1,int x0,int x1,const Cam*C,const FP*P,int layer){
  if(!FG){FG=(Frag*)al(sizeof(Frag));FL=(Frag*)al(sizeof(Frag));}Frag*FF[2]={FL,FG};
  for(int y=y0;y<y1;y++){
    float*R=T->r+(size_t)y*T->w,*G=T->g+(size_t)y*T->w,*B=T->b+(size_t)y*T->w,*Z=T->z+(size_t)y*T->w;
    int nn[2]={0,0};const int*I=T->id+((size_t)y*T->sw+x0)*4;const float*D=T->dep+((size_t)y*T->sw+x0)*4;
    float k=(y+.5f)/T->h;float br=P->bgT[0]+(P->bgB[0]-P->bgT[0])*k,bg=P->bgT[1]+(P->bgB[1]-P->bgT[1])*k,bb=P->bgT[2]+(P->bgB[2]-P->bgT[2])*k;
    static const float SX[4]={.375f,.875f,.125f,.625f},SY[4]={.125f,.375f,.625f,.875f};
    for(int x=x0;x<x1;x++,I+=4,D+=4){
      int a=I[0],b=I[1],c=I[2],d=I[3];
      if(!layer){float m=maxf(maxf(D[0],D[1]),maxf(D[2],D[3]));Z[x]=m>0?1.f/m:1e4f;}
      if(a==b&&b==c&&c==d){
        if(a<0){if(!layer){R[x]=br;G[x]=bg;B[x]=bb;}continue;}
        {int q_=mTex[TS[a].mat]>0;Frag*F=FF[q_];int n=nn[q_]++;F->t[n]=a;F->px[n]=x;F->x[n]=x+.5f;F->y[n]=y+.5f;F->w[n]=1;}if(!layer)R[x]=G[x]=B[x]=0;
      }else{
        float bw=0;int q[4]={a,b,c,d};
        for(int s=0;s<4;s++){int id=q[s];if(id==-2)continue;float cnt=0,mx=0,my=0;for(int u=s;u<4;u++)if(q[u]==id){cnt++;mx+=SX[u];my+=SY[u];q[u]=-2;}
          if(id<0){bw=cnt*.25f;continue;}
          {int q_=mTex[TS[id].mat]>0;Frag*F=FF[q_];int n=nn[q_]++;F->t[n]=id;F->px[n]=x;F->x[n]=x+mx/cnt;F->y[n]=y+my/cnt;F->w[n]=cnt*.25f;}}
        if(!layer){R[x]=br*bw;G[x]=bg*bw;B[x]=bb*bw;}
      }
    }
    for(int q_=0;q_<2;q_++){int n=nn[q_];Frag*F=FF[q_];if(!n)continue;
    if(q_)shade(F,n,C,P);else shade_flat(F,n,C,P);
    if(!layer)for(int i=0;i<n;i++){int x=F->px[i];float w=F->w[i];R[x]+=w*F->r[i];G[x]+=w*F->g[i];B[x]+=w*F->b[i];}
    else for(int i=0;i<n;i++){int x=F->px[i];float w=F->w[i]*F->a[i];float k_=1-w*(1-F->ad[i]);R[x]=R[x]*k_+w*F->r[i];G[x]=G[x]*k_+w*F->g[i];B[x]=B[x]*k_+w*F->b[i];}}
  }}
static void xform(const Cam*C,int v0,int n,int W,int H,int full,int refl,float mirY){
  float s=full?1.f:.5f;float fx=C->fx*s,fy=C->fy*s,cx=C->cx*s,cy=C->cy*s;
  float ex=C->eye[0],ey=C->eye[1],ez=C->eye[2],a=C->rt[0],b=C->rt[1],c=C->rt[2],d=C->up[0],e=C->up[1],f=C->up[2],g=C->fw[0],h=C->fw[1],k=C->fw[2];
#pragma omp simd
  for(int i=v0;i<v0+n;i++){float x=vPX[i]-ex,y=(refl?2*mirY-vPY[i]:vPY[i])-ey,z=vPZ[i]-ez;float u=x*a+y*b+z*c,v=x*d+y*e+z*f,w=x*g+y*h+z*k;cX[i]=fx*u+cx*w;cY[i]=-fy*v+cy*w;cW[i]=w;}}

/* slots: list of static slots; gains: per slot NG*3 ; zoneN>0: group 1 is modulated along x by a table
   draws: n x {mesh, layer, slotmat[8]} ints and floats: xf12, tint3, emis3, alpha, sh27, ao power */
EX void eng_frame(const float*cam,const float*fp,int env,int nsl,const int*sl,const float*gain,const float*stint,
   int zoneN,float zx0,float zdx,const float*zone,int nd,const int*di,const float*df,int nlay){
  Cam C;memcpy(&C,cam,sizeof(Cam));FP P;memset(&P,0,sizeof P);memcpy(P.bgT,fp,12);memcpy(P.bgB,fp+3,12);memcpy(P.fog,fp+6,12);P.fogK=fp[9];P.fogZ=fp[10];P.mirY=fp[11];P.mirror=fp[12]>0;P.env=env;
  /* static lighting */
  int ndr=0;
  static int stT0[300],stT1[300];int nb=0;
  for(int s=0;s<nsl;s++){Slot*S=&slot[sl[s]];const float*g=gain+s*NG*3;int v0=S->v0,v1=v0+S->nv;
#pragma omp parallel for simd schedule(static)
    for(int i=v0;i<v1;i++){vIR[i]=gI[0][0][i]*g[0];vIG[i]=gI[0][1][i]*g[1];vIB[i]=gI[0][2][i]*g[2];}
    for(int k=1;k<S->G;k++){const float*q=g+k*3;float*a=gI[k][0],*b=gI[k][1],*c=gI[k][2];
      if(k==1&&zoneN>0){
#pragma omp parallel for simd schedule(static)
        for(int i=v0;i<v1;i++){float z=(vPX[i]-zx0)/zdx;z=clampf(z,0.f,zoneN-1.001f);int zi=(int)z;float zf=z-zi;zf=clampf((zf-.35f)/.3f,0.f,1.f);float m=zone[zi]*(1-zf)+zone[zi+1]*zf;vIR[i]+=a[i]*q[0]*m;vIG[i]+=b[i]*q[1]*m;vIB[i]+=c[i]*q[2]*m;}
      }else{
#pragma omp parallel for simd schedule(static)
        for(int i=v0;i<v1;i++){vIR[i]+=a[i]*q[0];vIG[i]+=b[i]*q[1];vIB[i]+=c[i]*q[2];}
      }}
    dTR[ndr]=stint[s*4];dTG[ndr]=stint[s*4+1];dTB[ndr]=stint[s*4+2];dER[ndr]=dEG[ndr]=dEB[ndr]=0;dAl[ndr]=stint[s*4+3];
    for(int t=S->t0;t<S->t0+S->nt;t++)tDr[t]=ndr;
    stT0[nb]=S->t0;stT1[nb]=S->t0+S->nt;nb++;ndr++;}
  /* dynamic geometry */
  nV=sV;nT=sT;static int lt0[16][2];
  for(int L=0;L<nlay;L++){lt0[L][0]=nT;
    for(int k=0;k<nd;k++){const int*I=di+k*10;const float*F=df+k*47;if(I[1]!=L)continue;Mesh*M=&mesh[I[0]];
      if(nV+M->nv>MAXV||nT+M->nt>MAXT||ndr>=ND){fprintf(stderr,"dyn arena full\n");break;}
      int o=nV;const float*X=F;const float*S=F+19;float aop=F[46];
      float n00=X[0],n01=X[1],n02=X[2],n10=X[4],n11=X[5],n12=X[6],n20=X[8],n21=X[9],n22=X[10];
      // normal matrix = cofactor
      float k00=n11*n22-n12*n21,k01=n12*n20-n10*n22,k02=n10*n21-n11*n20,k10=n02*n21-n01*n22,k11=n00*n22-n02*n20,k12=n01*n20-n00*n21,k20=n01*n12-n02*n11,k21=n02*n10-n00*n12,k22=n00*n11-n01*n10;
      const float*Pp=M->P,*Nn=M->N,*Uu=M->UV,*Cc=M->C,*Aa=M->A;
#pragma omp simd
      for(int i=0;i<M->nv;i++){float x=Pp[3*i],y=Pp[3*i+1],z=Pp[3*i+2];int q=o+i;
        vPX[q]=X[0]*x+X[1]*y+X[2]*z+X[3];vPY[q]=X[4]*x+X[5]*y+X[6]*z+X[7];vPZ[q]=X[8]*x+X[9]*y+X[10]*z+X[11];
        float a=Nn[3*i],b=Nn[3*i+1],c=Nn[3*i+2];float nx=k00*a+k01*b+k02*c,ny=k10*a+k11*b+k12*c,nz=k20*a+k21*b+k22*c;float l=1.f/sqrtf(nx*nx+ny*ny+nz*nz+1e-20f);nx*=l;ny*=l;nz*=l;
        vNX[q]=nx;vNY[q]=ny;vNZ[q]=nz;vU[q]=Uu[2*i];vV[q]=Uu[2*i+1];vCR[q]=Cc[3*i];vCG[q]=Cc[3*i+1];vCB[q]=Cc[3*i+2];
        float ao=1.f-(1.f-Aa[i])*aop;
#define SHE(c) (S[c]+S[3+c]*ny+S[6+c]*nz+S[9+c]*nx+S[12+c]*nx*ny+S[15+c]*ny*nz+S[18+c]*(3*nz*nz-1)+S[21+c]*nx*nz+S[24+c]*(nx*nx-ny*ny))
        vIR[q]=maxf(SHE(0),0.f)*ao;vIG[q]=maxf(SHE(1),0.f)*ao;vIB[q]=maxf(SHE(2),0.f)*ao;}
      for(int i=0;i<M->nt;i++){int q=nT+i;tV[3*q]=M->T[3*i]+o;tV[3*q+1]=M->T[3*i+1]+o;tV[3*q+2]=M->T[3*i+2]+o;tM[q]=I[2+(M->M[i]&7)];tDr[q]=ndr;}
      dTR[ndr]=F[12];dTG[ndr]=F[13];dTB[ndr]=F[14];dER[ndr]=F[15];dEG[ndr]=F[16];dEB[ndr]=F[17];dAl[ndr]=F[18];ndr++;nV+=M->nv;nT+=M->nt;}
    lt0[L][1]=nT;}
  int nth=omp_get_max_threads();
  for(int pass=P.mirror?0:1;pass<2;pass++){
    Target*T=pass?&TG:&TR;int refl=!pass;P.refl=refl;
    for(int s=0;s<nsl;s++){Slot*S=&slot[sl[s]];xform(&C,S->v0,S->nv,T->w,T->h,pass,refl,P.mirY);}
    xform(&C,sV,nV-sV,T->w,T->h,pass,refl,P.mirY);
    int n=0;for(int s=0;s<nb;s++)n=setup(cX,cY,cW,stT0[s],stT1[s],T->w,T->h,refl,refl,n);
    if(nlay>0)n=setup(cX,cY,cW,lt0[0][0],lt0[0][1],T->w,T->h,refl,refl,n);
    size_t N=(size_t)T->sw*T->h*4;
    FP P2=P;if(refl)P2.mirror=0;Cam C2=C;if(refl){C2.eye[1]=2*P.mirY-C2.eye[1];}
#pragma omp parallel num_threads(nth)
    {int th=omp_get_thread_num(),nt=omp_get_num_threads();int y0=T->h*th/nt,y1=T->h*(th+1)/nt;size_t q0=(size_t)y0*T->sw*4,q1=(size_t)y1*T->sw*4;
     memset(T->dep+q0,0,(q1-q0)*4);memset(T->id+q0,0xff,(q1-q0)*4);raster(T,0,n,y0,y1,1);
#pragma omp barrier
#pragma omp for schedule(dynamic,8)
     for(int y=0;y<T->h;y++)shade_rows(T,y,y+1,0,T->w,&C2,&P2,0);}
    if(refl){ // blur reflection
      int w=T->w,h=T->h;int r=(int)fp[13];float*src[3]={T->r,T->g,T->b},*dst[3]={rfR,rfG,rfB};
#pragma omp parallel for
      for(int c=0;c<3;c++){float*tmp=malloc(sizeof(float)*w*h);float k[33];float s=0;for(int i=-r;i<=r;i++){k[i+r]=expf(-i*i/(.5f*r*r+.01f));s+=k[i+r];}
        for(int y=0;y<h;y++)for(int x=0;x<w;x++)tmp[y*w+x]=0;
        for(int i=-r;i<=r;i++){float q=k[i+r]/s;for(int y=0;y<h;y++){float*a=src[c]+y*w,*b=tmp+y*w;int xa=i<0?-i:0,xb=i>0?w-i:w;for(int x=xa;x<xb;x++)b[x]+=q*a[x+i];for(int x=0;x<xa;x++)b[x]+=q*a[0];for(int x=xb;x<w;x++)b[x]+=q*a[w-1];}}
        for(int y=0;y<h;y++){float*o=dst[c]+y*w;memset(o,0,w*4);for(int i=-r*2;i<=r*2;i++){float q=0;/* vertical blur twice as long */ q=expf(-i*i/(2.f*r*r+.01f));int yy=y+i;yy=yy<0?0:(yy>=h?h-1:yy);float*a=tmp+yy*w;for(int x=0;x<w;x++)o[x]+=q*a[x];}
          float s2=0;for(int i=-r*2;i<=r*2;i++)s2+=expf(-i*i/(2.f*r*r+.01f));s2=1/s2;for(int x=0;x<w;x++)o[x]*=s2;}
        free(tmp);}
    }
  }
  /* transparent layers, painter order inside each, no depth write */
  for(int L=1;L<nlay;L++){if(lt0[L][1]<=lt0[L][0])continue;
    int n=setup(cX,cY,cW,lt0[L][0],lt0[L][1],TG.w,TG.h,0,0,0);if(!n)continue;
    int y0=9999,y1=-1,x0=9999,x1=-1;for(int i=0;i<n;i++){short*B=BB+i*4;if(B[0]<x0)x0=B[0];if(B[1]<y0)y0=B[1];if(B[2]>x1)x1=B[2];if(B[3]>y1)y1=B[3];}
    P.refl=0;
#pragma omp parallel for schedule(static)
    for(int k=0;k<nth;k++){int a=y0+(y1+1-y0)*k/nth,b=y0+(y1+1-y0)*(k+1)/nth;
      for(int y=a;y<b;y++)memset(TG.id+((size_t)y*TG.sw+x0)*4,0xff,(size_t)(((x1+4)&~3)-x0)*16);
      raster(&TG,0,n,a,b,0);for(int y=a;y<b;y++)shade_rows(&TG,y,y+1,x0,x1+1,&C,&P,L);}
  }
}
EX void eng_getdepth(float*o){memcpy(o,TG.z,(size_t)W0*H0*4);}

/* ---------------- post ---------------- */
static float *hR,*hG,*hB,*hZ,*hC,*oR,*oG,*oB,*oN;static int hw,hh,hs;
#define HB 24
static float *bl[3],*bt;
static void gaussH(float*a,float*t,int w,int h,float sg){int r=(int)(sg*2.5f+1);if(r>60)r=60;float k[128],s=0;for(int i=-r;i<=r;i++){k[i+r]=expf(-i*i/(2*sg*sg));s+=k[i+r];}for(int i=0;i<=2*r;i++)k[i]/=s;
  memset(t,0,sizeof(float)*w*h);
  for(int y=0;y<h;y++){float*A=a+y*w,*T=t+y*w;for(int i=-r;i<=r;i++){float q=k[i+r];int xa=i<0?-i:0,xb=i>0?w-i:w;if(xa>w)xa=w;if(xb<0)xb=0;for(int x=xa;x<xb;x++)T[x]+=q*A[x+i];for(int x=0;x<xa;x++)T[x]+=q*A[0];for(int x=xb;x<w;x++)T[x]+=q*A[w-1];}}
  memset(a,0,sizeof(float)*w*h);
  for(int y=0;y<h;y++){float*A=a+y*w;for(int i=-r;i<=r;i++){int yy=y+i;yy=yy<0?0:(yy>=h?h-1:yy);float q=k[i+r];float*T=t+yy*w;for(int x=0;x<w;x++)A[x]+=q*T[x];}}}
/* pp: exposure, focusZ, dofScale(px at 1080 half res), maxR, bloomAmt, bloomThr, vignette, contrast, sat, liftR,G,B, gainR,G,B, grain, seed */
EX void eng_post(const float*p,uint8_t*out){
  int W=W0,H=H0;int w=W/2,h=H/2;
  if(!hR){hw=w;hh=h;hs=w+2*HB;int n=hs*(h+2*HB);hR=FA(n);hG=FA(n);hB=FA(n);hZ=FA(n);hC=FA(n);oR=FA(w*h);oG=FA(w*h);oB=FA(w*h);oN=FA(w*h);for(int c=0;c<3;c++)bl[c]=FA((w/4+1)*(h/4+1));bt=FA((w/4+1)*(h/4+1));}
  float ex=p[0],fz=p[1],ds=p[2]*h/540.f,mr=p[3]*h/540.f;if(mr>HB-2)mr=HB-2;int dof=ds>0.01f;
#pragma omp parallel for schedule(static)
  for(int y=0;y<h;y++){float*a=hR+(y+HB)*hs+HB,*b=hG+(y+HB)*hs+HB,*c=hB+(y+HB)*hs+HB,*z=hZ+(y+HB)*hs+HB,*q=hC+(y+HB)*hs+HB;
    const float*r0=TG.r+2*y*W,*r1=r0+W,*g0=TG.g+2*y*W,*g1=g0+W,*b0=TG.b+2*y*W,*b1=b0+W,*z0=TG.z+2*y*W,*z1=z0+W;
    for(int x=0;x<w;x++){int k=2*x;a[x]=minf(.25f*(r0[k]+r0[k+1]+r1[k]+r1[k+1]),24.f);b[x]=minf(.25f*(g0[k]+g0[k+1]+g1[k]+g1[k+1]),24.f);c[x]=minf(.25f*(b0[k]+b0[k+1]+b1[k]+b1[k+1]),24.f);
      float zz=minf(minf(z0[k],z0[k+1]),minf(z1[k],z1[k+1]));z[x]=zz;q[x]=clampf(ds*fabsf(1.f-fz/zz),0,mr);}}
  if(dof){
    float*A[5]={hR,hG,hB,hZ,hC};
#pragma omp parallel for
    for(int k=0;k<5;k++){for(int y=0;y<h;y++){float*r=A[k]+(y+HB)*hs;for(int x=0;x<HB;x++){r[x]=r[HB];r[HB+w+x]=r[HB+w-1];}}
      for(int y=0;y<HB;y++){memcpy(A[k]+y*hs,A[k]+HB*hs,hs*4);memcpy(A[k]+(HB+h+y)*hs,A[k]+(HB+h-1)*hs,hs*4);}}
    int K=mr>9?72:(mr>5?44:30);int ox[96],oy[96];float od[96];for(int k=0;k<K;k++){float d=mr*sqrtf((k+.7f)/K),an=k*2.39996323f;ox[k]=(int)lroundf(d*cosf(an));oy[k]=(int)lroundf(d*sinf(an));od[k]=sqrtf((float)(ox[k]*ox[k]+oy[k]*oy[k]));}
#pragma omp parallel for schedule(dynamic,8)
    for(int y=0;y<h;y++){float*R=oR+y*w,*G=oG+y*w,*B=oB+y*w,*N=oN+y*w;size_t o=(size_t)(y+HB)*hs+HB;const float*z=hZ+o,*c=hC+o;
      memcpy(R,hR+o,w*4);memcpy(G,hG+o,w*4);memcpy(B,hB+o,w*4);memset(N,0,w*4);
      for(int k=0;k<K;k++){long q=(long)oy[k]*hs+ox[k];const float*a=hR+o+q,*b=hG+o+q,*e=hB+o+q,*zs=hZ+o+q,*cs=hC+o+q;float d=od[k],it=1.f/(k+1);
#pragma omp simd
        for(int x=0;x<w;x++){float s=cs[x];int beh=zs[x]>z[x]*1.01f;s=beh?minf(s,c[x]*1.6f):s;float m=clampf(s-d+.6f,0.f,1.f);float n=1.f-m;
          R[x]+=m*a[x]+n*R[x]*it;G[x]+=m*b[x]+n*G[x]*it;B[x]+=m*e[x]+n*B[x]*it;N[x]+=(zs[x]<z[x]*.985f)?m:0.f;}}
      float it=1.f/(K+1);for(int x=0;x<w;x++){R[x]*=it;G[x]*=it;B[x]*=it;N[x]=clampf(N[x]*it*2.2f,0,1);}}
  }
  /* bloom at 1/8 */
  int bw=w/4,bh=h/4;float bth=p[5];
  for(int y=0;y<bh;y++)for(int x=0;x<bw;x++){float s[3]={0,0,0};for(int j=0;j<4;j++)for(int i=0;i<4;i++){size_t o=(size_t)(y*4+j+HB)*hs+HB+x*4+i;float r=hR[o]*ex,g=hG[o]*ex,b=hB[o]*ex;float l=maxf(r,maxf(g,b));float k=maxf(l-bth,0.f)/(l+1e-4f);k=minf(k,1.f)*minf(1.f,6.f/(l+1e-4f));s[0]+=r*k;s[1]+=g*k;s[2]+=b*k;}
    for(int c=0;c<3;c++)bl[c][y*bw+x]=s[c]/16;}
  float ba=p[4];if(ba>0)for(int c=0;c<3;c++){static float*cp=0;if(!cp)cp=FA(bw*bh);gaussH(bl[c],bt,bw,bh,bw/110.f);memcpy(cp,bl[c],bw*bh*4);gaussH(cp,bt,bw,bh,bw/22.f);for(int i=0;i<bw*bh;i++)bl[c][i]=.55f*bl[c][i]+.45f*cp[i];}
  /* tone LUT */
  static uint8_t dummy;(void)dummy;static float L[3][4100];static float key[8]={-1};float k2[7]={p[7],p[9],p[10],p[11],p[12],p[13],p[14]};
  if(memcmp(key,k2,28)){memcpy(key,k2,28);for(int c=0;c<3;c++)for(int i=0;i<4100;i++){float v=i/4095.f;v=v*v;/*linear*/v=v*k2[4+c]+k2[1+c]*(1-v)*(1-v);v=clampf(v,0,1);float s=v<=.0031308f?12.92f*v:1.055f*powf(v,1/2.4f)-.055f;
      float t=s;float sc=t*t*(3-2*t);t=t+(sc-t)*k2[0];L[c][i]=clampf(t,0,1)*255.f;}}
  static int8_t*NZ=0;if(!NZ){NZ=malloc(1<<20);uint32_t s=12345;for(int i=0;i<1<<20;i++){s=s*1664525u+1013904223u;int a=(s>>20)&255;s=s*1664525u+1013904223u;int b=(s>>20)&255;NZ[i]=(int8_t)((a+b)/2-128);}}
  uint32_t sd=(uint32_t)p[16];float gr=p[15]/64.f,vg=p[6],sat=p[8];
#pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++){
    const float*R=TG.r+(size_t)y*W,*G=TG.g+(size_t)y*W,*B=TG.b+(size_t)y*W,*Z=TG.z+(size_t)y*W;uint8_t*O=out+(size_t)y*W*3;
    float yy=(y+.5f)*.5f-.5f;int y0=(int)floorf(yy);float fy=yy-y0;int y1=y0+1;y0=y0<0?0:y0;y1=y1>=h?h-1:y1;
    float by=(y+.5f)/8.f-.5f;int j0=(int)floorf(by);float gy=by-j0;int j1=j0+1;j0=j0<0?0:(j0>=bh?bh-1:j0);j1=j1>=bh?bh-1:j1;
    const int8_t*nz=NZ+(((y*517u+sd*7919u)&1023)<<10);int nx=(sd*331+y*97)&1023;float vy=(y+.5f)/H*2-1;
    float ro[W+16],go[W+16],bo[W+16];
    static __thread float *UP=0;if(!UP)UP=FA(12*(W+64));float*D_[4]={UP,UP+(W+64),UP+2*(W+64),UP+3*(W+64)},*B_[3]={UP+4*(W+64),UP+5*(W+64),UP+6*(W+64)},*t_=UP+7*(W+64);
    if(dof){float*S_[4]={oR,oG,oB,oN};for(int c=0;c<4;c++){const float*a=S_[c]+y0*w,*b=S_[c]+y1*w;float*q=t_+1,*o=D_[c];for(int k=0;k<w;k++)q[k]=a[k]+(b[k]-a[k])*fy;q[-1]=q[0];q[w]=q[w-1];
#pragma omp simd
      for(int k=0;k<w;k++){o[2*k]=.25f*q[k-1]+.75f*q[k];o[2*k+1]=.75f*q[k]+.25f*q[k+1];}}}
    for(int c=0;c<3;c++){const float*a=bl[c]+j0*bw,*b=bl[c]+j1*bw;float*q=t_+1,*o=B_[c];for(int k=0;k<bw;k++)q[k]=(a[k]+(b[k]-a[k])*gy)*ba;q[-1]=q[0];q[bw]=q[bw-1];q[bw+1]=q[bw-1];
      for(int k=-1;k<bw;k++){float u=q[k],d=(q[k+1]-u)*.125f;for(int e=0;e<8;e++){int x=8*k+4+e;if(x>=0&&x<W+8)o[x]=u+d*(e+.5f);}}}
    const float*dr=D_[0],*dg=D_[1],*db=D_[2],*dn=D_[3],*lr=B_[0],*lg=B_[1],*lb=B_[2];const float dfz=fz;
#pragma omp simd
    for(int x=0;x<W;x++){
      float r=R[x],g=G[x],b=B[x];
      if(dof){float cc=minf(ds*fabsf(1.f-dfz/Z[x]),mr);float k=clampf((cc-.35f)/.9f,0.f,1.f);k=maxf(k,dn[x]);r+=(dr[x]-r)*k;g+=(dg[x]-g)*k;b+=(db[x]-b)*k;}
      float vx=(x+.5f)/W*2-1;float v2=vx*vx*.8f+vy*vy*.55f;float vv=ex*(1.f-vg*v2*v2*.75f-vg*v2*.12f);r*=vv;g*=vv;b*=vv;
      r+=lr[x];g+=lg[x];b+=lb[x];
      float lu=.2126f*r+.7152f*g+.0722f*b;r=maxf(lu+(r-lu)*sat,0.f);g=maxf(lu+(g-lu)*sat,0.f);b=maxf(lu+(b-lu)*sat,0.f);
      /* neutral tone map: keeps package colours true, rolls highlights off */
      float mn=minf(r,minf(g,b));float of=mn<.08f?mn-6.25f*mn*mn:.04f;r-=of;g-=of;b-=of;float pk=maxf(r,maxf(g,b));
      const float sc=.76f,dd=.24f;float np=pk<sc?pk:1.f-dd*dd/(pk+dd-sc);float kk=np/(pk+1e-7f);float q=pk<sc?0.f:1.f-1.f/(.15f*(pk-np)+1.f);r=r*kk+(np-r*kk)*q;g=g*kk+(np-g*kk)*q;b=b*kk+(np-b*kk)*q;
      ro[x]=r;go[x]=g;bo[x]=b;}
#pragma omp simd
    for(int x=0;x<W;x++){int a=(int)(sqrtf(clampf(ro[x],0,1))*4095.f+.5f),c=(int)(sqrtf(clampf(go[x],0,1))*4095.f+.5f),d=(int)(sqrtf(clampf(bo[x],0,1))*4095.f+.5f);ro[x]=L[0][a];go[x]=L[1][c];bo[x]=L[2][d];}
    /* last step before 8 bits: a fixed pattern of half a step, no moving grain */
    static int GM=-1;if(GM<0){const char*e=getenv("GRAIN");GM=e?atoi(e):0;}
    if(!GM)for(int x=0;x<W;x++){float q=.06711056f*x+.00583715f*y;q-=floorf(q);q*=52.9829189f;q-=floorf(q);const float n=q-.5f;float r=ro[x]+n+.5f,g=go[x]+n+.5f,b=bo[x]+n+.5f;O[3*x]=(uint8_t)clampf(r,0,255);O[3*x+1]=(uint8_t)clampf(g,0,255);O[3*x+2]=(uint8_t)clampf(b,0,255);}
    else for(int x=0;x<W;x++){float n=GM==2?0.f:nz[(x+nx)&1023]*gr;float r=ro[x]+n+.5f,g=go[x]+n+.5f,b=bo[x]+n+.5f;O[3*x]=(uint8_t)clampf(r,0,255);O[3*x+1]=(uint8_t)clampf(g,0,255);O[3*x+2]=(uint8_t)clampf(b,0,255);}
  }}
/* premultiplied RGBA8 sprite, affine, bilinear (with 2x box when minifying), clip rect, soft wipe along x */
EX void eng_blit(uint8_t*dst,int W,int H,const uint8_t*sp,int sw,int sh,const float*m/*dst->src 2x3*/,float alpha,const float*clip,const int*bb){
  int x0=bb[0]<0?0:bb[0],y0=bb[1]<0?0:bb[1],x1=bb[2]>W?W:bb[2],y1=bb[3]>H?H:bb[3];
  for(int y=y0;y<y1;y++){uint8_t*o=dst+((size_t)y*W+x0)*3;
    for(int x=x0;x<x1;x++,o+=3){
      float fx=x+.5f,fy=y+.5f;float ca=clampf(minf(minf(fx-clip[0],clip[2]-fx)/clip[4],minf(fy-clip[1],clip[3]-fy)/clip[5])+.5f,0,1);if(ca<=0)continue;
      float u=m[0]*fx+m[1]*fy+m[2]-.5f,v=m[3]*fx+m[4]*fy+m[5]-.5f;if(u<=-1||v<=-1||u>=sw||v>=sh)continue;
      int iu=(int)floorf(u),iv=(int)floorf(v);float du=u-iu,dv=v-iv;float c[4]={0,0,0,0};
      for(int j=0;j<2;j++)for(int i=0;i<2;i++){int a=iu+i,b=iv+j;if(a<0||b<0||a>=sw||b>=sh)continue;float w=(i?du:1-du)*(j?dv:1-dv);const uint8_t*s=sp+((size_t)b*sw+a)*4;for(int k=0;k<4;k++)c[k]+=w*s[k];}
      float al_=alpha*ca;if(c[3]*al_<.3f)continue;float ia=1-c[3]*al_/255.f;for(int k=0;k<3;k++)o[k]=(uint8_t)clampf(o[k]*ia+c[k]*al_+.5f,0,255);
    }}}

/* ---------------- baker ---------------- */
typedef struct{float lo[3],hi[3];int l,r,f,n;}Node;static Node*BN;static int nbn;static int*BI;static float*BT;/* v0,e1,e2 */static float*BC;
static float *bLo,*bHi;
static void bfit(Node*n){for(int k=0;k<3;k++){n->lo[k]=1e9;n->hi[k]=-1e9;}for(int i=n->f;i<n->f+n->n;i++){int t=BI[i];for(int k=0;k<3;k++){n->lo[k]=minf(n->lo[k],bLo[3*t+k]);n->hi[k]=maxf(n->hi[k],bHi[3*t+k]);}}}
static void bsplit(int ni){Node*n=&BN[ni];if(n->n<=3)return;float clo[3]={1e9,1e9,1e9},chi[3]={-1e9,-1e9,-1e9};for(int i=n->f;i<n->f+n->n;i++)for(int k=0;k<3;k++){float c=BC[3*BI[i]+k];clo[k]=minf(clo[k],c);chi[k]=maxf(chi[k],c);}
  float best=1e30;int ba=-1,bb=0;
  for(int a=0;a<3;a++){float ext=chi[a]-clo[a];if(ext<1e-6f)continue;int cnt[12]={0};float lo[12][3],hi[12][3];for(int b=0;b<12;b++)for(int k=0;k<3;k++){lo[b][k]=1e9;hi[b][k]=-1e9;}
    for(int i=n->f;i<n->f+n->n;i++){int t=BI[i];int b=(int)(12*(BC[3*t+a]-clo[a])/ext);if(b>11)b=11;cnt[b]++;for(int k=0;k<3;k++){lo[b][k]=minf(lo[b][k],bLo[3*t+k]);hi[b][k]=maxf(hi[b][k],bHi[3*t+k]);}}
    for(int s=1;s<12;s++){float l1[3]={1e9,1e9,1e9},h1[3]={-1e9,-1e9,-1e9},l2[3]={1e9,1e9,1e9},h2[3]={-1e9,-1e9,-1e9};int c1=0,c2=0;for(int b=0;b<12;b++){float*l=b<s?l1:l2,*h=b<s?h1:h2;if(b<s)c1+=cnt[b];else c2+=cnt[b];for(int k=0;k<3;k++){l[k]=minf(l[k],lo[b][k]);h[k]=maxf(h[k],hi[b][k]);}}
      if(!c1||!c2)continue;float d1[3],d2[3];for(int k=0;k<3;k++){d1[k]=h1[k]-l1[k];d2[k]=h2[k]-l2[k];}float c=c1*(d1[0]*d1[1]+d1[1]*d1[2]+d1[2]*d1[0])+c2*(d2[0]*d2[1]+d2[1]*d2[2]+d2[2]*d2[0]);if(c<best){best=c;ba=a;bb=s;}}}
  if(ba<0)return;float ext=chi[ba]-clo[ba];int i=n->f,j=n->f+n->n-1;while(i<=j){int b=(int)(12*(BC[3*BI[i]+ba]-clo[ba])/ext);if(b>11)b=11;if(b<bb)i++;else{int t=BI[i];BI[i]=BI[j];BI[j]=t;j--;}}
  int nl=i-n->f;if(nl==0||nl==n->n)return;int L=nbn++,Rr=nbn++;BN[L].f=n->f;BN[L].n=nl;BN[Rr].f=i;BN[Rr].n=n->n-nl;n->l=L;n->r=Rr;n->n=0;bfit(&BN[L]);bfit(&BN[Rr]);bsplit(L);bsplit(Rr);}
static const float*bkP;static const int*bkT;static int bkn;
EX void bvh_build(int nt,const float*P,const int*T,const uint8_t*cast){
  if(BN){free(BN);free(BI);free(BT);free(BC);free(bLo);free(bHi);}BN=malloc(sizeof(Node)*(2*nt+4));BI=malloc(4*(nt+1));BT=malloc(36*(nt+1));BC=malloc(12*(nt+1));bLo=malloc(12*(nt+1));bHi=malloc(12*(nt+1));
  int n=0;bkP=P;bkT=T;bkn=nt;for(int t=0;t<nt;t++){const float*a=P+3*T[3*t],*b=P+3*T[3*t+1],*c=P+3*T[3*t+2];for(int k=0;k<3;k++){BT[9*t+k]=a[k];BT[9*t+3+k]=b[k]-a[k];BT[9*t+6+k]=c[k]-a[k];bLo[3*t+k]=minf(a[k],minf(b[k],c[k]))-1e-5f;bHi[3*t+k]=maxf(a[k],maxf(b[k],c[k]))+1e-5f;BC[3*t+k]=(bLo[3*t+k]+bHi[3*t+k])*.5f;}if(cast[t])BI[n++]=t;}
  nbn=1;BN[0].f=0;BN[0].n=n;BN[0].l=BN[0].r=0;bfit(&BN[0]);if(n)bsplit(0);else{BN[0].n=-1;BN[0].l=BN[0].r=-1;}}
static int hit(const float*o,const float*d,float tmax,int any,float*th,float*uu,float*vv,int*bf){
  float id[3];for(int k=0;k<3;k++)id[k]=1.f/(fabsf(d[k])<1e-9f?(d[k]<0?-1e-9f:1e-9f):d[k]);int st[96],sp=0,best=-1;st[sp++]=0;
  while(sp){Node*n=&BN[st[--sp]];if(n->n<0)continue;float t0=1e-4f,t1=tmax;for(int k=0;k<3;k++){float a=(n->lo[k]-o[k])*id[k],b=(n->hi[k]-o[k])*id[k];float mi=minf(a,b),ma=maxf(a,b);t0=maxf(t0,mi);t1=minf(t1,ma);}if(t0>t1)continue;
    if(n->n){for(int i=n->f;i<n->f+n->n;i++){int t=BI[i];const float*q=BT+9*t,*e1=q+3,*e2=q+6;float px=d[1]*e2[2]-d[2]*e2[1],py=d[2]*e2[0]-d[0]*e2[2],pz=d[0]*e2[1]-d[1]*e2[0];float det=e1[0]*px+e1[1]*py+e1[2]*pz;if(fabsf(det)<1e-14f)continue;float inv=1/det;float s[3]={o[0]-q[0],o[1]-q[1],o[2]-q[2]};float u=(s[0]*px+s[1]*py+s[2]*pz)*inv;if(u<0||u>1)continue;float qx=s[1]*e1[2]-s[2]*e1[1],qy=s[2]*e1[0]-s[0]*e1[2],qz=s[0]*e1[1]-s[1]*e1[0];float v=(d[0]*qx+d[1]*qy+d[2]*qz)*inv;if(v<0||u+v>1)continue;float tt=(e2[0]*qx+e2[1]*qy+e2[2]*qz)*inv;if(tt>1e-4f&&tt<tmax){if(any)return t;tmax=tt;best=t;*uu=u;*vv=v;*bf=det<0;}}}
    else{Node*a=&BN[n->l],*b=&BN[n->r];int ax=0;float m=0;for(int k=0;k<3;k++){float g=fabsf(a->lo[k]+a->hi[k]-b->lo[k]-b->hi[k]);if(g>m){m=g;ax=k;}}int af=(d[ax]>0)==((a->lo[ax]+a->hi[ax])<(b->lo[ax]+b->hi[ax]));if(af){st[sp++]=n->r;st[sp++]=n->l;}else{st[sp++]=n->l;st[sp++]=n->r;}}}
  *th=tmax;return best;}
/* light: c3 u3 v3 rgb3 group two  (14 floats) ; sky: zenith3 horizon3 ground3 group nlobes then lobes {dir3 cosw soft rgb3} */
static void skyf(const float*sk,const float*d,float*o){float y=d[1];float k=y>0?powf(y,.6f):powf(-y,.5f);const float*a=sk+3,*b=y>0?sk:sk+6;for(int c=0;c<3;c++)o[c]=a[c]+(b[c]-a[c])*k;int n=(int)sk[10];for(int i=0;i<n;i++){const float*l=sk+11+8*i;float q=l[0]*d[0]+l[1]*d[1]+l[2]*d[2];float w=clampf((q-l[3])/l[4],0,1);w=w*w*(3-2*w);for(int c=0;c<3;c++)o[c]+=w*l[5+c];}}
static void frame3(const float*n,float*t,float*b){float s=n[2]>=0?1.f:-1.f,a=-1.f/(s+n[2]),c=n[0]*n[1]*a;t[0]=1+s*n[0]*n[0]*a;t[1]=s*c;t[2]=-s*n[0];b[0]=c;b[1]=s+n[1]*n[1]*a;b[2]=-n[1];}
static float ham(int i){uint32_t b=i;b=(b<<16)|(b>>16);b=((b&0x55555555)<<1)|((b&0xAAAAAAAA)>>1);b=((b&0x33333333)<<2)|((b&0xCCCCCCCC)>>2);b=((b&0x0F0F0F0F)<<4)|((b&0xF0F0F0F0)>>4);b=((b&0x00FF00FF)<<8)|((b&0xFF00FF00)>>8);return b*2.3283064365386963e-10f;}
static void direct(const float*o,const float*n,int nl,const float*L,int ns,int G,float*I){
  for(int l=0;l<nl;l++){const float*q=L+14*l;const float*c=q,*u=q+3,*v=q+6;float ln[3]={u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]};float ar=sqrtf(ln[0]*ln[0]+ln[1]*ln[1]+ln[2]*ln[2]);for(int k=0;k<3;k++)ln[k]/=ar;ar*=4;int g=(int)q[12],two=(int)q[13];
    float dc[3]={c[0]-o[0],c[1]-o[1],c[2]-o[2]};float d2=dc[0]*dc[0]+dc[1]*dc[1]+dc[2]*dc[2];float pw=ar*maxf(q[9],maxf(q[10],q[11]))/(3.14159f*d2+.01f);if(pw<.0006f)continue;
    int N=ns;if(d2>9*ar+9)N=ns/4>4?ns/4:4;int gu=(int)(sqrtf(N)+.5f);float ul=sqrtf(u[0]*u[0]+u[1]*u[1]+u[2]*u[2]),vl=sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);int nu=(int)clampf(gu*sqrtf(ul/vl)+.5f,1,N),nv=(int)clampf((float)N/nu+.5f,1,N);float acc=0;
    for(int i=0;i<nu;i++)for(int j=0;j<nv;j++){float a=(i+.5f)/nu*2-1,b=(j+.5f)/nv*2-1;float d[3];for(int k=0;k<3;k++)d[k]=c[k]+a*u[k]+b*v[k]-o[k];float r2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2],r=sqrtf(r2);for(int k=0;k<3;k++)d[k]/=r;float cs=n?d[0]*n[0]+d[1]*n[1]+d[2]*n[2]:1;float cl=-(d[0]*ln[0]+d[1]*ln[1]+d[2]*ln[2]);if(two)cl=fabsf(cl);if(cs<=0||cl<=0)continue;float t,uu,vv;int bf;if(hit(o,d,r-3e-3f,1,&t,&uu,&vv,&bf)>=0)continue;acc+=cs*cl/(r2+1e-4f);}
    acc*=ar/(nu*nv)/3.14159265f;for(int k=0;k<3;k++)I[g*3+k]+=acc*q[9+k];}}
EX void bake(int nv,const float*N,const float*alb,const float*emi,int nl,const float*L,const float*sky,int G,int nh,int ns,int passes,float*out){
  float*cur=calloc((size_t)nv*G*3,4),*dir=calloc((size_t)nv*G*3,4);int sg=(int)sky[9];
#pragma omp parallel for schedule(dynamic,256)
  for(int i=0;i<nv;i++){const float*n=N+3*i;float o[3];for(int k=0;k<3;k++)o[k]=bkP[3*i+k]+n[k]*2.5e-3f;direct(o,n,nl,L,ns,G,dir+(size_t)i*G*3);}
  memcpy(cur,dir,(size_t)nv*G*12);
  for(int p=0;p<passes;p++){float*nx=malloc((size_t)nv*G*12);
#pragma omp parallel for schedule(dynamic,128)
    for(int i=0;i<nv;i++){const float*n=N+3*i;float o[3],t[3],b[3];for(int k=0;k<3;k++)o[k]=bkP[3*i+k]+n[k]*2.5e-3f;frame3(n,t,b);float I[NG*3]={0};
      for(int s=0;s<nh;s++){float r=sqrtf((s+.5f)/nh),a=6.2831853f*ham(s);float x=r*cosf(a),y=r*sinf(a),z=sqrtf(maxf(0,1-r*r));float d[3];for(int k=0;k<3;k++)d[k]=x*t[k]+y*b[k]+z*n[k];float th,u,v;int bf;int h=hit(o,d,1e4f,0,&th,&u,&v,&bf);
        if(h<0){float c[3];skyf(sky,d,c);for(int k=0;k<3;k++)I[sg*3+k]+=c[k];}else if(!bf){const int*q=bkT+3*h;float w=1-u-v;for(int g=0;g<G;g++)for(int k=0;k<3;k++)I[g*3+k]+=alb[3*h+k]*(w*cur[((size_t)q[0]*G+g)*3+k]+u*cur[((size_t)q[1]*G+g)*3+k]+v*cur[((size_t)q[2]*G+g)*3+k]);int eg=(int)emi[4*h+3];for(int k=0;k<3;k++)I[eg*3+k]+=emi[4*h+k];}}
      for(int k=0;k<G*3;k++)nx[(size_t)i*G*3+k]=dir[(size_t)i*G*3+k]+I[k]/nh;}
    free(cur);cur=nx;}
  memcpy(out,cur,(size_t)nv*G*12);free(cur);free(dir);}
/* radiance along a ray per group (used by probes and env maps) */
static void rad(const float*o,const float*d,const float*alb,const float*emi,const float*I,int nl,const float*L,const float*sky,int G,float*c){
  float th=1e4f,u,v;int bf;int h=hit(o,d,1e4f,0,&th,&u,&v,&bf);if(h<0)th=1e4f;
  for(int l=0;l<nl;l++){const float*q=L+14*l,*U=q+3,*V=q+6;float ln[3]={U[1]*V[2]-U[2]*V[1],U[2]*V[0]-U[0]*V[2],U[0]*V[1]-U[1]*V[0]};float dn=d[0]*ln[0]+d[1]*ln[1]+d[2]*ln[2];if(fabsf(dn)<1e-9f)continue;if(dn>0&&!q[13])continue;float t=((q[0]-o[0])*ln[0]+(q[1]-o[1])*ln[1]+(q[2]-o[2])*ln[2])/dn;if(t<=1e-3f||t>th+5e-3f)continue;float p[3];for(int k=0;k<3;k++)p[k]=o[k]+t*d[k]-q[k];float uu=(p[0]*U[0]+p[1]*U[1]+p[2]*U[2])/(U[0]*U[0]+U[1]*U[1]+U[2]*U[2]),vv=(p[0]*V[0]+p[1]*V[1]+p[2]*V[2])/(V[0]*V[0]+V[1]*V[1]+V[2]*V[2]);if(fabsf(uu)>1||fabsf(vv)>1)continue;for(int k=0;k<3;k++)c[(int)q[12]*3+k]+=q[9+k];return;}
  if(h<0){float s[3];skyf(sky,d,s);for(int k=0;k<3;k++)c[(int)sky[9]*3+k]+=s[k];}
  else if(!bf){const int*q=bkT+3*h;float w=1-u-v;for(int g=0;g<G;g++)for(int k=0;k<3;k++)c[g*3+k]+=alb[3*h+k]*(w*I[((size_t)q[0]*G+g)*3+k]+u*I[((size_t)q[1]*G+g)*3+k]+v*I[((size_t)q[2]*G+g)*3+k]);int eg=(int)emi[4*h+3];for(int k=0;k<3;k++)c[eg*3+k]+=emi[4*h+k];}}
EX void probes(int np,const float*P,const float*alb,const float*emi,const float*I,int nl,const float*L,const float*sky,int G,int ns,float*out/*np*G*27*/){
#pragma omp parallel for schedule(dynamic,2)
  for(int i=0;i<np;i++){float S[NG][9][3];memset(S,0,sizeof S);
    for(int s=0;s<ns;s++){float z=1-2*(s+.5f)/ns,r=sqrtf(1-z*z),a=6.2831853f*ham(s);float d[3]={r*cosf(a),z,r*sinf(a)};float c[NG*3]={0};rad(P+3*i,d,alb,emi,I,nl,L,sky,G,c);
      float x=d[0],y=d[1],w=d[2];float Y[9]={.282095f,.488603f*y,.488603f*w,.488603f*x,1.092548f*x*y,1.092548f*y*w,.315392f*(3*w*w-1),1.092548f*x*w,.546274f*(x*x-y*y)};
      for(int g=0;g<G;g++)for(int k=0;k<9;k++)for(int q=0;q<3;q++)S[g][k][q]+=Y[k]*c[g*3+q];}
    /* convolve with cosine /pi and fold the basis constants so the shader evaluates plain polynomials */
    static const float A[9]={1,2.f/3,2.f/3,2.f/3,.25f,.25f,.25f,.25f,.25f},K[9]={.282095f,.488603f,.488603f,.488603f,1.092548f,1.092548f,.315392f,1.092548f,.546274f};
    for(int g=0;g<G;g++)for(int k=0;k<9;k++)for(int q=0;q<3;q++)out[(((size_t)i*G+g)*9+k)*3+q]=S[g][k][q]*4*3.14159265f/ns*A[k]*K[k];}}
static void octdir(float u,float v,float*d){float x=u*2-1,z=v*2-1,y=1-fabsf(x)-fabsf(z);if(y<0){float a=(1-fabsf(z))*(x<0?-1:1),b=(1-fabsf(x))*(z<0?-1:1);x=a;z=b;}float l=1/sqrtf(x*x+y*y+z*z);d[0]=x*l;d[1]=y*l;d[2]=z*l;}
EX void envmap(const float*pos,const float*alb,const float*emi,const float*I,int nl,const float*L,const float*sky,int G,const float*gain,float*out/*EL*ES*ES*3*/){
#pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<ES;y++)for(int x=0;x<ES;x++){float a[3]={0,0,0};for(int s=0;s<4;s++){float d[3];octdir((x+.25f+.5f*(s&1))/ES,(y+.25f+.5f*(s>>1))/ES,d);float c[NG*3]={0};rad(pos,d,alb,emi,I,nl,L,sky,G,c);for(int g=0;g<G;g++)for(int k=0;k<3;k++)a[k]+=c[g*3+k]*gain[g];}for(int k=0;k<3;k++)out[(y*ES+x)*3+k]=a[k]*.25f;}
  static const float cone[EL]={0,.05f,.12f,.25f,.45f,.75f};
  for(int l=1;l<EL;l++){float*o=out+(size_t)l*ES*ES*3;
#pragma omp parallel for schedule(dynamic,4)
    for(int y=0;y<ES;y++)for(int x=0;x<ES;x++){float n[3],t[3],b[3];octdir((x+.5f)/ES,(y+.5f)/ES,n);frame3(n,t,b);float a[3]={0,0,0},sw=0;int NS=160;
      for(int s=0;s<NS;s++){float r=cone[l]*sqrtf((s+.5f)/NS)*1.5f,an=6.2831853f*ham(s);float w=expf(-(r*r)/(cone[l]*cone[l]));float d[3];for(int k=0;k<3;k++)d[k]=n[k]+r*(cosf(an)*t[k]+sinf(an)*b[k]);
        float q=1/(fabsf(d[0])+fabsf(d[1])+fabsf(d[2]));float u=d[0]*q,v=d[2]*q;if(d[1]<0){float a_=(1-fabsf(v))*(u<0?-1:1),b_=(1-fabsf(u))*(v<0?-1:1);u=a_;v=b_;}int xi=(int)clampf((u*.5f+.5f)*ES,0,ES-1),yi=(int)clampf((v*.5f+.5f)*ES,0,ES-1);for(int k=0;k<3;k++)a[k]+=w*minf(out[(yi*ES+xi)*3+k],14.f);sw+=w;}
      for(int k=0;k<3;k++)o[(y*ES+x)*3+k]=a[k]/sw;}}}
EX void bake_ao(int nv,const float*P,const float*N,int ground,float gy,int nr,float rmax,float*out){
#pragma omp parallel for schedule(dynamic,64)
  for(int i=0;i<nv;i++){const float*n=N+3*i;float o[3],t[3],b[3];for(int k=0;k<3;k++)o[k]=P[3*i+k]+n[k]*2e-3f;frame3(n,t,b);float a=0;for(int s=0;s<nr;s++){float r=sqrtf((s+.5f)/nr),an=6.2831853f*ham(s);float x=r*cosf(an),y=r*sinf(an),z=sqrtf(maxf(0,1-r*r));float d[3];for(int k=0;k<3;k++)d[k]=x*t[k]+y*b[k]+z*n[k];float th,u,v;int bf;float vis=1;if(hit(o,d,rmax,0,&th,&u,&v,&bf)>=0)vis=.12f;else if(ground&&d[1]<0){float q=(gy-o[1])/d[1];vis=q<.6f?.45f+.55f*clampf(q/.6f,0,1):1;}a+=vis;}out[i]=a/nr;}}
EX void eng_threads(int n){omp_set_num_threads(n);}
/* camera motion blur from depth: one render instead of 2..9. c = camera the picture was drawn with, a/b = camera at shutter open/close */
EX void eng_mblur(const uint8_t*in,uint8_t*out,const float*cc,const float*ca,const float*cb,float maxlen){
  const int W=W0,H=H0;const Cam*C=(const Cam*)cc,*K[2]={(const Cam*)ca,(const Cam*)cb};
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++){
    static __thread float*V=0;if(!V)V=FA(4*W);const float*Z=TG.z+(size_t)y*W;float v_=(C->cy-(y+.5f))/C->fy;
    for(int q=0;q<2;q++){const Cam*k=K[q];float e[3],A[3],B[3],D[3];
      const float*ax[3]={k->rt,k->up,k->fw};for(int j=0;j<3;j++)e[j]=C->eye[j]-k->eye[j];
      for(int j=0;j<3;j++){const float*n=ax[j];D[j]=n[0]*e[0]+n[1]*e[1]+n[2]*e[2];A[j]=0;B[j]=0;for(int i=0;i<3;i++){A[j]+=n[i]*C->rt[i];B[j]+=n[i]*(C->fw[i]+C->up[i]*v_);}}
      float*VX=V+q*2*W,*VY=VX+W;
#pragma omp simd
      for(int x=0;x<W;x++){float z=Z[x],u=(x+.5f-C->cx)/C->fx;float X=(A[0]*u+B[0])*z+D[0],Y=(A[1]*u+B[1])*z+D[1],F=(A[2]*u+B[2])*z+D[2];F=F>.01f?F:.01f;VX[x]=k->cx+k->fx*X/F;VY[x]=k->cy-k->fy*Y/F;}}
    const float*X0=V,*Y0=V+W,*X1=V+2*W,*Y1=V+3*W;uint8_t*o=out+(size_t)y*W*3;const uint8_t*s=in+(size_t)y*W*3;
    for(int x=0;x<W;x++,o+=3,s+=3){float dx=X1[x]-X0[x],dy=Y1[x]-Y0[x],l=sqrtf(dx*dx+dy*dy);
      if(l<1.f){o[0]=s[0];o[1]=s[1];o[2]=s[2];continue;}
      if(l>maxlen){dx*=maxlen/l;dy*=maxlen/l;l=maxlen;}
      int n=(int)(l*.6f)+2;if(n>24)n=24;float in_=1.f/n;int fx=(int)(dx*in_*65536),fy=(int)(dy*in_*65536);
      int px=(int)((x+.5f-dx*.5f*(1-in_))*65536),py=(int)((y+.5f-dy*.5f*(1-in_))*65536);unsigned r=n/2,g=n/2,b=n/2;
      for(int i=0;i<n;i++,px+=fx,py+=fy){int a=px>>16,c=py>>16;a=a<0?0:a>=W?W-1:a;c=c<0?0:c>=H?H-1:c;const uint8_t*p=in+((size_t)c*W+a)*3;r+=p[0];g+=p[1];b+=p[2];}
      o[0]=r/n;o[1]=g/n;o[2]=b/n;}
  }}
EX void eng_lut(const uint8_t*in,uint8_t*out,const uint8_t*L){ /* 64^3 colour table, trilinear on tetrahedra */
#pragma omp parallel for schedule(static)
  for(int y=0;y<H0;y++){const uint8_t*s=in+(size_t)y*W0*3;uint8_t*o=out+(size_t)y*W0*3;
    for(int x=0;x<W0;x++,s+=3,o+=3){int f[3],i[3];for(int c=0;c<3;c++){int v=s[c]*2-3;if(v<0)v=0;if(v>503)v=503;i[c]=v>>3;f[c]=v&7;}
      const uint8_t*p=L+((i[0]*64+i[1])*64+i[2])*3;static const int st[3]={64*64*3,64*3,3};
      int a=0,b=1,d=2,t;if(f[a]<f[b]){t=a;a=b;b=t;}if(f[b]<f[d]){t=b;b=d;d=t;}if(f[a]<f[b]){t=a;a=b;b=t;}
      const uint8_t*q1=p+st[a],*q2=q1+st[b],*q3=q2+st[d];for(int c=0;c<3;c++)o[c]=(p[c]*(8-f[a])+q1[c]*(f[a]-f[b])+q2[c]*(f[b]-f[d])+q3[c]*f[d]+4)>>3;}}
}

EX void eng_line(uint8_t*im,float amt,float fx,const float*tint){const int W=W0,H=H0;const int M=3;static float*Q=0;if(!Q)Q=FA((size_t)W*H+64);const float sc=fx*(1.f/1100.f);
#pragma omp parallel
  {
#pragma omp for schedule(static)
  for(int y=0;y<H;y++){const float*Z=TG.z+(size_t)y*W;float*q=Q+(size_t)y*W;
#pragma omp simd
    for(int x=0;x<W;x++)q[x]=1.f/Z[x];}
#pragma omp for schedule(static)
  for(int y=M;y<H-M;y++){const float*Z=TG.z+(size_t)y*W;const float*I=Q+(size_t)y*W;uint8_t*o=im+(size_t)y*W*3;static __thread float*K=0;if(!K)K=FA(W+64);
#pragma omp simd
    for(int x=M;x<W-M;x++){float z=Z[x],c=2*I[x],u=z*sc;
      float e1=maxf(fabsf(I[x-1]+I[x+1]-c),fabsf(I[x-W]+I[x+W]-c))*u,e2=maxf(fabsf(I[x-2]+I[x+2]-c),fabsf(I[x-2*W]+I[x+2*W]-c))*u*.5f,e3=maxf(fabsf(I[x-3]+I[x+3]-c),fabsf(I[x-3*W]+I[x+3*W]-c))*u*(1.f/3.f);
      float a=clampf((e1-.0045f)*160.f,0,1)*(z<14.f?1.f:.55f),b=clampf((e2-.0045f)*160.f,0,1)*clampf((3.6f-z)*.9f,0,1),d=clampf((e3-.0045f)*160.f,0,1)*clampf((1.7f-z)*1.4f,0,1);
      float f=clampf((60.f-z)*.02f,.15f,1.f);f=z>200.f?0.f:f;K[x]=maxf(a,maxf(b,d))*amt*f;}
    for(int x=M;x<W-M;x++){float k=K[x];if(k<.004f)continue;for(int c=0;c<3;c++){float r=o[3*x+c];o[3*x+c]=(uint8_t)(r*(1-k)+(r*.22f+tint[c]*.55f)*k);}}}
  }}
EX void eng_ink(uint8_t*im,float amt){const int W=W0,H=H0;const int D=1; /* a thin pen line, not a marker */
#pragma omp parallel for schedule(static)
  for(int y=D;y<H-D;y++){const float*Z=TG.z+(size_t)y*W;uint8_t*o=im+(size_t)y*W*3;
#pragma omp simd
    for(int x=D;x<W-D;x++){float c=1.f/Z[x],z=Z[x];float a=fabsf(1.f/Z[x-D]+1.f/Z[x+D]-2*c),b=fabsf(1.f/Z[x-D*W]+1.f/Z[x+D*W]-2*c);float e=(a>b?a:b)*z;float k=(e-.007f)*60.f;k=k<0?0:k>1?1:k;{float q=(34.f-z)*.08f;q=q<0?0:q>1?1:q;k=1-k*amt*q;}
      float w_=(1-k);o[3*x]=o[3*x]+(150.f-o[3*x])*w_*(o[3*x]<150);o[3*x+1]=o[3*x+1]+(176.f-o[3*x+1])*w_*(o[3*x+1]<176);o[3*x+2]=o[3*x+2]+(205.f-o[3*x+2])*w_*(o[3*x+2]<205);}}}

/* searchlight: a hard round pool of light on the real 3-D surface, night outside it, and the beam itself as a clean wedge.
   L: lamp3 axis3 cosA soft k dim3 warm3 ; poly: n convex points (x,y) of the beam on screen ; beam strength */
EX void eng_spot(uint8_t*im,const float*cc,const float*L,int n,const float*Q,float beam){const int W=W0,H=H0;const Cam*C=(const Cam*)cc;const float k=L[8];
#pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++){const float*Z=TG.z+(size_t)y*W;uint8_t*o=im+(size_t)y*W*3;float v=(C->cy-(y+.5f))/C->fy;
    float x0=1e9f,x1=-1e9f,yy=y+.5f;for(int i=0;i<n;i++){const float*p=Q+2*i,*q=Q+2*((i+1)%n);if((p[1]<=yy)!=(q[1]<=yy)){float x=p[0]+(q[0]-p[0])*(yy-p[1])/(q[1]-p[1]);if(x<x0)x0=x;if(x>x1)x1=x;}}
    float bx=C->fw[0]+C->up[0]*v,by=C->fw[1]+C->up[1]*v,bz=C->fw[2]+C->up[2]*v;
#pragma omp simd
    for(int x=0;x<W;x++){float u=(x+.5f-C->cx)/C->fx,z=Z[x];float dx=C->eye[0]+(bx+C->rt[0]*u)*z-L[0],dy=C->eye[1]+(by+C->rt[1]*u)*z-L[1],dz=C->eye[2]+(bz+C->rt[2]*u)*z-L[2];
      float c=(dx*L[3]+dy*L[4]+dz*L[5])/sqrtf(dx*dx+dy*dy+dz*dz+1e-9f);float m=(c-L[6])/L[7];m=m<0?0:m>1?1:m;m=m*m*(3-2*m);m=z>900.f?0.f:m;
      float b=minf(x+1.f-x0,x1-x);b=b<0?0:b>1?1:b;b*=beam*k*(1-m);
      for(int q=0;q<3;q++){float d=L[9+q]+(L[12+q]-L[9+q])*m;d=1+(d-1)*k;float r=o[3*x+q]*d;r+=(255.f*(q==0?1.f:q==1?.86f:.50f)-r)*b;o[3*x+q]=(uint8_t)(r>255.f?255.f:r);}
    }}}

/* hard light without a second render: a pixel is lit when its true 3-D place lies inside all n planes. st: stripe axis3 period duty(0=none) ; L: dim3 warm3 zmax soft */
EX void eng_cut(uint8_t*im,const float*cc,int n,const float*Q,const float*st,const float*L){const int W=W0,H=H0;const Cam*C=(const Cam*)cc;const float sf=1.f/L[7];
#pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++){const float*Z=TG.z+(size_t)y*W;uint8_t*o=im+(size_t)y*W*3;float v=(C->cy-(y+.5f))/C->fy;float bx=C->fw[0]+C->up[0]*v,by=C->fw[1]+C->up[1]*v,bz=C->fw[2]+C->up[2]*v;
#pragma omp simd
    for(int x=0;x<W;x++){float u=(x+.5f-C->cx)/C->fx,z=Z[x];float X=C->eye[0]+(bx+C->rt[0]*u)*z,Y=C->eye[1]+(by+C->rt[1]*u)*z,T=C->eye[2]+(bz+C->rt[2]*u)*z;float m=1.f;
      for(int i=0;i<n;i++){float d=(X*Q[4*i]+Y*Q[4*i+1]+T*Q[4*i+2]-Q[4*i+3])*sf+.5f;d=d<0?0:d>1?1:d;m=m<d?m:d;}
      if(st[4]>0){float q=(X*st[0]+Y*st[1]+T*st[2])/st[3];q=q-floorf(q);float d=(st[4]-q)*st[3]*sf+.5f;d=d<0?0:d>1?1:d;m*=d;}
      float far_=z>L[6]?1.f:0.f;float hk=1.f-L[8]*(1.f-m)*hatchf(X,Y,T,z,C->fx);for(int q=0;q<3;q++){float k=L[q]+(L[3+q]-L[q])*m;k=k*hk;k=k+(1-k)*far_;float r=o[3*x+q]*k;o[3*x+q]=(uint8_t)(r>255.f?255.f:r);}}}}

/* the sky, by direction: never ends, whatever the lens looks at. L: 256 colours from the horizon (0) to straight up (255), by the sine of the height */
EX void eng_skyfill(uint8_t*im,const float*cc,const float*L){const int W=W0,H=H0;const Cam*C=(const Cam*)cc;
#pragma omp parallel for schedule(static)
  for(int y=0;y<H;y++){const float*Z=TG.z+(size_t)y*W;uint8_t*o=im+(size_t)y*W*3;float v=(C->cy-(y+.5f))/C->fy;float by=C->fw[1]+C->up[1]*v,bx=C->fw[0]+C->up[0]*v,bz=C->fw[2]+C->up[2]*v;
    for(int x=0;x<W;x++){if(Z[x]<900.f)continue;float u=(x+.5f-C->cx)/C->fx;float X=bx+C->rt[0]*u,Y=by+C->rt[1]*u,T=bz+C->rt[2]*u;float s=Y/sqrtf(X*X+Y*Y+T*T);s=s<0?0:s>1?1:s;s=s*255.f;int i=(int)s;if(i>254)i=254;float f=s-i;float d=((x*7+y*3)&3)*.25f-.375f;for(int c=0;c<3;c++){float q=L[3*i+c]+(L[3*i+3+c]-L[3*i+c])*f+d;o[3*x+c]=(uint8_t)(q<0?0:q>255?255:q);}}}
}
