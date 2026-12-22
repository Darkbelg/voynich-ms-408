"""Build the MS 408 Forms study font with fontTools. All outlines in this file are original."""
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import base64, csv, hashlib
P=Path(__file__).resolve().parent
font=FontBuilder(1000,isTTF=True)
outlines={}; metrics={}; cmap={}; ligs=[]
def add(key,width,parts,name=None):
    if not name:
        name='uni%04X'%ord(key)
    if len(key)==1:cmap[ord(key)]=name
    pen=TTGlyphPen(None)
    for dx,dy,d in parts:
        hole=d.startswith('!')
        rec=RecordingPen()
        parse_path(d.lstrip('!'),rec)
        area=AreaPen()
        rec.replay(area)
        draw=TransformPen(pen,(1,0,0.038,1,dx,dy))
        rec.replay(ReverseContourPen(draw) if (area.value>0)!=hole else draw)
    glyph=pen.glyph()
    glyph.recalcBounds(None)
    if parts:glyph.flags[0]|=0x40
    outlines[name]=glyph
    metrics[name]=(width,glyph.xMin)
    return name
def simple(key,width,*paths):
    add(key,width,[(0,0,p) for p in paths])
def sub(parts,x=0,y=0):
    return [(x,y,p) for p in parts]
add('',490,sub(['M45 0V630H425V0Z','!M83 38H387V592H83Z']),'.notdef')
add(' ',240,[],'space')
simple('₁',250,'M32 87L118 145H149V-79L211 -86V-110H35V-86L102 -78V91L47 63Z')
simple('₂',250,'M28 75Q45 143 122 143Q201 143 201 78Q201 32 146 -11L77 -69H216L205 -110H27V-80L114 -1Q154 38 154 73Q154 110 116 110Q77 110 53 60Z')
cup=['M211 191Q173 175 120 159Q44 119 74 75Q113 33 187 68L199 45Q121 -18 51 24Q4 54 28 118Q54 193 201 215Z']
bar=['M88 188Q285 200 451 212L415 163Q252 153 89 148Z']
def cups(offset=0,extra=0):
    return sub(cup,offset)+sub(cup,offset+221+extra)+sub(bar,offset)+([(offset,0,f'M350 201L{450+extra} 211L{421+extra} 166L350 161Z')] if extra else [])
add('◆',461,cups())
add('◉',461,cups()+sub(['M182 178Q355 298 299 364Q282 378 256 351Q226 310 258 287L239 270Q167 294 219 367Q285 448 338 387Q405 295 200 162Z']))
add('●',222,sub(cup))
simple('◇',397,'M14 156Q107 278 235 299Q237 116 257 -279L237 -320Q214 -286 198 -12L185 240L64 169Q208 194 383 175L388 144Q182 144 25 120Z')
ring=['M25 103Q21 178 106 209Q188 242 230 179Q268 112 202 42Q155 -8 75 20Q25 37 25 103Z','!M76 104Q75 58 128 58Q184 56 198 127Q208 189 146 172Q80 163 76 104Z']
add('▲',265,sub(ring))
simple('★',301,'M42 57Q-3 116 66 172Q92 198 157 199Q68 298 149 369Q207 419 268 369Q328 310 223 224L202 204Q242 152 188 63Q116 -27 42 57Z','!M153 307Q151 278 188 243Q273 319 228 341Q176 359 153 307Z','!M147 157Q65 147 76 85Q101 44 143 78Q176 118 147 157Z')
simple('✚',271,'M204 120Q168 -64 42 -228L-19 -294Q-40 -302 -28 -271Q135 -66 166 57Q70 -14 33 63Q-6 145 79 208Q142 244 189 193Q270 99 130 -97L168 60Z','!M154 121Q130 210 77 147Q36 102 83 82Q120 71 154 121Z')
simple('▼',165,'M14 158L55 210Q76 127 148 47L118 9Q58 39 14 158Z')
simple('▷',321,'M23 150L65 188Q116 40 170 63Q256 98 248 222Q244 288 189 275Q150 262 162 231L147 215Q84 267 154 311Q241 360 278 272Q326 142 201 36Q95 -49 23 150Z')
simple('◈',246,'M14 168L47 208L116 99Q199 196 175 268Q157 320 88 257L67 278Q158 389 210 302Q257 209 135 72L166 49L133 9Q92 7 14 168Z')
simple('✦',300,'M49 34Q-8 71 38 167Q90 249 182 181L216 230Q225 153 287 50L258 13L198 106Q112 -19 49 34Z','!M168 141Q116 212 70 127Q43 60 103 69Q141 82 168 141Z')
simple('□',245,'M48 250Q22 353 89 400Q186 468 210 353Q224 303 155 193Q220 180 234 109L204 84L134 149Q111 -1 -20 -183L-37 -156Q68 24 83 174Z','!M112 231Q213 371 143 372Q72 369 112 231Z')
simple('◐',291,'M11 231L274 245L254 199L139 192L88 192L0 183Z','M106 204L154 204L270 43L225 15L129 152L59 24L19 55Z')
simple('▽',276,'M206 117Q198 -101 42 -280L29 -252Q168 -71 158 57Q70 -14 28 63Q-2 176 115 205Q31 286 126 375Q212 447 241 346Q252 280 173 212Q213 170 206 117Z','!M144 123Q117 210 68 133Q43 69 92 77Q116 75 144 123Z','!M136 245Q230 326 171 350Q107 321 136 245Z')
# Each upper-left treatment reuses the same shaft and the same right branch.
def tall(k,state):
    crossed=k in '◣◤'; turn=k in '△◬◤'
    x=279 if crossed else 236 if turn else 179
    arm=650 if k=='◬' else 167
    s=x+arm
    parts=sub(['M-23 523Q-19 342 -29 30L-16 -7L23 22Q20 358 24 523Z',
               f'M-20 518L{arm+12} 534L{arm+16} 489L-14 471Z'],x)
    if state==1:
        parts+=sub(['M-22 498Q-34 615 -1 668L21 663L21 492Z'],x)
    elif state==2:
        parts+=sub(['M-8 473Q-212 471 -154 551Q-95 623 30 666L20 496Z',
                    '!M-28 518L-21 605Q-128 560 -108 532Q-89 520 -28 518Z'],x)
    parts+=sub(['M-15 493Q-49 629 44 674Q163 728 182 626Q191 528 5 488Z',
                '!M23 542Q146 568 136 618Q126 665 66 630Q23 607 23 542Z'],s)
    if turn:
        parts+=sub([f'M{arm-20} 508Q{arm-8} 393 {arm-11} 356Q{arm-10} 310 20 326Q-231 367 -211 260Q-201 218 -136 227L-130 245Q-220 271 -126 300Q-68 308 29 289Q{arm+36} 254 {arm+32} 363L{arm+22} 514Z'],x)
    else:
        parts+=sub(['M-24 502Q-11 290 -24 43L-11 6L68 38L65 59L25 57L20 511Z'],s)
    if crossed:parts+=cups(2,336 if not turn else 245)
    width=max(s+199,818 if crossed and not turn else 730 if crossed else 0)
    if not state:return add(k,width,parts)
    return add(k+'₀',width,parts,'uni%04X.tip%d'%(ord(k),state))
for k in '■△◣◤◬':
    base=tall(k,0)
    for state in (1,2):
        shape=tall(k,state)
        ligs.append(f'sub {base} uni{0x2080+state:04X} by {shape};')
# Draw the uncommon covers in the orientation used by parallel/samples.js.
simple('◩',407,'M33 292L87 330L102 171L362 336L379 304L65 86Z','M55 132L84 170L177 24L142 6Z')
simple('▣',408,'M36 8Q262 56 220 301Q194 486 298 535Q393 548 374 444Q352 382 264 338Q318 61 36 -20Z',
       '!M262 397Q366 456 320 493Q253 470 262 397Z',
       'M244 320L79 290L44 350L88 163L137 152L111 260L245 275Z')
simple('◫',414,'M26 223Q187 281 227 91L375 81L366 38L197 43Q151 226 27 184Z',
       'M302 183L335 229L368 196L325 153Z')
simple('◍',287,'M77 266Q208 297 249 175Q291 62 178 15Q37 -5 19 102Q19 178 138 121L176 76Q260 146 160 193L73 221Z','!M68 85Q84 47 126 60Z')
simple('⊞',711,'M24 414Q109 623 314 457Q476 532 447 358Q421 286 337 319L309 372Q246 421 105 477L52 391Z',
       'M134 11L155 269Q155 391 371 397Q523 397 502 314L431 217L358 170L435 272Q506 375 296 340Q181 322 192 245L168 17Z',
       'M176 269Q195 162 310 218Q376 266 334 422Q304 605 451 626Q556 640 535 554Q514 489 381 465Q448 193 289 161Q193 122 149 238Z',
       '!M377 514Q490 545 496 573Q434 622 377 514Z',
       'M444 288L511 218Q576 304 645 239Q707 168 618 116Q538 72 504 175L413 254Z','!M550 189Q594 105 630 191Q596 245 550 189Z')
simple('⊠',633,'M19 157L57 196L87 50L237 57L409 310L593 60L565 22L413 233L265 10L45 8Z',
       'M166 186Q115 266 194 315Q322 361 258 214L213 173L220 222Q269 299 192 272Q158 248 185 214Z')
simple('⊕',466,'M70 56L126 130L331 78L272 20Z','M297 70L347 405L93 345L146 213L98 187L33 379L410 453L374 49Z')
simple('⊗',378,'M20 312L57 351L340 49L310 13Z','M47 29L326 356L354 321L85 8Z')
simple('✧',719,'M191 33L191 367Q34 298 36 439Q74 542 295 462Q281 634 410 619Q512 582 352 466L333 313L284 228L181 286L191 344L261 286L292 354L293 419Q134 485 82 431Q77 364 228 412L229 34Z',
       '!M342 503Q426 566 388 582Q340 582 342 503Z',
       'M305 448L512 422Q501 576 627 539Q706 477 550 383L502 290Q644 379 664 249Q642 130 399 202L477 391L306 407Z',
       '!M556 449Q664 497 583 506Q557 500 556 449Z','!M463 232Q640 196 608 267Q556 294 463 232Z')
simple('◎',352,'M108 0L119 543L218 555Q212 686 303 684Q388 632 266 531L220 326L145 301L144 18Z',
       '!M252 592Q331 651 275 646Q245 641 252 592Z','!M151 354L185 363L216 510L153 502Z','M35 291L67 291L73 30L29 0Z')
simple('◌',618,'M258 0L252 365L338 359L327 502L438 542Q426 716 543 689Q624 628 489 530L500 399L415 417Q430 296 309 310L298 20Z',
       '!M479 576Q565 631 520 653Q476 657 479 576Z','!M369 468L452 446L444 506L367 491Z','!M361 429L380 421L387 372L367 357Z',
       'M202 5L203 354L238 336L242 21Z','M337 455L151 415Q154 253 80 265Q-10 294 115 412Q103 539 41 415L14 388Q76 593 152 459L341 502Z','!M112 360Q45 301 94 312Z')
simple('▥',1050,'M207 60L194 621L227 640L245 53Z','M242 627L103 574Q95 508 257 527L351 544Q340 728 448 680Q506 631 389 563Q419 428 268 428Q22 400 63 311L868 350Q825 517 930 518Q1063 486 906 333L897 75L849 83L868 308L46 264Q-56 411 237 462Q360 464 345 501Q47 439 62 594L219 676Z',
       '!M387 599Q444 631 422 647Q385 654 387 599Z','!M897 384Q998 489 917 476Q882 459 897 384Z',
       'M159 5Q89 104 239 122L371 131L338 78L183 79L182 20Z','M712 12Q637 119 766 124L1029 140L992 90L762 81L757 5Z')
simple('▨',448,'M109 5L130 578L163 597L153 22Z','M134 562L305 533Q272 672 365 679Q477 693 410 563L348 517Q378 344 236 380Q-67 459 102 304L260 302L265 1L220 13L212 262Q-6 226 27 368Q44 466 226 427Q315 403 300 488L136 514Z',
       '!M338 559Q442 636 375 643Q326 642 338 559Z')
simple('▩',968,'M112 7L97 488L694 523Q676 728 794 691Q904 637 742 530L753 468Q807 505 870 450Q952 563 953 466Q887 325 843 400Q784 487 696 357Q613 319 610 403Q608 445 699 477L141 444L154 16Z',
       '!M735 575Q834 644 765 651Q724 640 735 575Z',
       'M18 224Q12 408 205 335Q764 192 852 397L890 378Q805 153 240 284Q25 360 44 227Z')
simple('∧',335,'M14 30L153 257L313 41L268 4L155 181L57 12Z')

# The unqualified arch and bowl leave the slant count unspecified.
def group13(key,n):
    pen=TTGlyphPen(None)
    x=0
    for part in '✦'+'▼'*n+'▷':
        outlines[cmap[ord(part)]].draw(TransformPen(pen,(1,0,0,1,x,0)),None)
        x+=metrics[cmap[ord(part)]][0]
    name='uni%04X'%ord(key)
    cmap[ord(key)]=name
    glyph=pen.glyph()
    glyph.recalcBounds(None)
    outlines[name]=glyph
    metrics[name]=(x,glyph.xMin)
for n,key in enumerate('◢⚀⚁⚂'):
    group13(key,n)

font.setupGlyphOrder(list(outlines))
font.setupCharacterMap(cmap)
font.setupGlyf(outlines)
font.setupHorizontalMetrics(metrics)
font.setupHorizontalHeader(ascent=805,descent=-350,lineGap=30)
font.setupNameTable({'familyName':'MS 408 Forms','styleName':'Regular','uniqueFontIdentifier':'MS408Forms-Regular-1.0','fullName':'MS 408 Forms Regular','psName':'MS408Forms-Regular','version':'Version 1.000'})
font.setupOS2(sTypoAscender=805,sTypoDescender=-350,sTypoLineGap=30,usWinAscent=830,usWinDescent=365,fsType=0)
font.setupPost()
font.setupMaxp()
addOpenTypeFeaturesFromString(font.font,'languagesystem DFLT dflt; languagesystem latn dflt; feature rlig {'+' '.join(ligs)+'} rlig;')
font.font.recalcTimestamp=False
font.font["head"].created=font.font["head"].modified=3880656000
font.font["head"].fontRevision=1
font.save(P/'MS408Forms.ttf')
print('Built',len(outlines),'glyphs', ''.join(chr(c) for c in cmap))
