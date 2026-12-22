f=open('A.tsv','w')
g=open('A.md','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
print("""# Supplement A, reader 04
Native TIFF coordinates left top to exclusive right bottom. Each run below gives union box and then exact first and last observed span boxes. Approximate ink envelopes, order spatial only. No numerical gaps. Crop filename scan_x_y_width_height.png in original orientation, reproducible by crop.py from project root with these five numbers. Local neighboring rows and rules shown. 
## 114 57v 114_57v_1006187.tif
114_450_250_1040_960.png. From outer at x1410 toward left then down to b2left114 at y1113. Reverse equally possible. Exterior diagonal x768–889 y551–687 is outside from pass one, no clear further separate marks near quadrant. Several faint interruptions in rules, no clear missing strip in written track. Other three quadrants not extended here.""",file=g)
def run(l,s):
 n,x,y=(114,450,250) if l=='arc' else (113,250,300)
 boxes=[]
 for i,a in enumerate(s.strip().splitlines(),1):
  a,b,c,d,desc=a.split(' ',4)
  obs,_,alt=desc.partition('/')
  box=(x+int(a),y+int(b),x+int(c),y+int(d))
  boxes.append(box)
  print(n,'57v' if n==114 else '57r','04','s1A'+l,i,*box,obs,alt,'','observed',sep='\t',file=f)
 print('- s1A'+l,*[fn(z) for fn,z in zip([min,min,max,max],zip(*boxes))],boxes[0],boxes[-1],file=g)
run('arc',"""
855 122 911 180 high backward arch with sharp return beside low angular eye/lower corner faint
795 156 823 199 dark upper curl and separate low bent foot/possible thin link
757 197 792 222 squared angle open down right
676 214 723 272 high narrow hooked sweep with outward toe then tilted oval/oval left edge doubled
608 264 674 319 open low cup pinched bend and larger doubled hook ending in pointed foot/left two close but separate
548 340 586 378 pale arch turning inward to dark eye/outer end fades
508 366 542 455 triangular dark head plus crossing bar and fine long drop/lower tip broken
429 418 504 466 short barred cup then large inverted bend curling out at right/near contact
409 502 440 537 broad horizontal turning sharply down right/faint diagonal nearby
328 544 387 625 long arch over three short roughly parallel bars/first may turn upward
270 634 342 704 short bar over cup then high thin arch beside low angle/missing link possible
239 713 292 762 dark open arch then lighter angular foot
204 770 272 857 pair of cups then pale lower curl under tall dark arch/thin cross trace may be surface
""")
print("""
## 113 57r 113_57r_1006186.tif
113_250_300_2160_770.png and overlapping 113_990_340_1420_540.png. Inspection to right, following visible levels rather than assuming continuation through flower. First two levels in top113, b3top113 and b3next113. Numbers below local to these levels.""",file=g)
run('03',"""
82 126 165 186 triangle with long faint downstroke then low oval/right edge uncertain
182 82 336 156 high narrow bend near upper hook, three short strokes then pinched lobes and thin drop/high line could touch previous level
360 116 525 150 two pale cups faint bridge and ring/central foot almost gone
543 78 593 160 tall bar with short right cap beside low hanging eye
618 111 697 164 triangle on drop linked to dark oval/tip nears ring below
703 68 789 138 two tall bars under right loop then shallow cups and ring/bar crosses near upper bridge
793 87 849 136 filled upper eye narrowing to dark foot then angle
890 86 1022 130 dark bridge two cups and pale falling eye/last bend obscure
1061 45 1177 116 ring short slant tall hooked bar cup and dark oval/upper loop faint
1180 61 1245 127 pinched tall lobes and hanging curve/thread runs toward lower eye
1280 56 1441 117 four low declining cups then narrow double loop and drop/last faint
1492 74 1619 105 pale linked cups becoming dark at right/individual closures unclear
1625 54 1694 110 narrow stacked bends and hanging eye/possible overlap below
1740 51 1856 85 pale bridge and two low cups then oval
1862 13 1961 81 narrow tall stroke bent at top then pale cup and ring/upper line indistinct
1971 26 2039 91 rising eye pair then falling line with small bar across foot/lower bar possibly separate
""")
run('04margin',"""
25 168 49 231 isolated pale vertical smear darkening centrally/possibly surface abrasion
""")
run('04',"""
97 189 205 232 stacked loops angle cup then dark ring
214 169 257 220 broad raised arch with small lower hook/return faint
278 181 418 218 three low cups then oval and faint rising curl
415 139 515 211 dark paired stems with crossing above, linked cups and hanging eye/left head close to row above
557 170 667 207 shallow bridge cup and round eye under long drop/possible contact
684 149 752 216 small eye dark upright pinched loop then faint descending eye
791 161 864 225 triangular cross with thin drop linked to ring
858 126 978 190 high paired loop heads joined to tall bars three low bends then eye
985 138 1042 185 pale double bend and falling arch/ends indistinct
1081 108 1220 177 shallow cups then faint paired tall bars with right loop over linked cups and ring
1228 125 1287 199 stacked loops and hanging eye near blue streak/colour may interfere with tail
1330 105 1472 176 ring tall joined bars and right loop two cups and dark oval
1478 117 1562 175 stacked eyes hanging tip then separate fleck/fleck not necessarily related
1583 97 1730 164 bridge and tall pair with curling cap then low cups
1739 106 1801 155 stacked loops and faint drop
1824 117 1934 146 pale cup darker bar and pair of cups/bridge faint
1942 92 2003 154 narrow double bend and hanging eye
""")
print("""
b2m113 contains the short fifth level from x355 to 1032. No clear separate extension along that level. Adjacent row beginning below at x345 curves gently upward. At x1040 the wider vertical interval could instead indicate alignment with the preceding level. Not joining those by assumption.""",file=g)
run('06',"""
94 290 161 374 angular head on tall descending fork with second pale shaft/upper stroke close to previous line
164 337 264 369 low bridge with faint feet then cup and ring
263 314 361 366 dark stacked lobes low angle and tall thin returning curl/faint tail
395 269 494 344 ring paired tall bars with high loop then low angle
495 289 533 352 dark upper lobe pinched into lower hook with thin downward tail
558 300 613 332 two pale low cups/possibly joined
612 263 755 326 bridge crossed by high linked pair then two cups and low dropping eye/right eye faint
795 236 918 318 ring and tall shafts under right curl then two dark low cups
920 255 986 304 stacked open lobes and low angle
1019 251 1117 300 thin doubled bend ring and shallow cup
1106 211 1215 291 triangle linked high to right curling bar then two rings/right ring fades near blue
1270 202 1354 288 low oval and tall crossed staff stepped to right loop
1320 251 1430 300 low bridge and eye with small dark spot within/right tip uncertain
1476 237 1546 285 pale pinched curve then cup/light ink
1572 178 1634 267 two tall thin bars with right curling cap then cup/left shaft almost lost
1648 204 1764 263 double curve angle two slants under broad return
1812 157 1903 248 low ring and thin slant under horizontal bar rising to dark hook then oval/hook may stand apart
1907 190 2005 249 pale upper arch above small low bends then tall pinched hook/weak lower edge
""")
run('07L',"""
126 391 209 436 open double curve angle and two faint slants
216 376 258 424 high backward curl with very pale foot
284 373 395 425 short dark raised stroke over bridge and two cups
397 361 467 423 heavy top eye joined to open squared lower bend then faint falling eye
500 366 586 410 triangular cross on long drop linked to oval
586 325 665 392 high angled bars with right loop then low cups
660 338 735 397 stacked dark lobes and thin falling eye
765 349 848 380 three faint cups dark in middle
832 312 943 388 two high loop heads on joined shafts then shallow angle and falling eye near blue
""")
run('07R',"""
1278 282 1406 355 eye paired upright bars under curl then low bridge and ring
1411 292 1447 342 narrow high double curl
1497 300 1583 347 small raised hook above low foot then two cups
1590 273 1673 350 faint tall pair with curved tip cup and hanging eye
1689 258 1769 330 tall faint shafts left and right hooks then shallow cup
1769 281 1833 339 double lobe and descending eye
1860 241 1968 311 oval beside tall bars under small curl then two cups
1973 241 2041 294 narrow double bend and long sloped bar ending in high eye
""")
run('08L',"""
111 439 259 505 pale left loop dark bars linked to right loop then angle two slants under arch
274 431 382 488 raised pale dash over low paired bridge and two cups
392 425 454 493 dark double loop and faint falling eye
484 429 554 483 pinched high bend cup under descending thread
554 405 699 479 dark foot and cup stacked angular eyes then long drop
727 385 815 450 filled bend paired bars with fine loop and bridge
816 390 924 446 dark low cups joined to heavy high double lobe then angle
""")
run('08Rend',"""
1919 311 1986 378 low cup and short incline beside dark pinched upright
1986 311 2066 380 angle and crossed bend rising into loop with falling thread
""")
run('09L',"""
118 504 259 561 ring upright bent stem angle two slants and large raised hook
283 496 427 549 short high arch over cup bridge cup and dark oval
442 469 555 533 filled eye low bridge with two crossed shafts and oval/upper loop nears prior level
579 471 682 521 broad pointed return angle and narrower return
702 470 760 526 pale eye with crossing tail
786 460 886 504 stacked dark lobes angle two short slants
893 449 981 518 filled upper eye over pinched base then falling curve near green
""")
run('09R',"""
1294 433 1394 484 high double bend low dark bridge and shallow cup
1396 417 1516 493 low bridge pierced by looped pair then cup and falling eye
1542 414 1675 470 stacked eyes angle two short slants and wide high curl
1703 398 1845 455 three low cups then heavy rising bend with faint eye beside it
1885 367 1985 431 short paired bars crossed vertically followed by bridge and curl/possible contact above
1987 375 2062 444 low bend then stacked pale eyes and falling hook
""")
run('10L',"""
109 589 184 640 triangle with pale drop linked to dark ring
190 553 260 619 low cup below linked high loops
254 582 352 630 bridge cup and low hanging eye
374 536 508 616 paired high stems with right loop cup double lobe then falling eye
550 530 632 580 raised small hook over bridge and cup/crossing may continue into final row
634 523 766 578 tall stacked loops angle two pale slants and broad curl just before green
""")
run('10R',"""
1261 500 1405 544 faint high hook two cups short stroke and oval
1417 486 1522 546 large backward hook then hanging eye
1542 466 1624 538 faint paired high bars then cup and dark oval
1626 486 1676 536 broad raised return with low foot
1707 484 1785 543 pale eye with thin drop and low bridge
1768 440 1909 540 two tall looped bars then cups and falling eye
1904 427 1978 510 long bars with high curls to either side
1970 415 2073 501 rising line to small loop above dark crossed low bar and pale oval/may be offset level
""")
print("""
113_250_300_1100_770.png also covers left block. At 08R flower covers x1582–2147, new continuation begins x2169. Last left level b2l113 x374–989 already traced. The dark dash beside flower around x1280 y785 and dots at x1458 y941 and x285 y754 are not clearly writing. Several strokes are pale but no definite continuous lost strip identified. No continuation through leaves or across flower assumed. No further apparent rows below in this crop. Earlier rough row count was high, twelve visible levels at left with differing alignment right. No additional clear target stretch identified, uncertain fine traces remain.""",file=g)
