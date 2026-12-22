import sys; sys.path.insert(0,'tools')
from check_gq import COLS
V='Voynich manuscript recognised'
rows='''F220 n n y n n organ x x x x x x x x x stalk lob x oval smooth none x x x x x x x x none none x/green/x/x|VM; no plant|Single leaf with about eight rounded finger lobes; tapering stalk painted red, ending in a point.
F033 y y y n n whole fork 1 step? none fork? irr? plain stem? unclear stalk cut? x oval? scallop none x x x x x x x none none none red-brown/green/x/x|VM; leaf looked oak-like|Short stem divides into three stalks, two ending open; third bears one large blade nearly parted into two lobed halves; root crown darker.
F087 y y n n n under? fork 1 plain none x x plain x x x x x x x x x x x x x x x x x none light-brown/x/x/x|VM; no plant|Root body loops, limbs cross and end in three hooked tips; dots along whole root; bent stem stub open at end.
F140 y y y n n whole tuft? 1 plain none unb none plain stem opp? stalk undiv x oval scallop none same? x x x x x x none none none red/green+blue/x/x|VM; no plant|Large green terminal blade, two small blue blades below; margin coarse rounded teeth; roots all swept to the left.
F193 y y y n n whole many? 1 plain none unb? none plain stem? opp stalk undiv x oval? smooth none x x x x x x x none none none brown/green/x/x|VM; no plant|Two large blades broadest near top, tapering into one common stalk; short stubby roots; dark green blob at junction.
F007 y y y n n whole many 1 plain none unb? none plain stem unclear stalk undiv x oval scallop none x x x x x x x none dots none brown/green/x/x|VM; no plant|Bent stem ends open; blade hangs from it, its tip ending in a jointed tube of two collared segments; one root swollen.
F061 y y? y n n whole fork 3 plain? none basal none plain base unclear stalk cut? x round smooth none x x x x x x x none none none brown/green/x/x|VM; no plant|Three stalks end open, two bear finger-lobed blades; three root limbs each split into strands; leaves at left belong to neighbour.
F114 y n? y n n whole many 0 line none basal none plain base unclear stalk undiv? x oval? scallop none x x x x x x x none none none blue-green/green/x/x|VM; no plant|One huge drooping blade on a long stalk; notch in lower edge, narrow curled tail; stalk foot rounded, set into root.
F167 y y n? y? n? whole horiz 1 plain none fork? alt? plain x x x x x x x x x ends 3 cup? x none none none x none red-brown/x/uncoloured/x|VM; no plant|Terminal bodies two-lobed below with crown of small rounded teeth; third body at worn edge incomplete; root underside scalloped.
F221 y n n n n under many? x scales? none x x x x x x x x x x x x x x x x x x x x none brown/x/x/x|VM; no plant|Oval body, waist, then flared top with about five upright points; several short finger roots below; crosses fold.
F034 y y y n n whole many 2 scales? none upper? irr? plain stem? unclear stalk cut? x round spine? none x x x x x x x none none none red/green/x/x|VM; no plant|Dense bristles round crown; one stem cut; other bears two round spiky-edged blades joined end to end by a narrow neck.
F088 y y n n n under? many 1 line none x x plain x x x x x x x x x x x x x x x x x none dark-red/x/x/x|VM; no plant|Rounded body with five straight roots hanging like teeth of a comb; short open stem stub.
F141 y n y n n whole many 0 plain none basal none plain base unclear stalk undiv x oval fine none? x x x x x x x none none none red/green/x/x|VM; no plant|Dense fan of about fifteen overlapping pointed blades; back ones olive, front ones green; stalks converge on crown.
F194 y n? y n n whole tap 0 plain none basal none plain base unclear stalk undiv x oval scallop mid x x x x x x x none dots none red-brown/green/x/x|VM; no plant|Single blade edged with separate small loops; two rows of short dashes beside midline; stalk bends sideways into thin root.'''.split('\n')
out=['\t'.join(COLS)]; ids=[]
for r in rows:
    a,n,t=r.split('|'); f=a.split(); ids.append(f[0])
    n=n.replace('VM',V)
    L=f+[n,t]
    if len(L)!=len(COLS): print('LEN',f[0],len(L),len(COLS),dict(zip(COLS,L)))
    out.append('\t'.join(L))
    if len(t.split())>25: print('note',f[0],len(t.split()))
open('readers/ms/a-F15.tsv','w').write('\n'.join(out)+'\n')
x='''F220|leaf|yes|n|n|none|whole|-|single blade on a tapering red stalk, no root drawn
F033|shortened|yes|n|n|none|whole|two stalks end open; crown darker and wider than stem|root and one leaf, other stalks cut short, no flower
F087|root|yes|n|n|none|whole|limbs pass over and under each other; stem ends open|root body with only a stem stub
F140|shortened|yes|n|n|none|whole|-|root, stem and three leaves, no flower or fruit
F193|shortened|yes|n|n|touches|whole|dark green blob where stalk meets root|root and two leaves, no flower or fruit
F007|shortened|yes|n|n|none|whole|leaf tip continues into jointed tube; stem ends open|root, open-ended stem and one hanging leaf
F061|shortened|yes|n|n|none|whole|left root limb separated from crown by small gap|root with two leaves and three open stalks
F114|shortened|yes|n|n|none|fold|stalk foot is rounded and sits in root like a peg|root and one large leaf, no flower
F167|shortened|no|n|n|none|cut|third stalk interrupted before the body at the edge|root, forked stem and terminal bodies, no leaf visible
F221|root|yes|n|n|none|fold|-|rooted body with pointed crown, no stem or leaf
F034|shortened|yes|n|n|none|whole|left stem ends open; second blade grows from first blade|root, bristly crown and one leaf, no flower
F088|root|yes|n|n|none|whole|stem stub ends open|rounded body with five roots and stem stub only
F141|shortened|yes|n|n|none|whole|-|root and tuft of leaves, no flower or fruit
F194|shortened|yes|n|n|none|whole|stalk passes into root without a boundary, only colour changes|root and one leaf, no flower or fruit'''
open('readers/ms/x-a-F15.tsv','w').write('id\tclass\tsure\tcutface\tbinding\tneighbour\tedge\tbreaks\tdeciding\n'+x.replace('|','\t')+'\n')
