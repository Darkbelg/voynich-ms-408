import sys
sys.path.insert(0,'tools')
from check_gq import COLS
MS='manuscript recognised: MS 408 (script and folder name); no plant'
G={
'F080':'y y n n n under fork 1 line none x x plain x x x x x x x x x x x x x x x none x none h/x/x/x|Body forms closed loop with small hole, narrows, then two crossing limbs; only a blind stalk stub above',
'F181':'y y y n n whole tap 1 plain none lower opp? plain stem unclear sessile? fine? x thread smooth none same? x x x x x x none none none h/h/x/x|Side branches carry rows of short strokes; whole may be one feathery leaf. Root bends sideways, lobed, ends in point',
'F044':'y y y n n whole fork? 1 plain none upper irr plain stem unclear stalk undiv x oval? scallop none x x x x x x x none none none h/h/x/x|Single blade begins exactly at a page fold; other branches are bare stubs; root ends in about five parallel fingers',
'F145':'y y y n n whole lumps 1 line? none unb none plain stem opp stalk undiv end? oval scallop none same x x x x x x none none none h/h/x/x|Two pairs and three blades at top; loops along margin; tips drawn out, often split; beaded root body with two thin roots',
'F007':'y y y n n whole many 1 plain? none unb? none plain stem unclear stalk? undiv x oval scallop none x x x x x x x none dots none h/h/x/x|One hanging blade whose tip runs into two ringed cup-like segments; stem end open; thin roots cross each other diagonally',
'F109':'y y n n n under fork 1 cut none x x plain x x x x x x x x x x x x x x x none x none h/x/x/x|Stalk stands in a socket on a flat oval top; three limbs, the middle one split again',
'F210':'y y n n n under fork? 1 line none x x plain x x x x x x x x x x x x x x x none x none h/x/x/x|Small ring where stalk enters; body flares to two rounded shoulders, then tapering limbs; page fold runs through',
'F073':'y y n n n under lumps? 1 cut none x x plain x x x x x x x x x x x x x x x none x none h/x/x/x|Six open-topped tubes stacked along body, stalk set in the top one; three or four thin roots below',
'F174':'y y y y n whole tap 1 plain? none unb none plain stem opp sessile undiv x narrow? scallop none same one 1 rays? x ball? x none none none h/h/h/x|Four pairs of drooping crescent blades; flower head tilted on swollen neck, small rounded petals around dotted centre, faint',
'F036':'y y y n n whole tap 1 scales? none fork? ring plain stem opp? stalk undiv x arrow smooth none x x x x x x x none none none h/h/x/x|Short stem gives two bare stalks and two bladed ones; brush-like fringe on root top; very long bending root',
'F138':'y y y n n whole many 1 plain? none lower irr plain top? unclear stalk? undiv? x round scallop? none same? x x x x x x none one? none h/h/x/x|Crown of overlapping rounded blades drawn as arcs; front ones have a central dot; single blades hard to separate',
'F241':'y y y n n whole many 2 plain none upper irr plain stem unclear stalk cut? x round? coarse? none x x x x x x x none none none h/h/x/x|One blade broken all round into narrow pointed strips; two thick stems with curved bare stubs; six roots with forked ends',
'F102':'y y n n n under tap 3? line? none x x plain x x x x x x x x x x x x x x x none x none h/x/x/x|Three tapering sections, each set into a ring on the next; short hairs along sides; bare stalk stubs above',
'F203':'y y y n n whole fork 1 line none unb none plain stem opp centre undiv x round scallop none x x x x x x x none none none h/h/x/x|Collar with row of small circles at stem base; right blade has a second scalloped edge inside; stem open above',
'F066':'y y y n n whole fork 3? plain none basal none plain base unclear stalk f3? x oval coarse none x x x x x x x none none none h/h/x/x|One blade, toothed and painted, with two large smooth unpainted lobes from its stalk; bare stalks beside it; knobbed root',
'F167':'y y n? y n? whole horiz 1 plain none lower alt plain x x x x x x x x x ends 3 cup? x ball? x none x none h/x/h/x|Two bodies: wide two-lobed base, crown of small scales above. Third outline at page edge is damaged, may be blade',
}
X={
'F080':'root|yes|n|n|none|whole|limbs cross below the loop as if twisted together|thick forked body with only a stalk stub',
'F181':'shortened|yes|n|n|touches|whole|-|root, stem and feathery foliage, no flower or fruit',
'F044':'shortened|yes|n|n|none|fold|blade starts abruptly at the fold where its stalk ends|root with one leaf and bare stalk stubs',
'F145':'shortened|yes|n|n|touches|whole|-|root, stem and seven blades, no flower or fruit',
'F007':'shortened|yes|n|n|none|whole|blade tip continues into two ringed segments|root with one leaf on an open-ended stem',
'F109':'root|no|y|n|none|whole|stalk sits in a socket on flat top|flat-topped forked root with bare stalk only',
'F210':'root|yes|y|n|touches|fold|outline interrupted at the page fold|flared root body with bare stalk only',
'F073':'root|no|y|n|none|whole|tubes open upward without anything rising from them|body of cut tubes ending in thin roots',
'F174':'complete|yes|n|n|touches|whole|swollen neck meets flower head off centre|root, stem, paired leaves and flower all drawn',
'F036':'shortened|yes|n|n|touches|cut|right blade passes behind the long root|root with two leaves and bare stalks',
'F138':'shortened|yes|n|n|touches|whole|right branch enters the leaf mass without visible blade stalks|root, branched stem and foliage, no flower or fruit',
'F241':'shortened|yes|n|n|none|fold|-|roots, thick stems, one leaf and bare stubs',
'F102':'root|yes|y|n|none|whole|body narrows into a ring and restarts, twice|tapering hairy body with bare stalk stubs only',
'F203':'shortened|yes|n|n|touches|hidden|root limb disappears under curled page; stem ends open|root with collar and two leaves, stem cut short',
'F066':'shortened|yes|n|n|touches|cut|two smooth lobes leave stalk below the toothed blade|root with one leaf and bare stalks',
'F167':'shortened|no|n|n|none|cut|third branch fades before reaching the outlined body|root, stem and flower heads, no certain leaf',
}
o=['\t'.join(COLS)]
for i,v in G.items():
    c,n=v.split('|'); c=c.split()
    r=[i]+c+[MS,n]
    assert len(r)==len(COLS),(i,len(r),len(COLS)); assert len(n.split())<=25,(i,len(n.split()))
    o.append('\t'.join(r))
open('readers/ms/b-F05.tsv','w').write('\n'.join(o)+'\n')
o=['\t'.join('id class sure cutface binding neighbour edge breaks deciding'.split())]
for i,v in X.items():
    r=[i]+v.split('|'); assert len(r)==9 and max(len(r[7].split()),len(r[8].split()))<=12,i
    o.append('\t'.join(r))
open('readers/ms/x-b-F05.tsv','w').write('\n'.join(o)+'\n')
