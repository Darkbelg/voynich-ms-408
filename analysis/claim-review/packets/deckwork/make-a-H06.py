import sys; sys.path.insert(0,'tools')
from check_gq import COLS
V='Voynich manuscript'
R=f'''H035 y y y y n whole fork 1 cut? none upper ring plain stem ring stalk undiv? on narrow? coarse? none same ends 3 cup x none none none none none red/green/blue/x|{V}|two tiers of packed long-stalked toothed blades; pale flask-shaped bodies with blue lobed tip; small spreading base where flower stalk meets blades
H064 y y y y n whole many? 1 plain none fork ring? plain stem opp? centre? cut? x round smooth none same ends 3 rays x none none none one none brown/green/blue/x|{V}; sunflower|huge heads with tiled yellow disc and smooth cone beneath; thin roots end at three brown discs set with pegs; third head hangs behind blade
H093 y y y y n whole many 1 step? none fork alt? plain base? opp stalk undiv x oval coarse none? same side? 20 rays? x teeth? none none none none brown/green/blue/x|{V}; sunflower|crown notched, edged red, pale circle at stem foot; left arm bears bare stubs; each blade seems held by two stalks
H122 y y y y? n whole horiz 3 cut? none unb none plain stem alt? stalk undiv x round scallop none same side? 7 tube x none none none none vessel? brown/green/green/x|{V}|pot-like striped body between stems and root; two crossing strands link it to knobbed horizontal root; trumpets closed by dotted disc
H017 y y y y n whole tuft? 1 plain none lower opp? plain stem opp? mixed two x narrow fine? mid? differ ends 7 petals 5 teeth none none none none brown/green/blue/x|{V}; viola|lower blades simple and finely toothed, upper ones cut into narrow points; one petal often larger, sometimes uppermost
H046 y y y n? y? whole tap 1 plain none unb none plain stem opp? stalk undiv end oval fine? none same axil 7? ball? x none none none none none red/green/x/red|{V}|stem ends in tuft of stalked blades; small red bean-shaped bodies at three leaf levels; two tiny narrow green blades at middle level
H075 y y y y n whole many 6 cut none basal none plain base? opp? stalk undiv? x oval smooth none same one 1 petals? 7 teeth none none dots none red/green/blue/x|{V}|row of two-bladed shoots with own rootlets standing on wide flat platform; small bare stubs beside them; pale petals emerge from large blue cup
H104 y y y y n whole horiz? 1 plain? plantlet unb none plain both ring stalk lob on oval smooth none same one 1 brush? x collar none none none none red/green/blue/x|{V}|root forms closed loop above horizontal bar, stubs end in pale balls; blades cut into fingers at tip only; second leafy shoot on bar
H133 y y y y n whole lumps 1 plain none upper? opp? joint stem opp centre? cut x round smooth none same one 1 rays? x ball? none none none none brown/green/blue/x|{V}|huge bent nodding head with fringed yellow dotted disc; stem dotted, with ringed ball and spindle swelling; root arms carry hanging spindle bodies
H028 y y y n? y? whole fork? 1 cut none upper opp plain both alt? stalk f8? x narrow fine none same ends 7 dots x none none none none none brown/green/x/red|{V}; hemp; castor|five spikes of red-tipped beads mixed with small oblong green blades; blunt root limbs fringed with hairs
H057 y y y y? n whole many? 1 plain none unb none plain both opp? stalk f3 x oval? smooth mid same side 20 ball? x none none none none none none/green/blue/x|{V}|bodies are blue lens shapes edged with short bristles on hooked stalks; one three-bladed leaf rises from the crown
H086 y y y y n whole tap 1 plain? none unb none plain both mixed stalk f3? x narrow smooth none same one 1 rays? x collar? none none none animal? brown/green/white/x|{V}|thick coiled hairy root like a snake, small eye-like ring at top; domed dotted head with short petals round rim
H115 y y y y n whole lumps 3 cut none upper ring? plain both? opp? mixed cut x oval? scallop none same ends 20 petals? 5? none none none none none red/green/none/x|{V}|stars of five or six pointed parts each with circle; blades threaded along two side axes; root swellings strung in chains
H010 y y y y? n whole many 1 line none unb none plain? stem alt stalk cut x oval smooth mid same spike 7 tube x none none none none none yellow/green/green/x|{V}|roots twisted in pairs below two-tier collar; tubes have red-rimmed mouth and pale hairy patch on one side; ring on lower stem
H039 y y y y n whole fork? 1 plain? none fork alt? plain stem opp stalk undiv x oval coarse? none same ends 20 tube x teeth none none band none brown/green/blue/x|{V}|root is thick loop round a hole, cut by page foot; blades striped crosswise green and bare; red dots between flower points'''
rows=[]
for l in R.split('\n'):
    a,n,t=l.split('|'); r=a.split()+[n,t]; assert len(r)==len(COLS),(r[0],len(r),len(COLS)); assert len(t.split())<=25,(r[0],len(t.split())); rows.append(r)
open('readers/ms/a-H06.tsv','w').write('\n'.join('\t'.join(r) for r in [COLS]+rows)+'\n')
X='''H035 complete yes y n none whole|stem stands inside open top of root; flower stalk begins among blades|root, stem, blades and three flower bodies all drawn
H064 complete yes n n none cut|thin roots run into separate peg-studded discs|roots, stem, leaves and large flower heads drawn
H093 complete yes n n none cut|stem sits in red-edged notch; left arm has stubs without heads|roots, stem, leaves and flower heads drawn
H122 complete yes y n none whole|pot-like body joined to root only by two crossing strands|root, stems, blades and trumpet bodies drawn
H017 complete yes n n none whole|-|roots, stem, leaves and five flowers drawn
H046 complete no n n none cut|root colour starts abruptly; stem lines continue faintly|root, stem, leaves; small red bodies perhaps fruits
H075 complete yes n n none whole|shoots with own rootlets stand on flat platform above roots|roots, leafy shoots and one flower drawn
H104 complete yes n n none whole|root divides and closes again in a loop below the stem|root, stem, leaves and one flower head drawn
H133 complete yes n n none whole|stem interrupted by ringed ball and spindle-shaped swelling|root, stem, leaves and one large head drawn
H028 complete yes y n none cut|stem and leaf stalks set separately on flat top of root|root, stem, leaves and beaded spikes drawn
H057 complete yes n n none cut|-|roots, stem, leaves and hanging bodies drawn
H086 complete yes n n none whole|root colour runs up as points into stem and leaf stalk|root, stem, leaves and one head drawn
H115 complete yes y n none cut|three stalks stand on open flat top of swollen root|root, stems, leaves and star-shaped flowers drawn
H010 complete yes n n none cut|stem rises from two-tier collar above twisted roots|roots, stem, leaves and tubular bodies drawn
H039 complete yes n n none cut|root closes into a loop round a hole|root, stem, leaves and nine flowers drawn'''
H='id class sure cutface binding neighbour edge breaks deciding'.split()
o=[H]
for l in X.split('\n'):
    a,b,d=l.split('|'); assert len(b.split())<=12 and len(d.split())<=12,l; o.append(a.split()+[b,d])
open('readers/ms/x-a-H06.tsv','w').write('\n'.join('\t'.join(r) for r in o)+'\n')
