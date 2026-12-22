import sys; sys.path.insert(0,'tools')
from check_gq import COLS
N='Voynich manuscript'
F='x x x x x x'.split() # pos count form petals under form2
def r(id,head,stem,leaf,marks,extra,col,note):
    v=[id]+head.split()+stem.split()+leaf.split()+F+['none',marks,extra,col,N,note]
    assert len(v)==len(COLS),(id,len(v),len(COLS))
    assert len(note.split())<=25,(id,len(note.split()))
    return '\t'.join(v)
# head: root stem leaf flower fruit show rootform stems join runner
# stem: habit branch surface ; leaf: where insert attach divide ringend outline margin veins change
A=[
r('F143','y y y n n whole horiz 1 plain none','unb? none? plain','stem? unclear sessile? fine x thread? smooth? none? same?','none','none','brown/green/x/x','dense plume of many feathery shoots on one short stem; swollen root corner runs sideways and splits into three pointed ends'),
r('F196','y y y n n whole horiz 1 plain none','unb none plain','stem opp? stalk undiv end oval smooth side same','none','none','orange-brown/green/x/x','one pair of blades below, three blades together at the top; each tip a small curled point; many hair roots on the short body'),
r('F010','y n y n n whole many 0 cut none','basal none x','base unclear stalk undiv x oval fine none same','dots?','none','red-beige/green/x/x','rimmed open top like a pot; about seven stalks rise from inside, three carry blades, the others end bare'),
r('F064','y y y n n whole fork? 1 line? none','unb none plain','stem opp stalk cut x round? smooth none same','none','none','red-brown/green/x/x','thick waisted root body with toe-like lobes and pale claw-like roots; round blades with four long curved fingers; stem ends bare'),
r('F117','y y y n n whole many 1 plain none','unb none plain','stem opp stalk undiv x oval? fine none same','none','none','orange-beige/green/x/x','three pairs of triangular blades with straight broad base; a further blade above the stem tip, its end at the page edge'),
r('F170','y y y n n whole tap 1 plain none','unb? none plain','stem? unclear sessile? undiv? x oval? smooth? none same?','none','none','orange-brown/green/x/x','overlapping pointed blades form one large bud-shaped mass on a short bare stem; could also be read as one toothed blade'),
r('F224','y? y y n n whole? many? 1 plain none','unb none plain','top? ring? sessile undiv end narrow fine none same','none','none','uncoloured/green/x/x','four painted blades at the stem top; an unpainted double line runs out to the right below them; faint forked root ends'),
r('F037','y n y n n whole fork? 0 plain none','basal none x','base unclear mixed? lob x round? fine none same','none','none','brown/green/x/x','hairy rounded root body, narrowed, then larger body with long crossing limbs; two overlapping blades with pointed lobes; one stalk ends open upon the blade'),
r('F091','y y? n n n under horiz 1? step? none','x x plain','x x x x x x x x x','none','none','brown/x/x/x','bent horizontal body with short hair roots and curled unpainted end; short upright stub without leaves, closed by a line above'),
r('F144','y y y n n whole tap? 1 plain none','unb none plain','stem opp? centre? undiv x round? scallop none same','one?','none','red-orange/olive green/x/x','two pairs of blades and one on top; pale unpainted slit in each blade where the stalk ends; row of rootlets under root'),
r('F197','y y y n n whole tap 1 line none','fork alt? plain','stem ring? stalk? f5? end narrow smooth none same','none','none','light brown/green/x/x','stem divides low into two arms, each ending in five narrow pointed blades spreading from one point'),
r('F011','y n y n n whole many 0 cut none','basal none x','base unclear centre undiv x round scallop none same','none','none','beige/green/x/x','four stalks lie on an oval top surface; about eight long roots with knobs along one side run to the right page edge'),
r('F065','y n y n n whole fork 0 plain none','basal none x','base opp? stalk undiv x oval scallop none same','none','none','pale beige/green/x/x','two blades on two stalks from a long-necked body dividing into two limb groups; one root crosses the neighbouring root'),
r('F118','y n y n n whole many 0 plain none','basal none x','base unclear stalk? cut x round fine none x','none','none','beige/green/x/x','one blade with seven lobes set straight on the root neck; lobes might be separate blades'),
r('F171','y y y n n whole horiz? 1 plain none','unb none plain','stem alt? stalk lob x round smooth none same','none','none','orange-brown/green/x/x','three-lobed blades, three left, three right, one on top; slanting root with parallel rootlets from its underside; lowest stalk starts near root'),
r('F225','n n y n n organ x x x x','x x x','x x stalk cut? x round scallop none x','none','none','x/green/x/x','one blade with about five scalloped lobes; long curved stalk enters a deep notch near the middle of the blade'),
]
open('readers/ms/a-F02.tsv','w').write('\t'.join(COLS)+'\n'+'\n'.join(A)+'\n')
H='id class sure cutface binding neighbour edge breaks deciding'.split()
X='''F143|shortened|yes|n|n|none|whole|-|root and leafy stem drawn, no flower or fruit
F196|shortened|yes|n|n|touches|whole|-|root, stem and leaves, no flower or fruit
F010|shortened|yes|y|n|none|whole|several stalks end bare, stalks emerge from inside an open rim|large root with short stalks, some cut off, few leaves
F064|shortened|yes|n|n|none|whole|stem ends bare above the leaf pair|large root, short stem ending bare, two leaves
F117|shortened|yes|n|n|touches|cut|top blade stands clear of the stem tip|root, stem and leaves, no flower or fruit
F170|shortened|yes|n|n|none|whole|-|root, short stem and leaves, no flower or fruit
F224|shortened|no|n|n|none|whole|unpainted double line leaves the stem below the leaves|leafy stem with small forked root ends
F037|shortened|yes|n|n|none|whole|one stalk ends with open oval upon the blade|very large root with only two leaves
F091|root|yes|n|n|none|whole|leafless stub stops short above the root|root body with bare stub, no leaves
F144|shortened|yes|n|n|touches|whole|stalk lines stop short within the stem|root, stem and leaves, no flower or fruit
F197|shortened|yes|n|n|touches|whole|-|root, stem and leaves, no flower or fruit
F011|shortened|yes|y|n|none|cut|stalks lie on top of the cut surface, bases visible|large root with cut top and only four leaves
F065|shortened|yes|n|n|touches|whole|-|large root with only two leaves
F118|shortened|yes|n|n|none|whole|blade sits directly on the root neck|root with one leaf, no flower or fruit
F171|shortened|yes|n|n|none|whole|-|root, stem and leaves, no flower or fruit
F225|leaf|yes|n|n|none|whole|-|single stalked blade without root or stem'''.split('\n')
for l in X:
    p=l.split('|'); assert len(p)==9 and len(p[7].split())<=12 and len(p[8].split())<=12,p
open('readers/ms/x-a-F02.tsv','w').write('\t'.join(H)+'\n'+'\n'.join(l.replace('|','\t') for l in X)+'\n')
