// Display original colour details in a consistent orientation, without retouching.
import {execFileSync} from "node:child_process";
import {writeFileSync, mkdtempSync, rmSync, readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
process.chdir(fileURLToPath(new URL(".",import.meta.url)));
const temporary=mkdtempSync('.render-');
const src="../../images/158_85v_and_86r_foldout_1006231.tif";
const v=(...args)=>execFileSync('vips',args.map(String),{stdio:'inherit'});
const figure=(x,y,w,h,src)=>'<image x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,'+readFileSync(src).toString('base64')+'"/>';
const parts=[
  [7400,397,452,528,'T-shaped division'],
  [7235,6810,490,574,'Rayed face'],
  [1130,592,488,572,'Rayed face'],
  [1210,6448,370,432,'Three linked rings']
];
let s='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1460" height="780" font-family="DejaVu Sans" fill="#222f38"><rect width="1460" height="780" fill="#f9f7f1"/>';
s+='<text x="24" y="46" font-size="29" font-family="DejaVu Serif">The nine rosettes</text><text x="742" y="46" font-size="29" font-family="DejaVu Serif">The four corners</text>';
s+='<text x="710" y="45" text-anchor="end" font-size="18">MS 408 · 85v–86r</text><text x="1436" y="45" text-anchor="end" font-size="18">Yale · 1006231</text>';
try {
 const a=temporary+'/a.png', b=temporary+'/b.png', c=temporary+'/c.jpg';
 v('thumbnail',src,temporary+'/small.jpg[Q=97]',1585); v('crop',temporary+'/small.jpg',a,136,0,1449,1454);
 v('rot',a,b,'d270');v('thumbnail',b,c+'[Q=93]',1376);
 s+=figure(24,66,688,686,c);
 for(const [i,[cx,cy,w,h,caption]] of parts.entries()){
   const x=742+(i%2)*356, y=66+Math.floor(i/2)*354, color=i===3?'#8f2d13':'#0a4b52';
   v('crop',src,a,cx-w/2,cy-h/2,w,h);
   v('rot',a,b,'d270');v('resize',b,c+'[Q=96]',676/h);
   s+=figure(x,y,338,289,c);
   s+='<text x="'+(x+2)+'" y="'+(y+320)+'" font-weight="'+(i===3?'bold':'normal')+'" font-size="22" fill="'+color+'">'+caption+'</text>';
   const px=24+cy*688/7268, py=66+(7925-cx)*686/7245;
   for(const [ink,stroke] of [['#fffdf7',6],[color,3]]){
    s+='<rect x="'+(px-h*688/7268/2)+'" y="'+(py-w*686/7245/2)+'" width="'+(h*688/7268)+'" height="'+(w*686/7245)+'" stroke="'+ink+'" stroke-width="'+stroke+'" fill="none"/>';
   }
 }
 s+='</svg>';
 writeFileSync(temporary+'/plate.svg',s);
 v('svgload',temporary+'/plate.svg',temporary+'/plate.png','--dpi',144);
 v('thumbnail',temporary+'/plate.png','views/corners.jpg[Q=95]',1460);
} finally {rmSync(temporary,{recursive:true,force:true})}
