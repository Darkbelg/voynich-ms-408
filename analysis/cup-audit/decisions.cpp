// Second look in the original colour TIFF, preserving neighbouring strokes.
#define main extract_main
#include "extract.cpp"
#undef main
extern "C" {
void* cairo_image_surface_create_for_data(unsigned char*,int,int,int,int);
void* cairo_create(void*);
void cairo_destroy(void*);
void cairo_surface_destroy(void*);
int cairo_surface_write_to_png(void*,const char*);
void cairo_select_font_face(void*,const char*,int,int);
void cairo_set_font_size(void*,double);
void cairo_set_source_rgb(void*,double,double,double);
void cairo_move_to(void*,double,double);
void cairo_show_text(void*,const char*);
}
int main(int argc,char **argv){
    if(argc!=2)return 1;
    const int w=302,h=176,nc=5,nr=6,full=w*nc;
    vector<uint32_t> rgb(full*h*nr,0xfffcf8ed);
    Raster img;
    Box b;
    int prev=-1,N=0,n=0;
    vector<string> tag;
    auto save=[&](){
        void* s=cairo_image_surface_create_for_data((unsigned char*)rgb.data(),1,full,h*nr,full*4);
        void* ctx=cairo_create(s);
        cairo_select_font_face(ctx,"DejaVu Sans",0,1);
        cairo_set_font_size(ctx,15);
        cairo_set_source_rgb(ctx,.08,.2,.17);
        for(int i=0;i<n;i++){
            cairo_move_to(ctx,w*(i%nc)+6,h*(i/nc)+h-7);
            cairo_show_text(ctx,tag[i].c_str());
        }
        string out=string(argv[1])+to_string(++N)+".png";
        if(cairo_surface_write_to_png(s,out.c_str()))throw runtime_error(out);
        cairo_destroy(ctx);cairo_surface_destroy(s);
        n=0;tag.clear();fill(rgb.begin(),rgb.end(),0xfffcf8ed);
    };
    string label;
    while(cin>>b.scan>>b.site>>b.ordinal>>b.x>>b.y>>b.w>>b.h>>b.angle>>b.file){
        getline(cin,label);
        tag.push_back(to_string(b.site)+"   "+label);
        b.dx=cos(b.angle*M_PI/180);b.dy=sin(b.angle*M_PI/180);
        if(prev!=b.scan){img.read(b.file);prev=b.scan;}
        double step=max({.42,(b.w+45)/(w-8),(b.h+24)/140});
        for(int j=0;j<152;j++)for(int i=0;i<w;i++){
            double x=(i+.5-w/2)*step,y=(j+.5-76)*step;
            bool tick=((j>=1&&j<=3)||(j>=148&&j<=150))&&abs(x)<=b.w/2;
            tick|=(i<3||i>=w-3)&&abs(y)<=b.h/2;
            uint32_t v=0xfffcf8ed;
            if(tick)v=0xffb02c10;
            if(i>=4&&i<w-4&&j>=5&&j<147){
                v=0xff000000;
                for(int c=0;c<3;c++)v|=uint32_t(lround(b.at(img,x,y,c)))<<(16-c*8);
            }
            rgb[(h*(n/nc)+j)*full+w*(n%nc)+i]=v;
        }
        if(++n==nc*nr)save();
    }
    if(n)save();
    cout<<N<<" panels"<<endl;
}
