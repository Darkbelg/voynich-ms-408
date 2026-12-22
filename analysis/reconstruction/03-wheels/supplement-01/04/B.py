p='B'
f=open(p+'.tsv','w')
g=open(p+'.md','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
def note(s):print(s,file=g)
note('# Pass '+p+' reader 04\nNative TIFF coordinates. Crop names scan_x_y_width_height.png show neighboring tracks and retain orientation. Run union then first and final span boxes, exclusive maxima. Spatial order only. Approximate ink envelopes, no measured gaps. Slants and curves may be portions of adjacent shapes.\n')
def crop(N,X,Y,W,H):
 global n,x,y
 n,x,y=N,X,Y
 note(f'\n{N}_{X}_{Y}_{W}_{H}.png')
def r(l,s):
 boxes=[]
 for i,a in enumerate(s.split(';'),1):
  a,b,c,d,desc=a.strip().split(' ',4)
  obs,_,alt=desc.partition('/')
  box=(x+int(a),y+int(b),x+int(c),y+int(d))
  boxes.append(box)
  print(n,{114:'57v',115:'58r',116:'58v'}[n],'04','s1'+p+l,i,*box,obs,alt,'','observed',sep='\t',file=f)
 note('- s1'+p+l+' '+' '.join(str(fn(z)) for fn,z in zip([min,min,max,max],zip(*boxes)))+' '+str(boxes[0])+' '+str(boxes[-1]))
crop(115,500,390,1900,520)
note('58r 115_58r_1006188.tif below b3next115. Left to right, down page. Margin broad on first two levels then projects left. No clear barrier.')
r('03','229 11 407 86 stacked eyes raised hook over bridge oval double bend angle crossed tail;447 8 507 58 oval and rising dark hook with sharp foot;525 -8 644 73 bridge across high bars cup falling eye/tops at crop edge see overlap;681 14 863 69 ring crossed eye linked cups angle raised return;878 22 977 64 bridge angle high bent trace/faint;996 14 1085 78 paired tall loops angle crossing;1121 18 1248 106 hanging eye stepped crossed bars angle crossing into lower space;1290 26 1426 111 falling hook joined bars angle long raised return;1441 59 1574 100 ring crossed eye paired cups oval;1578 30 1673 101 upright pair high curl angle crossed tail/tip near above')
r('04','230 67 428 151 descending eye linked tall bars three low cups ring double lobe;480 83 630 134 stacked eyes angle short slant crossing then angle crossing;644 84 729 146 double lobe angle high eye trailing down;765 67 900 147 ring double loop bars angle two slants rising eye with tail;931 83 1070 159 low bridge ring paired high stems hanging hook;1109 89 1248 178 ring crossed shafts linked cups and falling eye;1291 91 1438 174 ring joined tall pair angle crossing falling eye;1465 96 1619 175 raised arch over dark bridge oval paired stems hanging eye;1640 99 1674 145 isolated backward arc folding in')
r('05','62 146 196 194 double lobe raised curl over bridge oval hook;224 142 386 210 bridge oval crossing angle high return;427 146 533 193 angle two slants broad return;544 142 718 206 raised bent stroke over bridge angle crossing ring and pinched drop;762 147 892 218 hook over bridge angle crossing then hanging eye;935 156 1098 228 double lobe angle crossing linked cups and drop;1129 151 1270 224 oval paired tall loops cup ring pinched descending curve;1316 169 1399 214 small loop angle crossing;1429 171 1586 241 pale raised hook bridge oval crossing angle long crossed thread;1590 169 1674 217 cup angle slant raised eye turning down')
r('06','66 211 157 265 triangular cross ring hooked arch/drop meets lower head;185 213 339 255 stacked eyes bridge angle two slants high hook;348 213 422 277 angle double bend with long tail;459 190 575 251 ring high paired bars angle raised curl;600 189 722 253 ring joined looped stems angle raised loop;774 211 886 256 long bridge angle and loop under descending stroke;902 209 1034 298 angle hook angle crossed eye/thread below;1049 213 1172 269 low bridge angle slant raised hook;1197 216 1370 292 angle return angle return hanging eye;1404 219 1573 317 low eye tall linked bars angle crossing and curl meeting diagonal above;1593 233 1710 289 bridge angle slant rising eye long drop')
r('07','57 256 169 322 tall paired loops angle raised hook;172 282 269 338 linked cups ending in hanging eye;311 256 471 313 oval paired loops angle two slants broad return;492 255 638 338 low bridge angle high hook and hanging eye;678 243 872 334 ring paired loop heads cup oval raised return falling eye;912 254 1037 331 low ring crossed pair angle crossed eye;1063 276 1246 329 double lobe angle crossing bridge ring and faint arch;1280 273 1407 355 hanging curve joined shafts pair of cups and drop;1441 281 1668 360 bridge ring crossing paired loop bars angle and pinched eye trailing down')
note('Next y745 level 8. Separate fleck near 2311,514 doubtful. See 115_940_335_350_220.png for tops on row 3.')

crop(114,490,1570,1100,1140)
note('114_57v_1006187.tif. Down then right from b2left114 y1675 to b2bottom114 x1494. Bluish wash across low curve, still visible parchment.')
r('sw','147 156 180 190 pale angle;174 213 201 245 isolated oval;180 274 224 305 narrow eye ending in bent tip;215 338 264 383 small loop crossed by oblique then hook;200 388 291 438 paired sloped strokes with open eye then ring;279 451 331 505 faint step then short dark angle;277 501 363 554 loop on parallel uprights then oval;355 585 435 637 broad hook under angle and cup;380 627 471 679 twin sloped bars curling outward and ring;457 646 523 717 long tilted bar through small eye;508 734 582 792 short hook then pale bent strokes/blue wash;561 792 659 859 low open cup two pale traces then dark stacked eyes;682 848 757 906 pale eye and linked low curves;716 891 817 957 parallel hooks then oval;843 938 944 990 broad cup then short angled return')
r('fleck','37 340 54 367 faint brown bent dash outside rule/possibly incidental')
crop(114,1930,1800,1020,930)
note('Up right from b2bottom114 x2068 to b3outer114 y1935. Surface holes at far edge excluded.')
r('se','168 681 204 711 pale narrow cup with spot;258 615 347 675 cup dark joined bends and lighter open angle;335 596 392 693 long angular shaft ending in low curl;380 548 460 645 faint loop and ring above long diagonal on hooked base;491 458 563 559 broad open bend under fading steps;557 417 615 523 two inclined bars with hook then stacked eyes;633 330 690 387 pale rounded curl beside pinched eyes;673 286 725 351 angular return and cup;709 257 742 304 double lobe;729 143 829 223 pale steps beneath crossed bars leading to loop')
crop(114,1890,220,1070,840)
note('Up left from b3outer114 y925 to outer x2001. No clear separate exterior text. Other bands outside this pass.')
r('ne','746 607 811 663 curved shaft with small fork and adjacent cup;697 532 741 576 narrow rising eye with curled tip;642 473 703 546 low bend pinched paired lobes and thin angle;612 415 694 481 broad arch with sharp foot beside paired bars ending in loop;554 389 588 416 ring;509 330 587 373 crossed fork joined to two eyes;435 275 504 336 oblique crossing with filled end and oval below;392 264 441 308 double lobe with low cup;278 173 347 268 tall paired bars with curling right head and low hanging eye;249 201 279 230 ring;148 141 238 204 backward curl ring and arch with angled foot')
