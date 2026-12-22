import sys
sys.path.insert(0,'tools')
from check_gq import COLS
V='Voynich manuscript recognised from the script'
NF='x x x x x x'
# id root stem leaf flower fruit | show rootform stems join runner habit branch surface | where insert attach divide ringend outline margin veins change | flower six | climb marks extra
R=[
('F042','y y y n n whole fork? 1 step? none upper? alt? plain stem? unclear stalk undiv x round scallop? none x',NF,'none none none',V,'Heart-shaped root body drawn into four pointed tails; one blade; second stalk is a short open stub.'),
('F143','y y y n n whole horiz 1 plain none lower? irr plain stem unclear sessile? fine? x thread? smooth? none same?',NF,'none none none',V+'; fern or heath in general came to mind','Dense bush of bristly shoots; root is a long horizontal bar from a basal knob, ending in two or three claw-like limbs.'),
('F005','y n? y n n whole many 0? scales? none basal none plain base unclear stalk undiv x oval smooth? none x',NF,'none none none',V,'Row of small loops at crown; five stalks, only one carries a blade, others end open; roots cross and intertwine.'),
('F107','y y n n n whole? lumps 2 plain none unb none plain x x x x x x x x x',NF,'none x none',V+'; paired orchid tubers came to mind','Two bulging bodies side by side, each with its own stalk above and one tail below; both stalks end bare.'),
('F208','y y? y n n whole fork 1 plain none fork none plain stem? unclear stalk undiv x oval? smooth? none x',NF,'none none none',V,'Rows of dots on root body and limbs; blade hangs behind root; left blade taken as the neighbour\'s.'),
('F071','y y n n n whole? tap? 1 step none unb? none plain x x x x x x x x x',NF,'none x none',V,'Root body of overlapping oblique scales in two rows around a dark centre, ending in two or three tails.'),
('F172','y y y y? n whole horiz 1 step none upper ring? plain top ring? stalk? undiv on? oval scallop? none same','ends 3 tube? x ball none','none none none',V,'Each terminal body is a ball with narrow neck and flaring lobed top; lower right blade runs off the page.'),
('F034','y y y n n whole many 2? scales? none upper? alt? plain stem unclear stalk undiv? x round? coarse none same',NF,'none none none',V,'Fringe of hairs round the crown; two toothed blades in a chain, the second hanging from the tip of the first.'),
('F136','y? y y n n whole? tuft? 3? plain? none lower irr plain stem opp? sessile? undiv x oval smooth none same',NF,'none none none',V,'Many leafy twigs from a bundle of stalks; stalk lines run down into thin spreading lines, no root body.'),
('F239','y n? y n n whole fork 0? cut none basal none plain base unclear stalk undiv x oval? scallop none same',NF,'none none none',V,'Pale flat top bears about five stalks, two with hanging blades; root limbs loop; pale strip hangs below left blade.'),
('F100','y y n n n whole? fork 1 plain? none unb none plain x x x x x x x x x',NF,'none x none',V,'Rounded knobs down both sides of the root body; three limbs; bare bent stalk with blunt closed end.'),
('F201','y n y n n whole horiz 0 cut none basal none plain base unclear stalk undiv x oval smooth none same',NF,'none none none',V,'Large scaly root with oval flat face bearing five knobbed leaf stalks; other end spreads into feather-like pointed limbs.'),
('F064','y y y? n n whole fork? 1 step none unb? none plain stem opp stalk cut? x round? smooth none x',NF,'none none animal?',V+'; an animal paw came to mind','Root shaped like a paw with five clawed toes; two round blades each with four hooked fingers; stem top open.'),
('F165','y y y n n whole horiz 1 step none unb none plain stem alt stalk lob x round? smooth none same',NF,'none band? none',V,'Four lobed blades, all on one side of a zigzag stem; unpainted double outline along the lobes; root a short bar.'),
('F027','y y y n n whole horiz? 1 line none lower alt? plain stem unclear stalk undiv x wedge? coarse? none x',NF,'none none none',V,'Left drawing described: banded swollen root bending into hairy horizontal tail; three open stalks, one blade. Separate rooted plant touches at right.'),
('F129','y y y n n whole many? 1 plain none fork none plain stem unclear stalk undiv x round scallop none same',NF,'none dots none',V,'Two round overlapping blades, each with an arc of dots inside the margin; three root limbs, one curling up.'),
]
rows=[]
for i,a,f,c,name,note in R:
    a=a.split(); assert len(a)==22-0,(i,len(a))
    n=len(note.split()); assert n<=25,(i,n)
    leaf='x' if a[2]=='n' else 'h'; fl='h' if a[3][0]=='y' else 'x'
    r=[i]+a+f.split()+c.split()+[f'h/{leaf}/{fl}/x',name,note]
    assert len(r)==len(COLS),(i,len(r),len(COLS)); rows.append(r)
open('readers/ms/b-F01.tsv','w').write('\n'.join('\t'.join(r) for r in [COLS]+rows)+'\n')
X='''F042|shortened|yes|n|n|touches|whole|stem lines end inside the notch of the root body|root, stalk and one blade joined; no flower
F143|shortened|yes|n|n|none|whole|-|root and leafy bush joined; no flower or fruit
F005|shortened|yes|n|n|touches|whole|four stalks end open; loops along the crown|root with stalks and one blade; no flower
F107|shortened|no|n|n|touches|whole|two root bodies meet where the two stalks cross|root bodies with bare stalks; no leaf or flower
F208|shortened|yes|n|n|touches|whole|stalk bends down and the blade passes behind the root|root with forked stalk and one blade; no flower
F071|shortened|no|n|n|touches|cut|-|root body with only a bare stem stump
F172|complete|yes|n|n|none|cut|narrow stem stands abruptly on a sideways root block|root, stem, leaves and flower-like heads all drawn
F034|shortened|yes|n|n|touches|whole|second blade hangs from the tip of the first|root, crown fringe, stalks and blades; no flower
F136|shortened|no|n|n|touches|whole|stalk lines break off and fade before the thin lower lines|leafy twigs with root-like lines below; no flower
F239|shortened|yes|y|n|touches|whole|stalks stand on a flat top; right root cone enters a limb|root with stalks and two blades; no flower
F100|shortened|no|n|n|none|whole|-|root with one bare stalk; no leaf or flower
F201|shortened|no|y|n|touches|cut|separate leaf stalks stand on a flat oval face|root with cut face and leaves; no flower
F064|shortened|no|n|n|none|whole|thin stem stands abruptly on a paw-shaped root|root, stem and two clawed blades; no certain flower
F165|shortened|yes|n|n|none|whole|stem stands abruptly on a short horizontal bar|root, stem and blades; no flower
F027|shortened|yes|n|n|touches|whole|-|root, branched stalks and one blade; no flower
F129|shortened|yes|n|n|none|whole|-|root, forked stem and two blades; no flower'''
h='id class sure cutface binding neighbour edge breaks deciding'.split()
xs=[l.split('|') for l in X.split('\n')]
for r in xs: assert len(r)==9 and len(r[7].split())<=12 and len(r[8].split())<=12,r
open('readers/ms/x-b-F01.tsv','w').write('\n'.join('\t'.join(r) for r in [h]+xs)+'\n')
