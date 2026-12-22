// Read original TIFF colours. Sample local writing coordinates, independent of any proposed code.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <exception>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
extern "C" {
struct tiff;
tiff* TIFFOpen(const char*,const char*);
void TIFFClose(tiff*);
int TIFFReadRGBAImageOriented(tiff*,uint32_t,uint32_t,uint32_t*,int,int);
int TIFFGetField(tiff*,uint32_t,...);
}
using namespace std;
struct Raster {
    uint32_t w,h;
    vector<uint32_t> photo;
    void read(string file){
        tiff *t=TIFFOpen(file.c_str(),"r");
        if(!t||!TIFFGetField(t,256,&w)||!TIFFGetField(t,257,&h)) throw runtime_error(file);
        photo.resize(size_t(w)*h);
        if(!TIFFReadRGBAImageOriented(t,w,h,photo.data(),1,1)) throw runtime_error(file);
        TIFFClose(t);
    }
    int value(int x,int y,int c) const{
        if(x<0||y<0||x>=int(w)||y>=int(h)) return 239;
        return photo[size_t(y)*w+x]>>(8*c)&255;
    }
    double get(double x,double y,int c)const{
        int u=floor(x),v=floor(y);
        double fx=x-u,fy=y-v;
        return (value(u,v,c)*(1-fx)+value(u+1,v,c)*fx)*(1-fy)
                +(value(u,v+1,c)*(1-fx)+value(u+1,v+1,c)*fx)*fy;
    }
};
struct Box {
    int scan,site,ordinal;
    string file;
    double x,y,w,h,angle,dx,dy;
    double at(const Raster& src,double u,double v,int c=1)const{
        return src.get(x-0.5+u*dx-v*dy,y-0.5+u*dy+v*dx,c);
    }
};
const int W=204,H=106,TW=W+10,TH=H+12,NC=4,NR=6;
struct Panel {
    int count=0;
    vector<uint8_t> rgb;
    void reset(){rgb.assign(TW*NC*TH*NR*3,245);count=0;}
    void add(const Box& box,const Raster& img){
        if(!count) reset();
        auto pixel=[&](int i,int j,int c)->uint8_t&{
            return rgb[3*((count/NC*TH+j)*TW*NC+(count%NC*TW+i))+c];
        };
        double step=max({1.,(box.w+66.)/W,(box.h+54.)/H});
        for(int j=0;j<TH;j++)for(int i=0;i<TW;i++){
            double u=(i+.5-TW*.5)*step,v=(j+.5-TH*.5)*step;
            bool inside=i>=5&&i<TW-5&&j>=6&&j<TH-6;
            bool tick=((j==2||j==3||j==TH-3||j==TH-4)&&abs(u)<=box.w/2)||
                ((i==1||i==2||i==TW-2||i==TW-3)&&abs(v)<=box.h/2);
            for(int c=0;c<3;c++)
                pixel(i,j,c)=inside?lround(box.at(img,u,v,c)):
                tick?(c==0?167:c==1?50:20):(i==TW-1||j==TH-1?198:c==0?246:c==1?244:235);
        }
        count++;
    }
    void save(int i){
        char file[128];snprintf(file,sizeof file,"plates/%04d.ppm",i);
        ofstream f(file,ios::binary);
        f<<"P6\n"<<TW*NC<<" "<<TH*NR<<"\n255\n";
        f.write((char*)rgb.data(),rgb.size());
        if(!f) throw runtime_error(file);
        count=0;
    }
};
// Photometric measurements. A flat trace near the tops of the cups can
// support a link, but will not distinguish contact or ownership by itself.
double quant(vector<double> vec,double q){
    int i=(vec.size()-1)*q;
    nth_element(vec.begin(),vec.begin()+i,vec.end());
    return vec[i];
}
void measure(const Box& b,const Raster& im,ofstream& out){
    constexpr int X=36,Y=20;
    double p[Y][X];
    vector<double> inside,background;
    for(int y=-5;y<Y+5;y++)for(int x=0;x<X;x++){
        double u=((x+.5)/X-.5)*b.w,v=((y+.5)/Y-.5)*b.h;
        double a=0;
        for(double k:{-.25,.25})for(double j:{-.25,.25})
            a+=b.at(im,u+k*b.w/X,v+j*b.h/Y)/4;
        if(y>=0&&y<Y){p[y][x]=a;inside.push_back(a);}
        background.push_back(a);
    }
    double paper=quant(background,.80),ink=quant(inside,.06),scale=max(18.,paper-ink);
    for(auto &row:p)for(auto &a:row)a=clamp((paper-a)/scale,0.,1.2);
    // Upper-edge continuity at three possible tilt ranges. Keep the weakest
    // and lower-quartile column contrasts to expose thin and broken traces.
    vector<double> feats;
    for(int j=0;j<Y;j+=2)for(int i=0;i<X;i+=2)
        feats.push_back(.25*(p[j][i]+p[j+1][i]+p[j][i+1]+p[j+1][i+1]));
    for(int j=0;j<10;j+=2){
        for(int i=0;i<X;i+=3){
            double hi=0,lo=0;
            for(int t=i;t<i+3;t++){
                hi=max(hi,p[j][t]+p[j+1][t]);
                lo=max(lo,p[Y-1-j][t]+p[Y-2-j][t]);
            }
            feats.push_back((hi-lo)/2);
        }
    }
    for(int start:{0,6,12,18})for(int quarter:{0,1,2}){
        vector<double> cols;
        for(int x=start;x<start+18;x++){
            double mx=0,sm=0;
            for(int y=quarter*5;y<quarter*5+10;y++){
                mx=max(mx,p[y][x]);sm+=p[y][x];
            }
            cols.push_back(mx);
            if(x%3==0)feats.push_back(sm/10);
        }
        for(double q:{0.,.20,.50,.90})feats.push_back(quant(cols,q));
    }
    double span=0;
    for(int y=1;y<10;y++)for(int k=-5;k<=5;k++){
        vector<double> trace;
        for(int x=6;x<29;x++){
            int y0=clamp(y+(int)round((x-17)*k/24.),1,12);
            trace.push_back(max({p[y0-1][x],p[y0][x],p[y0+1][x]}));
        }
        span=max(span,quant(trace,.08));
    }
    feats.push_back(span);
    out<<b.site<<'\t'<<b.ordinal<<'\t'<<b.scan<<'\t'<<paper<<'\t'<<paper-ink<<'\t'<<span;
    for(double a:feats)out<<'\t'<<int(round((a+1)*90));
    out<<'\n';
}
int main(int argc,char**argv){
    bool sheets=argc>1&&string(argv[1])=="plates";
    Panel panel;
    Raster img;
    Box b;
    int prev=-1,N=0,n=0;
    ofstream out;
    if(!sheets)out.open(argc>2 ? argv[2] : "results/visual.tsv");
    while(cin>>b.scan>>b.site>>b.ordinal>>b.x>>b.y>>b.w>>b.h>>b.angle>>b.file){
        b.dx=cos(b.angle*M_PI/180);b.dy=sin(b.angle*M_PI/180);
        if(prev!=b.scan){img.read(b.file);prev=b.scan;}
        if(sheets){
            if(b.ordinal)continue;
            panel.add(b,img);
            if(panel.count==NC*NR)panel.save(++N);
        }else measure(b,img,out);
        n++;
    }
    if(panel.count)panel.save(++N);
    cout<<n<<" samples, "<<N<<" panels"<<endl;
    return 0;
}
