f=open('spans.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
g=open('notes.md','w')
print("""# Reader 04
Native TIFF x right y down, ends exclusive. Each entry gives panel, file under images/, run ID, bounding union of sampled ink, context crop (filename includes native x y width height). Bare scan PNGs show entire surfaces with margins. crop.py takes these integers from project root. Approximate ink envelopes sometimes overlap for crossing heights. Measured gaps are projected x distances between previous right and following left, uncertainty ±4 px each edge from fading and ragged edges. Blank means unmeasured. Order moves right on horizontal samples and across ring crowns, down on diagonals. Neither direction nor first position on a circle established. No pen sequence inferred.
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
run(116,'top116',900,180,830,390,"""
63 142 163 254|thin kink from pointed drawing curls alongside two long uprights linked high with loops on opposite sides|left curl possibly separate from shafts
165 217 217 278 22|small ring then crossed angular eye with hairline down left toward lower hook|contact to row below unclear
239 187 319 241|raised open bend over horizontal link with curled ends then oval|upper bend may touch link
324 165 436 275 45|two tall bars linked high with right loop then low paired cups and eye trailing down left|tail nears slant below
481 136 551 229|low eye beside long crossed stem with stepped right rise to loop then low angle|cross stroke could extend independently
555 176 625 225|two short down right slants and large open backward curl|last slant may enter curl
""")
run(116,'block',880,1550,820,320,"""
81 95 155 223|long stem crossed twice with left triangular head and upper right eye, lower bar hooks down left|upper thread approaches preceding row
127 163 237 267 38|low dark joined bends then narrow raised oval over cup and long hooked drop|oval detached or faintly attached
275 165 383 241|arch above low bar and cups then ring and pinched crossing falling left|crossing might join hook below
379 148 465 254|paired tall loop heads on linked stems then cup and falling eye|tail near lower tall bar
525 153 658 224|high hook over two low bends then low ring and long crossed pair with right loop|upper hook may join bar
662 179 782 247|low angles crossing thread three cups then stacked eyes and trailing bend|thread possibly from next row
""")
run(115,'top115',560,130,900,390,"""
154 152 215 251|point of drawing trails into dark vertical linked to finer bar with high right loop then low eye|contact could be overlap
225 206 351 257|tall curled return then dark short bridge with hooked feet, ring and crossed eye|cross descends left apart from ring
323 165 391 277 63|long lateral bar meets tall shaft with stepped loop and faint tip then hooked fall|bar over preceding eye
454 205 518 255|raised bend above two linked low hooks and oval|upper bend apparently free
513 179 603 275 43|two levels of crossing on raised shaft and right loop then low bends ending in long return below|tip approaches next row
646 189 760 252|ring, paired shafts with left triangular and right rounded heads, low oval touching angular return under raised arc|right arc possibly continuous
""")
run(115,'star',370,1170,900,340,"""
199 101 253 185|paired high loops linked across narrow bars beside ray|ray seems separate
255 92 325 198|low hooked drop and crossed high pair with loops|left bar curves down separately
299 151 395 211 23|three low cups first two linked then eye trailing down left|last stroke nears lower mark
418 118 479 175|angular eye then wide high reversed hook with sharp foot|foot could be separate
486 121 561 177|low angle short slant and second broad hook|angle near tall head below
601 102 776 210|hanging eye, two tall linked loop bars, angle and shallow bridge with raised hook then falling curve|upper right loop near thread from above
""")
def arc(l,data):run(114,l,1340,220,800,1080,data)
arc('outer',"""
70 98 131 169|ring followed by two thin shafts, left bent cap and right eye|tips may meet
129 111 242 154|faint low cup slant and cup under detached dark arch then oval|middle slant may be return
270 98 298 133 45|two curved lobes pinched across middle|upper one open
343 84 402 131|broken arch over pale curl then ring|faded link possible
404 78 474 136|crossbar with low hook and dark rising shaft stepping right to high curl|step possibly separate
439 95 556 142|low bridge then two smaller cups ending in broad high backward sweep|sweep may belong to last cup
572 124 661 187|crossed eye with thin left tail then low eye joined to taller loop with extended left return|fine arc rule approaches tail
""")
arc('second',"""
54 310 102 389|two sloped bars joined high at right loop|faint left cap
127 315 177 392|eye above sloping cross and large descending left curl|crossing possibly low triangle
192 271 271 351|tall thin cross with hooked left end and rising right step curling outward|lighter high triangle on shaft
296 291 376 345|angular basin under small eye rising to sharp peak and dipping right|eye appears detached
415 284 482 347 47|two bars linked between outward loop heads|left loop much fainter
529 309 578 358|faint angle rising toward dark ring|uncertain contact
617 347 670 388|very pale diagonal with foot and small speck|possibly surface marks
""")
arc('third',"""
23 542 99 635|low ring beside long sloping cross with two upturned tips then dark cup|cross may join ring
100 551 170 607|two short cups then peaked eye with hairline down|last stroke fades out
193 500 301 562|small high arch above low linked cups then larger high curl returning into low cup|first arch seems separate
335 522 365 548 40|dark oval slightly pinched at left|inner trace unclear
405 497 438 543|heavy top loop narrowing diagonally to smaller lower loop|upper ink filled
488 496 571 555|ring and two pale oblique bars with right loop|left bar faint
551 530 644 574|low bridge and shallow curl leading to two lobes|possible independent lobes
""")
arc('inner',"""
74 716 147 818|broad left return under small eye and taller curl|small eye may cross long curve
175 684 277 741|pale cup and two short diagonal traces beneath long backward arch|breaks possibly fading
319 657 355 704 29|dark pinched double bend open above|upper hook may close
384 674 512 708|faint descending bend with separate dash then low angular bridge|surface loss possible
518 666 597 725|dark hooked left foot rising to square step then filled eye|two joined forms possible
599 700 644 755|large high curve folding to pointed foot|foot thickened
665 754 698 810|small eye returning below toward thin boundary|rule contact uncertain
""")
run(114,'outside',700,480,270,320,"""
68 158 109 207|filled wedge bending into small low eye|thickening may obscure opening
103 105 145 187|ring then two short steps under high arch|arch could continue into step
148 71 189 133|small oblique oval then forked bent mark|faint upper extension
""")
def diag(l,data):run(114,l,1360,1090,930,820,data)
diag('nearHead',"""
665 25 751 86|small ring then paired diagonal bars with outward eyes joined high|ring near fine drawing stroke
701 82 758 132|oval then stacked angular loops crossing at waist|upper loop faint
731 130 794 173|low bend two short traces and raised right curl|curl may be independent
768 175 825 232|pale oval then dark double bend returning left|pale intervening stroke unclear
""")
diag('nearHand',"""
214 138 253 184|pale high curl and two pinched bends beside outlined arm|upper trace could be stain
240 173 293 220|crossed angular eye then shallow bend and tiny dot|dot may be terminal
244 212 332 275|two sloping bars with pale hooked ends, narrow bend then oval|unclear where bars connect
""")
run(113,'top113',240,130,840,340,"""
62 75 162 185|long stem crossed twice, small triangle left and high oval right on shorter shaft|lower left hook interrupted
133 155 237 187|ring two open cups and dark oval with doubled edge|last cup might touch oval
250 89 314 178|low bridge pierced by faint tall pair with outward curled right tip|left upright may end above bridge
310 143 390 216|two cups and faint eye trailing down|fading before next row
463 124 526 176|low oval against dark stacked loops|vertical below appears from next row
529 128 621 171 58|pale angle two short slants and dotted backward arch|broken through wear possible
679 131 781 165|broad cup linked to dark foot then two smaller bends|dark spot may obscure return
""")
run(113,'flower',1070,500,1100,420,"""
512 143 586 207|ring near blue edge and paired tall bars with right loop|top almost touches dark spot above
569 179 653 223|two low cups and thin falling eye|tail dissolves
709 172 794 204|broad faint cup then smaller two cups|possible short bridge
794 147 852 210|pinched double curl and falling eye|thin return uncertain
883 151 981 188|pale double curve angle and short bend|upper edge fades
995 151 1077 181|two thin down slants then dark oval|slants possibly linked
""")
g.write("""
## Context and remainder
116 star above upper line with winding thread, later inset block has tall mark rising into interblock space. No separate short label resolved. About 1,200 px sampled across two rows of roughly 40, remaining rows and right continuations context only.
115 top star and next left ray cluster beside horizontal rows. No separate label obvious. About 1,200 px in two of roughly 45 rows. Dark corner number-like marks excluded. Vertical fragments at extreme left across gutter (115_0_980_160_690.png) may be neighboring surface, excluded.
114 four concentric bands with fine broken rules. Outside upper left diagonal rises to right. Inside, one short diagonal beside upper head and another alongside arm toward scalloped center. Most of each circumference (roughly 80–95 percent), other figure-side and radial runs remain context only. Lower margin large isolated angular curl excluded. No convincing continuous join between bands.
113 lines break around blue flower, sampled right beside it as well as upper line. No isolated label clear. Two portions of about fourteen rows, all other writing and lower plant context only. Corner marks excluded. No certainty that near touches between rows on any panel are intended links.
""")
