#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
typedef double complex C;
static double L[29][2]={{330,322},{880,297},{183,483},{903,465},{460,540},{655,582},{1160,532},{98,678},{372,705},{538,740},{872,662},{1163,686},{975,815},{1272,818},{143,885},{260,905},{390,915},{662,912},{110,1015},{805,1045},{1070,1028},{237,1150},{500,1125},{115,1220},{788,1245},{1043,1243},{480,1303},{333,1347},{928,1415}};
static double M[24][2]={{400,508},{280,603},{500,628},{743,578},{190,762},{378,797},{708,748},{840,707},{165,902},{345,920},{675,875},{980,868},{173,1035},{397,1048},{773,983},{283,1195},{518,1188},{712,1113},{970,1070},{613,1250},{862,1195},{1022,1192},{378,1338},{828,1325}};
double U(){return rand()/(double)RAND_MAX;}
double G(){return sqrt(-2*log(U()+1e-12))*cos(6.283185*U());}
void field(double m[24][2]){/* same disc, same minimum spacing */ int n=0;while(n<24){double x=165+U()*860,y=508+U()*830;double u=(x-600)/470,v=(y-920)/440;if(u*u+v*v>1)continue;int ok=1;for(int k=0;k<n;k++)if(hypot(x-m[k][0],y-m[k][1])<125)ok=0;static int tries;if(!ok){if(++tries>20000){tries=0;n=0;}continue;}m[n][0]=x;m[n++][1]=y;tries=0;}}
void plant(double m[24][2],double sd){int id[29];for(int i=0;i<29;i++)id[i]=i;for(int i=28;i>0;i--){int j=rand()%(i+1),t=id[i];id[i]=id[j];id[j]=t;}
 C r=.85*cexp(I*U()*6.28);for(int j=0;j<24;j++){C w=r*(L[id[j]][0]+sd*G()+I*(L[id[j]][1]+sd*G()));m[j][0]=creal(w);m[j][1]=cimag(w);}}

/* minimum-cost assignment of 24 middle stars to 29 left stars after free similarity (mirror allowed); returns RMS distance in display px */
static double hung(double c[24][29],int *as){double u[25]={0},v[30]={0};int p[30]={0},way[30];
 for(int i=1;i<=24;i++){p[0]=i;int j0=0;double mn[30];int us[30]={0};for(int j=0;j<30;j++)mn[j]=1e18;
  do{us[j0]=1;int i0=p[j0],j1=0;double d=1e18;for(int j=1;j<=29;j++)if(!us[j]){double cur=c[i0-1][j-1]-u[i0]-v[j];if(cur<mn[j]){mn[j]=cur;way[j]=j0;}if(mn[j]<d){d=mn[j];j1=j;}}
   for(int j=0;j<=29;j++)if(us[j]){u[p[j]]+=d;v[j]-=d;}else mn[j]-=d;j0=j1;}while(p[j0]);
  do{int j1=way[j0];p[j0]=p[j1];j0=j1;}while(j0);}
 double s=0;for(int j=1;j<=29;j++)if(p[j]){as[p[j]-1]=j-1;s+=c[p[j]-1][j-1];}return s;}
double best(double m[24][2],int upright){double B=1e18;C l[29];for(int k=0;k<29;k++)l[k]=L[k][0]+I*L[k][1];
 for(int f=0;f<2;f++){C z[24],zm=0;for(int j=0;j<24;j++){z[j]=(f?-m[j][0]:m[j][0])+I*m[j][1];zm+=z[j]/24;}
  for(int a=0;a<36;a++){int off=a*10%180;if(off>90)off-=180;if(upright&&abs(off)>20)continue;for(int s=0;s<2;s++)for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++){
   C r=(s?1.25:1.0)*cexp(I*a*M_PI/18),t=(675+dx*90)+I*(850+dy*90);int as[24],old[24];memset(old,-1,sizeof old);double q=0;
   for(int it=0;it<25;it++){double c[24][29];for(int j=0;j<24;j++)for(int k=0;k<29;k++){C e=r*(z[j]-zm)+t-l[k];c[j][k]=creal(e)*creal(e)+cimag(e)*cimag(e);}
    q=hung(c,as);if(!memcmp(as,old,sizeof as))break;memcpy(old,as,sizeof as);
    C lm=0,num=0;double den=0;for(int j=0;j<24;j++)lm+=l[as[j]]/24;for(int j=0;j<24;j++){num+=(l[as[j]]-lm)*conj(z[j]-zm);den+=creal((z[j]-zm)*conj(z[j]-zm));}
    r=num/den;t=lm;double sc=cabs(r);if(sc<.75)r*=.75/sc;}
   if(q<B)B=q;}}}
 return sqrt(B/24);}
int main(){srand(11);double m[24][2];for(int up=0;up<2;up++){printf("%s\n real RMS %.1f\n random:",up?"faces kept near top/bottom (turn within 20 deg of upright or upside down)":"free turn",best(M,up));
 for(int k=0;k<40;k++){field(m);printf(" %.0f",best(m,up));fflush(stdout);}
 if(!up)for(int s=35;s<=80;s+=15){printf("\n planted sd %d:",s);for(int k=0;k<20;k++){plant(m,s);printf(" %.0f",best(m,0));fflush(stdout);}}printf("\n");}}
