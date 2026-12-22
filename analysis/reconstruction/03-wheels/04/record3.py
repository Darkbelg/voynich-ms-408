f=open('spans3.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
g=open('notes3.md','w')
print("""# Reader 04 batch 3
Native TIFF x right y down, ends exclusive. Each entry gives panel, file under images/, run ID, bounding union of sampled ink, context crop (filename includes native x y width height). Bare scan PNGs show entire surfaces with margins. crop.py takes these integers from project root. Approximate ink envelopes sometimes overlap for crossing heights. Measured gaps are projected x distances between previous right and following left, uncertainty ±4 px each edge from fading and ragged edges. Blank means unmeasured. Order moves right on horizontal samples and down on both right arcs. Neither direction nor first position on a circle established. No pen sequence inferred.
""",file=g)
def run(n,l,x,y,w,h,data):
 p,t={116:('58v',1006189),115:('58r',1006188),114:('57v',1006187),113:('57r',1006186)}[n]
 b=[]
 for i,s in enumerate(data.strip().splitlines(),1):
  a,o,r=s.split('|')
  u,v,j,k,*gap=map(int,a.split())
  b.append([x+u,y+v,x+j,y+k])
  print(n,p,'04',l,i,*b[-1],o,r,gap[0] if gap else '','partial',sep='\t',file=f)
 print(f'- {p} {n}_{p}_{t}.tif {l}',*[fn(z) for fn,z in zip([min,min,max,max],zip(*b))],f'({n}_{x}_{y}_{w}_{h}.png)',file=g)
def line(n,l,data):
 x,y,w,h={116:(930,260,1840,270),115:(680,240,1650,270),113:(260,140,2200,300),114:(2370,850,590,1210)}[n]
 run(n,'b3'+l+str(n),x,y,w,h,data)
line(116,'top',"""
651 65 734 144|low oval then crossed tall shaft with two bars rising right into eye|left triangle lightly closed
712 104 813 146 38|angle two down slants then backward curl closed at foot|last slant may enter curl
851 118 935 142|short hooked bridge and ring|right foot faint
911 60 977 138|long crossed staff stepped to high right eye|upper left stroke faint
960 106 1052 167|angle then crossing with thread falling left, hanging eye|thread meets high curve below
1099 60 1174 175|low eye with falling hook beside triangular double cross rising to loop|drop nears row below
1158 92 1234 143|angle slant and high open curl|brown haze to right possibly stain
1276 60 1372 167|dark hanging eye then double crossed shaft with paired heads|fall detached from cross
1344 114 1398 153|angle and narrow crossed eye|short tail
1418 63 1497 144|ring under long bar crossing shaft with stepped eye|left point open
1476 107 1526 159|angle and crossed loop trailing left|tail nears lower arch
1565 58 1635 142|pale ring and double bar meeting tall right loop|upper left triangle faded
1618 96 1699 160|angle crossed thread then pinched two lobes|thread may run into angle
1700 86 1785 136|angle two close slants and broad open return|slants possibly linked
""")
line(116,'next',"""
74 182 175 239 24|stacked loops angle two slants and large high return|top of return meets descending line above
199 172 250 227|small eye then high hook with angled foot|tip faint
269 165 365 219|raised curl over linked low cups and angle|curl may touch bridge
364 167 447 212|angle two slants broad high return|tail from upper row crosses left
472 152 550 212|outward loops linked on tall bars then angle|right foot enters angle
550 159 600 208|two short slants and high angular curl|last slant close to foot
614 185 641 233 30|hanging eye curling down left|meets raised loop below
671 181 738 226|triangular crossed drop linked to oval|lower tip faint
725 149 822 218|joined looped pair angle and crossed eye with falling diagonal|left head near oval
828 155 910 224|ring stacked loops and hanging curl|tail over loop below
944 158 1099 205 38|broad hook with angular foot then angle two slants and rounded curl|upper threads intrude on hook
1137 145 1231 198|low eye tall linked bars with right loop cup and oval|first eye may be angular
1243 160 1297 217 31|stacked eyes then hanging curve|upper lobe open
1328 178 1394 236|dark triangle on long drop linked to ring|tip above lower ink
1387 150 1503 209|double tall loops angle two slants and high bent hook|slants close together
1522 158 1582 207|angle and hook with sharp foot|foot appears separate
1593 159 1696 232|angle crossed eye with long tail then oval and hook|small vertical under angle unclear
1707 162 1759 206|ring then curved arch folding inward|foot angular
1759 154 1821 244|paired tall bars with right eye then low eye sweeping down left|sweep approaches lower line
""")
line(115,'top',"""
645 115 758 167 62|angle crossed eye then two linked cups and hanging eye|diagonal may extend to next row
820 141 893 165|long bridge with curled feet leading to oval|oval shares left edge
881 94 962 167|stepped cross with raised right loop and low bridge|left foot of bridge pale
965 136 1036 182|ring and crossed narrow eye above tiny dark dot to right|crossing approaches loop below, dot possibly incidental
1053 123 1153 184|raised hook over bridge then oval and crossing|tail very faint
1154 147 1181 191 40|open hanging eye|joins upper right loop below possibly
1221 113 1284 167|ring and paired tall stems linked high|right tip pale
1274 135 1356 187|angle crossed eye then falling curve|tail fades
1382 131 1468 194|double lobe angle crossed eye with long tail|tail near lower loop
1473 133 1506 187|small angular lower loop under high eye with falling thread|upper eye faint
""")
line(115,'next',"""
46 160 147 212|stacked pinched loops then high hook over linked cups and ring|hook seems detached
151 171 226 240 41|double lobe angle and crossing with long diagonal|thread nears next line
267 159 326 209|oval and high backward sweep with heavy top and sharp foot|foot may touch ring
345 142 462 218 41|low bridge crossed by paired tall stems then cup and hanging eye|tips under descending arc above
503 169 594 219|small eye crossed loop with long diagonal then linked cups|first two may touch
592 163 679 205|low cup angle and high bent return|slant into return uncertain
698 173 792 215|bridge angle then faint raised loop over fork|surface loss
817 163 904 227 38|paired outward loops linked high then angle and crossing|tail truncated
942 169 1017 251|low hanging eye and double crossed tall pair|lower eye approaches next row
1008 195 1069 250|angle and crossed loop with descending left thread|tail fades
1111 176 1188 258|falling eye paired tall loops|tail contacts lower ink
1177 184 1245 235|angle and broad high curl with sharp return|thin top
1262 212 1393 245|oval crossed loop two low cups and dark ring|ring may meet second cup
1396 183 1491 252|tall pair with raised right loop then angle and crossed eye|slant nearly reaches next row
""")
line(114,'outer',"""
333 75 425 138|isolated ring then curved fine shaft crossed diagonally stepping into dark square with filled end|fine tip could extend rule
350 127 389 184|oval then hooked fork with small loop|fork may be open
393 215 440 256|broad backward sweep into sharp point with short return|pale end nearly lost
402 261 451 315|dark narrow bent hook then second broad pointed return|two bends possibly connected
431 383 473 449|two separate horizontal pairs of pinched lobes with right lobes dark filled|interior unclear
437 450 469 519|small hanging curl then pale pointed eye with oblique thread|thread barely visible
448 600 475 648|pale angular ring and short horizontal bar|bar possibly belongs to cross below
447 628 507 697|two bars cross bent shaft leading from triangular eye to filled lobe, pale curled mark left|lower curl possibly separate
441 731 485 784|broad dark hook folded up to pale angle|line fades at left
408 787 457 837|slender curve from near rule into inward spiral|rule breaks above so connection uncertain
406 886 449 941|two dark eyes linked at waist with pale eye below left|lowest eye could be detached
384 941 426 1025|three short faint steps then large open cup bending right|cup may have lost left tip
345 1055 369 1085|isolated small eye with dark point|base very faint
""")
line(114,'inside',"""
105 95 155 122|horizontal pale ring with narrow neck ending in curl|right end open
138 153 190 179|pointed left angle continuing to dark inward coil|join thin
165 215 195 251|short dark oblique with pale downward return|possible break
194 293 253 336|dark fork joined to short upright cap|left branches meet clearly
222 364 296 404|two horizontal arms connected near right by bar leading into rounded eye|upper arm thinner
208 405 286 475|hook near rule turns down to linked angular and round eyes|hook may meet rule at tip
244 486 328 572|fine upper bend crossed horizontally leading to triangular loop then larger oval on rule|rule may supply edge of oval
249 581 296 650|pale squared bend with small eye beside it and sharp lower angle|light bar between bends uncertain
249 667 306 727|paired sloping bars linked to triangular head and filled lower lobe|dark lobe interior hidden
230 745 288 799|small faint angle sweeping to open dark coil|link very pale
202 823 247 901|faint stepped bend beside isolated dot|dot possibly unrelated
159 938 252 1047|long thin arm rising into outer bend crossing rule, filled wedge linked to two lower eyes and curved left spur|lower eyes may be separate at crossing
101 1053 151 1093|broad thin curve from rule into dark right curl|origin may fall short of rule
""")
line(113,'top',"""
774 56 840 140|two high loops above angular crossing and faint downstroke|shaft interrupted
865 88 973 142|pale raised arch above bridge cup and oval|arch possibly detached
975 87 1023 131 57|pinched double curl and faint ring|ring open at top
1080 75 1174 137|raised bent arch above pale low cups ending in ring|left foot lost
1150 37 1299 134|thin high horizontal rising into narrow curl over faint shaft and low linked cups|upper line may be independent
1351 95 1411 139|faint doubled curve and short angled bend below ochre patch|patch separate from ink
1436 67 1536 137|raised rounded hook above low bridge then two pale cups|hook nearly closed
1526 54 1606 134|two horizontal bars meeting upright with high right curl and dark short foot|foot separated by loss
1627 105 1748 134|pale cup bridge and two diminishing curves|last curve almost invisible
1750 72 1818 130|small pinched lobes then hanging eye|tail lost
1864 54 2027 113|very faint low traces and dark fleck then double bend shallow eye and high open curve|fleck possibly independent
""")
line(113,'next',"""
81 192 208 257 21|stacked loops angle two short slants and large raised sweep with bent foot|foot nears stroke below
229 193 319 238|small angle short slant and hook turning sharply back|slant may meet angle
337 208 424 240|dark filled bridge then open cup|right foot partly filled
414 163 494 252 49|two outward loops linked high then hanging low angle|right head touches upper oval possibly
543 205 669 231|four low cups first with short bar to next|last nearly closed
692 151 828 222|low dark bridge crossed by paired tall shafts then shallow and dotted traces|right traces faded
878 179 1002 209|two cups oval and pale small eye|right edge unclear
1006 135 1092 223|paired bars right eye then low bridge and fine hanging curve|tail reaches loop below
1121 178 1235 205|very pale cup then three darker small bends|first could be surface loss
1236 132 1341 223|outward loops on two linked shafts low cup then hanging eye|right loop nearly touches upper bridge
1389 145 1461 202|dark raised hook over long low bridge|hook detached
1467 138 1596 217|paired upright bars with right loop then three cups and fading drop|last eye open
1614 153 1674 196 21|broad raised curve turning into pointed foot|foot partly filled
1695 146 1800 190|low ring then dark speck and pinched loops followed by angle|speck separate
1801 128 1878 183|two short slants below broad returning arch|right edge near lower shaft
1907 110 2014 192|dark blob above short wedge and faint linked cups ending in drop|blob between rows, affiliation open
""")
g.write("""
## Extent
116 continuation x1581 after x1525, second row from left under drawing to x2751. 115 continuation x1325 after x1320, next row under drawing to x2171. 113 continuation x1034 after x1021, second row to x2274. Upper and lower contacts described from each row where relevant. No clear drawing interrupting these continuations. Crop x y width height in filename gives exclusive lower right by addition. Earlier context PNGs show remaining margins. Only the two upper rows traced across these panels, other than previous samples about 38, 43 and 12 lower rows respectively remain incompletely examined on 116,115,113.
114 both bands sampled top to bottom here only for comparison, either direction and any origin remain possible. Outer rule faint near dark vertical edge, several holes further right distinct from ink. Long intervals between visible forms especially near y1200 and y1410 retained as spaces of uncertain cause. Roughly 1,000 px per band here, most of both circuits and interior remain outside this batch.
""")
