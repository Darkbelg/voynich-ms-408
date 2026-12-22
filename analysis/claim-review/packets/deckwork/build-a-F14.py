import sys; sys.path.insert(0,'tools')
from check_gq import COLS
N="Voynich MS 408 recognised as manuscript; no plant or identification"
def d(id,note,colr,**k):
    r=dict.fromkeys(COLS,'x')
    r.update(id=id,root='y',stem='y',leaf='y',flower='n',fruit='n',runner='none',climb='none',marks='none',extra='none',form2='none',crootleaf=colr,name=N,note=note)
    r.update(k); assert set(r)==set(COLS),set(r)-set(COLS); return r
S=dict(leaf='n',marks='x',stems='1',surface='plain')
R=[
d('F085','Short stem stub closed by a line; flat-topped tapering root body ends in about five thin strands.','brown/x/x/x',**S,show='under?',rootform='tap?',join='step'),
d('F138','Overlapping round blades form one dense crown leaning right; three show a central dot; green paint on part of the root.','brown/green/x/x',show='whole',rootform='many',stems='1',join='plain',habit='lower?',branch='irr?',surface='plain',where='stem',insert='unclear',attach='stalk?',divide='undiv',outline='round',margin='smooth?',veins='none',change='same?',marks='one?'),
d('F191','Three large overlapping blades on separate stalks, middle one unpainted; left blade runs into the gutter; root bends sideways.','brown/green/x/x',stem='n',show='whole',rootform='horiz?',stems='0',join='plain',habit='basal',where='base',insert='unclear',attach='stalk',divide='undiv',outline='round',margin='scallop',veins='none'),
d('F005','Crown rim with small loops; four stalk stubs end open, a fifth arches over and bears the single hanging leaf; roots interlace.','brown/green/x/x',stem='y?',show='whole',rootform='many',stems='3?',join='scales?',habit='basal',surface='plain',where='base',insert='unclear',attach='stalk',divide='undiv',outline='oval',margin='smooth?',veins='none'),
d('F059','Very faded; two rounded blades with finger-like lobes on one side; several open stalk stubs; root lost in stained area.','red/green/x/x',stem='y?',show='whole',rootform='many?',stems='3?',join='h',habit='basal?',surface='plain?',where='base?',insert='unclear',attach='stalk?',divide='lob',outline='round',margin='smooth?',veins='none'),
d('F112','Curved stem stub closed by a line; three swollen bodies, each narrowing to a tail, the middle one smaller.','red/x/x/x',**S,show='under?',rootform='fork?',join='line'),
d('F165','Four notched blades all on the left side of an oblique stem; underground part a short horizontal cylinder with pointed end.','brown/green/x/x',show='whole',rootform='horiz',stems='1',join='plain?',habit='unb',branch='none',surface='plain',where='stem',insert='alt',attach='stalk',divide='lob',outline='round?',margin='smooth',veins='none',change='same'),
d('F219','Single blade with one rounded and three or four pointed corners; brown tail tapers to a point, stalk or root unclear.','x/green/x/x',root='n?',stem='n',show='organ',runner='x',attach='stalk',divide='lob',outline='round?',margin='smooth',veins='none',climb='x'),
d('F032','Leaf made of about fifteen dotted round discs edged with pointed spikes; three long root arms with one-sided rootlets; second stalk ends open.','brown/green/x/x',stem='y?',show='whole',rootform='many',stems='2?',join='plain',habit='basal',surface='plain',where='base',insert='unclear',attach='stalk',divide='r7?',outline='round',margin='smooth?',veins='none',marks='one'),
d('F086','Stem stub closed by a line widens into long wavy strands, mostly swept right; darker ink retraced on the left.','brown/x/x/x',**S,show='under?',rootform='many',join='plain'),
d('F139','Two tiers of overlapping blades, stem visible between and above; two pointed stubs on right side of lower stem.','orange/green/x/x',show='whole',rootform='many?',stems='1',join='step?',habit='unb',branch='none',surface='thorn?',where='stem',insert='ring?',attach='stalk?',divide='undiv',ringend='on?',outline='round',margin='scallop',veins='none',change='same'),
d('F192','Four stalked round blades from a very short axis; small underground body drawn out to one side.','brown/green/x/x',show='whole',rootform='horiz?',stems='1?',join='plain',habit='unb?',branch='none',surface='plain',where='stem?',insert='alt?',attach='stalk',divide='undiv',outline='round',margin='scallop',veins='none',change='same'),
d('F006','Thick bent neck ends in an open rim with green spot; three-part lobed leaf hangs from its lower edge; roots cross.','red/green/x/x',show='whole',rootform='many',stems='1',join='plain',habit='unb?',branch='none',surface='plain',where='stem?',insert='unclear',attach='stalk?',divide='cut?',outline='wedge?',margin='scallop?',veins='none'),
d('F060','Faded; bent thick stem splits near the top into three stalked blades with short fringe; second hump on crown at left.','brown/green/x/x',show='whole',rootform='many',stems='1',join='plain?',habit='unb?',branch='none?',surface='plain',where='stem',insert='ring?',attach='stalk',divide='undiv',ringend='end?',outline='round',margin='fine?',veins='none',change='same'),
d('F113','Stem splits into two open drooping arms; wide striped cap below it; two thick limbs cross under the cap; blue paint.','brown,blue/x/x/x',leaf='n',marks='x',stems='1',surface='plain',show='whole?',rootform='fork?',join='step?',habit='fork',branch='none?'),
d('F166','Three overlapping blades on stalks merging into one short stem; stalk of left blade drawn over the blade with broad rounded end.','brown/green/x/x',stem='y?',show='whole',rootform='many?',stems='1?',join='plain',habit='unb?',branch='none',surface='plain',where='stem?',insert='unclear',attach='mixed?',divide='undiv',outline='round',margin='scallop',veins='none'),
]
open('readers/ms/a-F14.tsv','w').write('\n'.join(['\t'.join(COLS)]+['\t'.join(r[c] for c in COLS) for r in R])+'\n')
for r in R:
    if len(r['note'].split())>25: print(r['id'],len(r['note'].split()))
H='id class sure cutface binding neighbour edge breaks deciding'.split()
X='''F085|root|yes|n|n|none|whole|narrow stem stub sits off-centre on wide flat shoulder|tapering body with strands, only a closed stem stub above
F138|shortened|yes|n|n|touches|whole|-|root, stem and blades joined; no flower or fruit
F191|shortened|yes|n|n|none|fold|middle blade left unpainted between two green ones|root with three stalked blades; no flower or fruit
F005|shortened|yes|n|n|touches|whole|four stalk stubs end open without blades|roots and crown with one leaf, other stalks cut short
F059|shortened|yes|n|n|touches|fold|stalks and root crown do not visibly meet|root with stalk stubs and two blades; no flower
F112|root|yes|n|n|none|whole|-|swollen three-part body with only a closed stem stub
F165|shortened|yes|n|n|none|whole|stem stands on side of short horizontal cylinder|underground body, stem and four blades; no flower or fruit
F219|leaf|no|n|n|none|whole|stalk joins at left corner, not at blade base|single blade with one tapering tail
F032|shortened|yes|n|n|touches|cut|second stalk narrows and ends open among the writing|large root with one stalked leaf; no flower
F086|root|yes|n|n|none|whole|-|mass of long strands with only a closed stem stub
F139|shortened|yes|n|n|touches|whole|stem outline broken at right, just above the root|root, stem and two leaf tiers; no flower or fruit
F192|shortened|yes|n|n|none|whole|-|small root with four stalked blades; no flower or fruit
F006|shortened|yes|y|n|touches|whole|leaf hangs from lower edge of open-ended neck|large root with cut neck and one divided leaf
F060|shortened|yes|n|n|touches|cut|second hump on crown has no stem|roots, stem and three blades; no flower or fruit
F113|shortened|no|n|n|none|whole|limbs cross below cap, leaving a lens-shaped gap|striped cap with two limbs below and leafless forked stem
F166|shortened|yes|n|n|none|whole|left stalk runs onto blade and ends rounded|root with three stalked blades; no flower or fruit'''.split('\n')
for x in X:
    f=x.split('|'); assert len(f)==9
    if len(f[7].split())>12 or len(f[8].split())>12: print('long',x)
open('readers/ms/x-a-F14.tsv','w').write('\n'.join(['\t'.join(H)]+[x.replace('|','\t') for x in X])+'\n')
