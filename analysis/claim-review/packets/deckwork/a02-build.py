import sys; sys.path.insert(0,'tools')
from check_gq import COLS
R='''
R016 y n y y y whole fork 0 cut? none basal none x base unclear sessile undiv x oval smooth mid x basal 7 tube? x none? rib none none face brown/green/red/yellow-green | mandrake came to mind | Three fused fluted cups on three short stalks above root; ribbed balls either side; root shaped as human body; left leaves cropped.
R017 y y y y n whole many 3 line? none upper irr plain stem opp? sessile cut? x narrow coarse? none same ends 7 rays? x none none none none none dark-red/green-blue/red-orange/x | - | Stems carry a row of white dots; leaves comb-like, green strokes one side, blue other; heads domed, drooping scales; upper leaves damaged; neighbouring plant right.
R018 y y y n n whole tuft 6 plain none unb none plain stem opp sessile? undiv? end round smooth none same x x x x x x none none none brown/green/x/x | - | Eight straight axes fan from root; paired round blades, three at each tip; axes could equally be long divided leaves (then r7).
R019 y n y y n whole round 0 step? none basal none x base unclear stalk undiv x heart smooth? rad x basal 1 petals 4? none none none band? none brown/green+red/red/x | cyclamen came to mind | Two ringed necks on ball carry the stalks; fine roots all round; petals bent back, thread projecting; leaf backs red; pale blotched zone on blades.
R020 y y y y n whole tap 1 plain none upper irr plain stem alt stalk r3 x oval coarse side smaller ends 3 petals 8? collar? none none none none tan/green/white/x | rose came to mind | One full flower with some fifty overlapping petals, one closed ribbed green bud with fringed tip; leaf-like flaps at leaf bases; broken side shoot.
R022 y y y n n whole many? 2 plain none wind? none plain stem alt stalk undiv x round scallop none smaller x x x x x x tendril? none none tan/green/x/x | - | Six long roots each beaded with several swellings; two arching stems cross at top, tips curl; youngest leaves drawn as half blades.
R023 y y y y? n whole many 6? step? none lower irr plain stem opp sessile undiv end oval smooth none same axil 21 ball? x none? none none none none pink/green/yellow-green/x | - | Three blades at each branch tip; tiny pale pointed bodies in twos and threes on thin stalks from leaf angles; roots partly covered.
R024 y y y y n whole tap 2 plain none upper alt plain stem alt sessile undiv x oval smooth none? same cluster? 21 petals? h ball? none none none none brown/green/white/x | - | Flowers on long stalks spreading from one point at each branch end; about 22; petals upright, green swollen base.
R025 y y y y y whole tap 1 step? none unb none plain stem opp? sessile lob x oval coarse side smaller axil? 20? dots? x none crown none none none tan/green/yellow-brown/green | henbane came to mind | Toothed urn-shaped green bodies stacked along stem among leaves; one yellow dotted irregular mass at top; root tip cropped.
R026 y y y n? n whole fork 1 line none upper? alt plain both mixed? mixed two end narrow? smooth none differ x x x x x x none none none brown/green/x/x | - | Long pointed basal blades sheath stem; upper branches end in small stalked teardrop green bodies, read as leaves, possibly buds; three limbs with cross lines.
R027 y y y y? h whole many? 1 plain none lower alt plain stem alt? stalk fine x thread smooth none smaller? cluster? 21 ball? x none none none none none red/brown/brown/x | fennel-like umbel plant came to mind | Round rough-edged bodies on spreading stalks at five branch ends; spindle-shaped swellings on leaf stalks with threads sprouting; yellow spots at nodes.
R028 h y y y n above h 3 h none lower? opp? plain stem opp sessile undiv x oval fine? mid smaller spike? 21 tube x none none none none none x/green/yellow/x | - | Drawn sideways, base at left edge cut or covered; single broad blades alternate with narrower pairs; green funnels with yellow mouths in threes.
R029 y y n? h y? whole many 1 plain none fork ring? plain x x x x x x x x x ends 3 ball? x none none none none animal red/x/x/grey-green | scorpion beside plant suggested an old herbal of scorpion remedies | Heads large, green outlined, mostly paint loss or grey fill; could be leaves; right one shows small dark strokes; ghost lines of another plant.
R030 y y y y y? whole many? 1 plain none upper? alt? plain stem alt stalk r3? x oval scallop mid smaller spike 20 petals 5? none bunch? none none none white/green/yellow/yellow-green | - | Small flowers in pairs along axis below a tall beaded cone; five smaller beaded cones on side branches with small leaves; end blades merge.
'''
out=['\t'.join(COLS)]
for l in R.strip().split('\n'):
    a,n,t=[x.strip() for x in l.split(' | ')]
    f=a.split()+[n,t]; assert len(f)==len(COLS),(f[0],len(f),len(COLS))
    if len(t.split())>25: print(f[0],len(t.split()))
    out.append('\t'.join(f))
open('readers/deck/a-02.tsv','w').write('\n'.join(out)+'\n')
