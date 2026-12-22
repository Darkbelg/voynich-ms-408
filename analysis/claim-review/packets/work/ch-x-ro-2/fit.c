#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
typedef double complex C;
static double L[29][2]={{330,322},{880,297},{183,483},{903,465},{460,540},{655,582},{1160,532},{98,678},{372,705},{538,740},{872,662},{1163,686},{975,815},{1272,818},{143,885},{260,905},{390,915},{662,912},{110,1015},{805,1045},{1070,1028},{237,1150},{500,1125},{115,1220},{788,1245},{1043,1243},{480,1303},{333,1347},{928,1415}};
static double M[24][2]={{400,508},{280,603},{500,628},{743,578},{190,762},{378,797},{708,748},{840,707},{165,902},{345,920},{675,875},{980,868},{173,1035},{397,1048},{773,983},{283,1195},{518,1188},{712,1113},{970,1070},{613,1250},{862,1195},{1022,1192},{378,1338},{828,1325}};
double T=60;
static int adj[24][29],na[24],mt[29],seen[29];
static int aug(int j){for(int q=0;q<na[j];q++){int k=adj[j][q];if(seen[k])continue;seen[k]=1;if(mt[k]<0||aug(mt[k])){mt[k]=j;return 1;}}return 0;}
static int score(double p[24][2],int best){int cov=0;
 for(int j=0;j<24;j++){na[j]=0;for(int k=0;k<29;k++){double x=p[j][0]-L[k][0],y=p[j][1]-L[k][1];if(x*x+y*y<=T*T)adj[j][na[j]++]=k;}
  cov+=na[j]>0;if(cov+23-j<=best)return 0;}
 memset(mt,-1,sizeof mt);int s=0;for(int j=0;j<24;j++){memset(seen,0,sizeof seen);s+=aug(j);}return s;}
double smin=.6,smax=1.7;
int sim(double m[24][2]){int best=0;double p[24][2];
 for(int f=0;f<2;f++){C z[24];for(int j=0;j<24;j++)z[j]=(f?-m[j][0]:m[j][0])+I*m[j][1];
 for(int a=0;a<24;a++)for(int b=a+1;b<24;b++)for(int c=0;c<29;c++)for(int d=0;d<29;d++){if(c==d)continue;
  C lc=L[c][0]+I*L[c][1],ld=L[d][0]+I*L[d][1];C r=(ld-lc)/(z[b]-z[a]);double s=cabs(r);if(s<smin||s>smax)continue;
  for(int j=0;j<24;j++){C w=lc+r*(z[j]-z[a]);p[j][0]=creal(w);p[j][1]=cimag(w);}
  int v=score(p,best);if(v>best)best=v;}}return best;}
int aff(double m[24][2],long N){int best=0;double p[24][2];
 for(long n=0;n<N;n++){int a=rand()%24,b=rand()%24,c=rand()%24,A=rand()%29,B=rand()%29,D=rand()%29;if(a==b||b==c||a==c||A==B||B==D||A==D)continue;
 double x1=m[b][0]-m[a][0],y1=m[b][1]-m[a][1],x2=m[c][0]-m[a][0],y2=m[c][1]-m[a][1],det=x1*y2-x2*y1;if(fabs(det)<60000)continue;
 double X1=L[B][0]-L[A][0],Y1=L[B][1]-L[A][1],X2=L[D][0]-L[A][0],Y2=L[D][1]-L[A][1];
 double e=(X1*y2-X2*y1)/det,g=(x1*X2-x2*X1)/det,h=(Y1*y2-Y2*y1)/det,i=(x1*Y2-x2*Y1)/det;double D2=fabs(e*i-g*h);if(D2<.5||D2>2.5)continue;
 double q=e*e+g*g+h*h+i*i; if(q/2/D2>1.7)continue;
 for(int j=0;j<24;j++){double x=m[j][0]-m[a][0],y=m[j][1]-m[a][1];p[j][0]=L[A][0]+e*x+g*y;p[j][1]=L[A][1]+h*x+i*y;}
 int v=score(p,best);if(v>best)best=v;}return best;}
double U(){return rand()/(double)RAND_MAX;}
double G(){return sqrt(-2*log(U()+1e-12))*cos(6.283185*U());}
void field(double m[24][2]){/* same disc, same minimum spacing */ int n=0;while(n<24){double x=165+U()*860,y=508+U()*830;double u=(x-600)/470,v=(y-920)/440;if(u*u+v*v>1)continue;int ok=1;for(int k=0;k<n;k++)if(hypot(x-m[k][0],y-m[k][1])<125)ok=0;static int tries;if(!ok){if(++tries>20000){tries=0;n=0;}continue;}m[n][0]=x;m[n++][1]=y;tries=0;}}
void plant(double m[24][2],double sd){int id[29];for(int i=0;i<29;i++)id[i]=i;for(int i=28;i>0;i--){int j=rand()%(i+1),t=id[i];id[i]=id[j];id[j]=t;}
 C r=.85*cexp(I*U()*6.28);for(int j=0;j<24;j++){C w=r*(L[id[j]][0]+sd*G()+I*(L[id[j]][1]+sd*G()));m[j][0]=creal(w);m[j][1]=cimag(w);}}
int main(int c,char**v){srand(7);double Ts[3]={35,60,75};long N=4000000;double m[24][2];
 for(int t=0;t<3;t++){T=Ts[t];printf("T=%g display px (%.0f scan px)  real: similarity %d affine %d\n",T,T*1.559,sim(M),aff(M,N));
  printf(" random sim:");for(int k=0;k<30;k++){field(m);printf(" %d",sim(m));fflush(stdout);}
  printf("\n random aff:");for(int k=0;k<12;k++){field(m);printf(" %d",aff(m,N));fflush(stdout);}
  for(int s=20;s<=50;s+=15){printf("\n planted copy, hand error sd %d display px, sim:",s);for(int k=0;k<8;k++){plant(m,s);printf(" %d",sim(m));fflush(stdout);}}printf("\n");}
}
