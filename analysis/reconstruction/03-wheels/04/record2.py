f=open('spans2.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
g=open('notes2.md','w')
print("""# Reader 04 batch 2
Native TIFF x right y down, ends exclusive. Each entry gives panel, file under images/, run ID, bounding union of sampled ink, context crop (filename includes native x y width height). Bare scan PNGs show entire surfaces with margins. crop.py takes these integers from project root. Approximate ink envelopes sometimes overlap for crossing heights. Measured gaps are projected x distances between previous right and following left, uncertainty ±4 px each edge from fading and ragged edges. Blank means unmeasured. Order moves right on horizontal samples and across bottom bend, down on left bend. Neither direction nor first position on a circle established. No pen sequence inferred.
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
run(116,'b2m116',900,1660,940,300,"""
62 137 124 188|triangular crest on long drop linked across to low oval|tip almost meets bar below
127 114 207 162|paired linked tall loops then angle and crossing under descending tail from above|tail maybe continuous
224 115 337 158 34|two stacked curls then three short slants and pale loop|loop top touched by falling thread
371 128 436 185|crossed long drop with left triangle and right eye|thread enters eye from above
437 99 530 186|high linked shafts right eye then angle and crossing with diagonal descending left|diagonal approaches cap below
564 123 668 200|low bridge then angle and double curl falling down|drop nears lower bar
697 106 845 190|triangle with long leg linked to ring then paired uprights angle and crossed eye|upward eye may touch upper row
""")
run(116,'b2l116',900,2670,980,310,"""
74 123 196 191|small dark oval then tall hook over shallow bridge and low ring|hook meets bridge faintly
198 134 222 186 36|reversed high curve with sharp angled foot|foot possibly separate
258 155 319 217|triangle with thin long drop linked to oval|stain below separated
326 119 452 183 47|high bars joined to dark right eye then angle two slants under broad return|left shaft seems to touch drop above
499 110 607 179|ring then stepped paired bars with eye and low angle|upper right touches long drop
610 124 641 206|pinched double bend with fine tail below|tail possibly independent
684 124 823 176|small high hook over linked shallow cups then angle and high curl|curl appears joined to upper falling line
""")
run(115,'b2m115',490,1420,900,290,"""
70 76 147 133|paired outward loops linked across bars then small ring|left head pale
154 82 240 139 29|stacked loops then angle crossed eye and leftward tail|tail faint
269 90 330 155|triangle on thin descending shaft bridged to ring|shaft nearly reaches lower bridge
321 58 405 146 29|two linked looped shafts then shallow angle and falling eye|head approaches crossing above
434 84 565 142|broad bridge angle and crossed loop descending left then hanging eye|last hook adjacent to thread above
600 75 677 133|thick upper lobe lower eye then angle and crossing|tiny curved trace below
704 54 837 151|long crossed drop joined to eye then paired loop bars angle and crossing|descending thread may reach next row
""")
run(115,'b2l115',490,2780,1250,280,"""
101 130 231 173|stacked eyes then horizontal bridge low cup and oval|cup and bridge partly fused
218 133 267 180|crossed narrow eye with long tail left|tail passes below oval
300 137 389 162|low linked cups ending in small ring|right foot may enter ring
392 91 487 185|paired high bars with dark right loop then low angle and crossed drop|loop overlaps preceding row
503 110 642 162 37|pale backward high arch curling to foot then angle two slants and broad return|near erased at top
679 108 762 163 55|high eye over lower loop then short angle and crossing|tail very faint
817 78 934 165|ring two linked tall bars with right loop then angle and crossed eye|diagonal crosses below angle
942 97 1030 146|large curved hook with short low foot then angle and pinched crossing|foot open
1036 110 1139 167|bridge cup and eye turning down with thin tail|tail fades
""")
run(114,'b2left114',470,1050,430,800,"""
139 63 206 136|dark high open eye bends diagonally down right above a paler parallel and short dark dash|parallel may be surface line
169 161 193 190|small uneven ring with dark lower right rim|paler upper left possibly open
141 228 198 270|dark left arch beside pale small angled cup and dot|arch broken halfway
143 273 184 338|thin upright bridge between right hooks then sideways pinched loops|upper hook may meet pale trace
133 352 176 414|pale inward curl above two offset eyes touching diagonally|narrow link uncertain
143 448 173 530|small brown wedge then pale bends enclosing oval and cup|faint patch may conceal links
96 505 181 559|two long nearly horizontal strokes between curved outer rule and inward tips|rule overlaps possible loop on left
135 566 188 625|dark open spiral beside short bent bar with eyes at both ends|spiral might touch middle of bar
""")
run(114,'b2bottom114',1340,2310,820,430,"""
154 204 209 269|faint vertical curl then dark eye pinched to filled wedge below|curl nearly touches wedge
217 236 270 287|dark low oval then oblique stroke and broad cup below|cup separated or fading
278 244 338 317|downward angle beside two tall strokes joined low with left hook|join faint
375 234 455 303 38|slant into narrow crossed eye then small angle and two stacked loops|thin slant may be independent
493 231 596 282|large open right bend with three small pale inclined strokes and dark curled tip|inclines possibly paired
584 218 660 306|heavy wedge rising to eye on crossing with long staff and right loop plus small upper arc|arc apparently detached
696 224 728 248|isolated upward open cup|fine speck above unclear
""")
run(113,'b2m113',260,450,930,280,"""
95 107 168 175|pale long crossed bar with short left crest and oval on right|bottom touches darker stroke below
174 72 275 134 35|two high bars linked below right eye then low joined cups ending in ring|left head open
310 71 345 121|dark lower loop connected to small upper open curl|upper rim interrupted
348 63 455 118 57|angle three short declining traces and broad high return|one trace may form angle foot
512 78 645 107|four low shallow cups ending in dark oval|first two possibly bridged
658 57 772 123|stacked loops then cup short incline and very dark pinched rising stroke with thin tail|tail approaches next row
""")
run(113,'b2l113',260,830,930,300,"""
114 113 143 162|narrow stacked loops pinched in middle|upper loop slightly open
151 105 224 155|pale high hook over low connected bends and short cup|hook mostly lost
231 110 298 163|double curved loop beside pale falling eye|tail dissolves
339 72 419 149|faint low bend beside two tall bars with right curl then low short hook|bars appear to reach upper writing
423 106 496 157 22|low oval bridge and faint terminal falling curve|right end may close
518 47 598 127|pale cup then dark stepped crossed staff with upper eye and low hook|upper stroke nearly reaches previous bridge
598 76 729 133|small ring rising to doubled bend then low angle and narrow crossed eye beside green edge|tip near leaf outline seems separate
""")
g.write("""
## Guides and coverage
116 y1770 hits the previously sampled block opening. Took row immediately below (body about 1810), then last y2840 extending to right. 115 middle y1525 and bottom y2925 through ending above tiny dark fleck. 114 left outer bend top to bottom around x630 y1450, bottom outer bend left to right around x1750 y2570. No traversal implied. Gaps blank on left bend. Rule contact x566–575 y1555–1609. 113 y580 lies by row about y560, then final short row y950 rising to leaf. First-pass full contexts apply. Right continuations of middle rows and 116 lower row, balance of outer circuit and rows beyond sampled passages remain outside this batch. All gap values use next x0 minus current exclusive x1, horizontal rightwards only, endpoints in table.
""")
