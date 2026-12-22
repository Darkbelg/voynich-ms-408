import sys; sys.path.insert(0,'tools')
from check_gq import COLS
M='manuscript known from project folder (MS 408)'
# id | root stem leaf flower fruit show rootform stems join runner habit branch surface | where insert attach divide ringend outline margin veins change | pos count form petals under form2 | climb marks extra | colours | name | note
L='x x x x x x x x x'; F='x x x x x x'
G=[
('F069','y y n n n under tap 1 step? none h h plain',L,'none x none','red-brown/x/x/x',M,'Root flat-topped with projecting corners; rootlets only on left side; stem is two short lines reaching the page edge.'),
('F122','y n y n n whole tap 0 line? none basal none plain','base unclear stalk undiv x oval coarse? none x','none none none','orange/green/x/x',M,'One large leaf, small teeth interrupted by longer finger-like projections; tapers straight into a small spindle root with thread tail.'),
('F175','y y y n n whole lumps? 1 line? none lower? opp? plain','stem mixed? centre undiv x oval smooth none same','none one? none','orange/green/x/x',M,'Seven teardrop blades, stalk ends inside concentric circles at the base; stem foot arches into two shoulders, each with an orange spindle.'),
('F230','y y? n n n under fork? 1 plain none h h plain',L,'none x none','red/x/x/x',M,'Thick bent root with lengthwise lines, blunt ends and one thin rootlet; short bare stalk with knob and wavy top; crosses fold.'),
('F043','y y y n n whole fork 2 plain? none basal? irr? plain','base? unclear stalk lob x round smooth none x','none dots? none','orange/green/x/x',M,'Three limbs down, two horn-like points up; left stalk bears a disc with six finger lobes, right stalk ends in bare fork.'),
('F096','y y n n n under fork? 1 plain none h h plain',L,'none x none','red/x/x/x',M,'Sloping root body with about four tapering limbs, one very long; bare S-curved stem reaches the page edge.'),
('F149','y? y? y n n whole? tuft? 0? plain? none basal none hair?','base unclear stalk? undiv x narrow spine? mid? x','none none none','uncoloured/green/x/x',M,'Three long bristly leaves; left on its own stalk, middle and right share one base; only a few curved strokes below.'),
('F202','n y y n n above x 1? x none unb? none plain','stem ring centre undiv on narrow coarse? side? x','none none none','x/green and uncoloured/x/x',M,'About nine long bodies with slanting strokes, stalks ending in discs; curved strips cross their ends; three stalks cut off above.'),
('F016','y y y n n whole fork 1 scales? none upper irr plain','stem unclear centre cut? x round smooth none x','none none none','orange/green/x/x',M+'; root brought a mandrake picture to mind','Root of two long leg-like limbs, one with toe-like strokes; hair-like strokes at crown; stalk line runs into the ten-lobed blade.'),
('F070','y y n n n under tap 1 line none h h plain',L,'none x none','brown/x/x/x',M,'Spindle root with small scalloped bulges on both sides and thread tail; stem is a short stub reaching the page edge.'),
('F123','y n y n n whole tap 0 plain? none basal none plain','base unclear stalk lob x arrow fine none x','none none none','red/green/x/x',M,'One triangular leaf with long tip and four long lobes pointing down; hatched pale patch where stalk meets root; dark thick paint.'),
('F176','y y y n n whole fork? 1 plain? none lower? opp? plain','stem mixed stalk lob x heart smooth? none same','none none none','brown/green/x/x',M+'; ivy came to mind','Six blades with long tip and rounded basal lobes; lower side stalks each fork into two blades; root swollen, then two or three legs.'),
('F231','y n y n n whole tap 0 plain? none basal none plain','base unclear stalk undiv x oval coarse none x','none none none','red/green/x/x',M+'; nettle came to mind faintly','Two overlapping toothed leaves, perhaps three; about three stalks from the root top; line of teeth visible inside upper leaf.'),
('F044','y y y n n whole fork? 1 plain? none upper? irr plain','stem unclear stalk? undiv x oval? fine? none x','none none none','brown/green/x/x',M,'Bent root ending in five or six fingers; stem with bare stubs and one leaf whose base disappears in the fold.'),
('F097','y y n n n under many 1 step none h h plain',L,'none x none','brown/x/x/x',M,'Broad shouldered crown with dark patch, eight to ten long curved roots; bare stem with a kink reaches the page edge.'),
('F150','y y y n n whole horiz 1 plain? none unb none plain','stem ring stalk? f5? end oval coarse? none x','none none none','orange/uncoloured/x/x',M,'Five toothed blades spread from the top of one bare stem; horizontal root with fine rootlets above and below.'),
]
with open('readers/ms/a-F05.tsv','w') as f:
    f.write('\t'.join(COLS)+'\n')
    for i,a,b,c,col,n,note in G:
        r=[i]+a.split()+b.split()+F.split()+c.split()+[col,n,note]
        assert len(r)==len(COLS),(i,len(r)); assert len(note.split())<=25,(i,len(note.split()))
        f.write('\t'.join(r)+'\n')
X='''F069|root|yes|n|n|none|cut|stem lines stop at the page edge|root body with only a bare stem stub
F122|shortened|yes|n|n|touches|whole|-|root and one leaf joined, no flower
F175|shortened|yes|n|n|touches|whole|stalks end inside circles on the blades|root, stem and leaves joined, no flower
F230|root|yes|n|n|none|fold|left stalk line lost in fold; stalk top ends wavy|root body with only a short bare stalk
F043|shortened|yes|n|n|none|whole|right stalk ends in a bare fork|root with one leaf and one bare forked stalk
F096|shortened|no|n|n|none|cut|bare stem runs out at the page edge|root with long bare stem, no leaves
F149|shortened|no|n|n|touches|whole|left leaf stalk not joined to the other two|leaves from base with a few root-like strokes
F202|prepared|no|n|y|none|whole|curved strips cross body ends; upper stalks end open|strips across bundles of long stalked bodies
F016|shortened|yes|n|n|touches|whole|side twigs end bare|root, stalk and one leaf joined, no flower
F070|root|yes|n|n|none|cut|stem lines stop at the page edge|root body with only a bare stem stub
F123|shortened|yes|n|n|touches|whole|-|root and one leaf joined, no flower
F176|shortened|yes|n|n|touches|whole|-|root, stem and leaves joined, no flower
F231|shortened|yes|n|n|touches|whole|stalks not clearly matched to separate leaves|root and large leaves joined, no flower
F044|shortened|yes|n|n|none|fold|leaf base lost where stalk reaches the fold|root, stem and one leaf, no flower
F097|shortened|no|n|n|none|cut|stem kinks and runs out at the page edge|root with long bare stem, no leaves
F150|shortened|yes|n|n|touches|whole|-|root, stem and leaves joined, no flower'''
with open('readers/ms/x-a-F05.tsv','w') as f:
    f.write('\t'.join('id class sure cutface binding neighbour edge breaks deciding'.split())+'\n')
    for l in X.split('\n'):
        p=l.split('|'); assert len(p)==9 and max(len(p[7].split()),len(p[8].split()))<=12,p
        f.write('\t'.join(p)+'\n')
