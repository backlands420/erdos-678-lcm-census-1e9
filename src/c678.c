/* Erdos #678 census: for k=3..30 count n in [0,N-k] with some m, n+k<=m<=N,
   lcm(n+1..n+k) > lcm(m+1..m+k+1).  Downward sweep, running minimum, O(1) memory.
   Logs in long double; pairs closer than 1e-12 are written to ties.txt for exact recheck. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define KMIN 3
#define KMAX 30
typedef long double ld;
int main(int argc,char**argv){
  long N=atol(argv[1]);
  static const int P[10]={2,3,5,7,11,13,17,19,23,29};
  ld lp[10]; for(int i=0;i<10;i++) lp[i]=logl(P[i]);
  static ld ring[64][32]; static long ringx[64];
  ld mn[32]; long am[32]; long cnt[32]={0},fn[32],fm[32],ln_[32],ties=0;
  for(int k=0;k<32;k++){mn[k]=HUGE_VALL;fn[k]=fm[k]=ln_[k]=-1;am[k]=-1;}
  FILE*T=fopen("ties.txt","w");
  for(long x=N;x>=0;x--){
    /* L[j]=log lcm(x+1..x+j), j=1..31 */
    ld *L=ring[x&63]; ringx[x&63]=x;
    int mv[10]={0}; ld s=0;
    for(int j=1;j<=KMAX+1;j++){
      unsigned long e=x+j, t=e; ld g=0;
      for(int i=0;i<10;i++){
        int p=P[i]; if(p>=e+1) break; 
        int v=0;
        if(p==2){v=__builtin_ctzl(t); t>>=v;}
        else while(t%p==0){t/=p;v++;}
        if(v){ int c=v<mv[i]?v:mv[i]; if(c) g+=c*lp[i]; if(v>mv[i]) mv[i]=v; }
      }
      s+=logl((ld)e)-g; L[j]=s;
    }
    for(int k=KMIN;k<=KMAX;k++){
      long m=x+k; if(m>N) continue;
      ld v=ring[m&63][k+1];
      if(v<mn[k]){mn[k]=v;am[k]=m;}
      ld d=L[k]-mn[k];
      if(fabsl(d)<1e-12L){ if(ties<100000) fprintf(T,"%ld %d %ld\n",x,k,am[k]); ties++; continue; }
      if(d>0){ cnt[k]++; if(ln_[k]<0) ln_[k]=x; fn[k]=x; fm[k]=am[k]; }
    }
  }
  fclose(T);
  printf("k,count,first_n,first_witness_m,last_n\n");
  for(int k=KMIN;k<=KMAX;k++) printf("%d,%ld,%ld,%ld,%ld\n",k,cnt[k],fn[k],fm[k],ln_[k]);
  fprintf(stderr,"N=%ld ties=%ld\n",N,ties);
}
