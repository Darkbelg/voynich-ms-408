import sys; sys.path.insert(0,'tools')
from check_gq import COLS
V='Voynich manuscript'
R=[
# id root stem leaf flower fruit show | rootform stems join runner habit branch surface | where insert attach divide ringend outline margin veins change | pos count form petals under form2 climb marks extra crootleaf
("H134 y y y n y whole tap 1 step? none upper irr plain stem alt? stalk undiv x arrow smooth none same ends 20 dots x none none none none none brown/green/x/red",V+'; Smilax',"Hairy root bends sideways; two arched arms droop, each ending in five or six two-rowed bunches of red-centred beads."),
("H029 y y y y n whole fork? 1 cut none unb none plain both alt? centre? lob x round smooth rad same one 1 rays? 8? none none none band? none brown/red+white/blue/x",V,"Leaves are red rings of pointed lobes round a white scalloped, veined centre; flower has toothed blue petals, four white strips, dotted disc."),
("H058 y y y n? y? whole horiz 1 line none upper ring hair? stem opp sessile? undiv x oval coarse? none smaller? side 20 ball x none none none none none brown/brown/x/orange",V,"Four curved arms carry stalked discs along one side; two thin barbed lines rise beside them; knobbly root runs to page edge."),
("H087 y y y y n? whole many? 3? line? none upper ring plain both? unclear clasp? undiv x round? scallop? none same ends 20 dots x none none none none none green/green/blue/x",V,"Crescent blades with curled tips lie across the stalks; three further stalks end in a blade; heads are hairy beaded spikes in threes."),
("H116 y y n? y n whole many 1 line none lower repeat plain x x x x x x x x x ends 21 rays x none none? none none none brown/x/green+blue/x",V,"Green discs ringed by loops in threes; one large blue-green funnel head; four thin strips with hooked tips stand in the forks."),
("H011 y y y y y? whole many? 1 plain none upper irr joint? stem mixed? stalk cut x round? fine rad same ends 7 rays x none spiny? none none none x/green/blue+green/green",V+'; Ricinus, Eryngium',"Star-shaped leaves with six or seven lobes; one large spiny green ball sits on the main stem between the leaves."),
("H040 y y y y y? whole many 3? plain? none upper ring plain stem opp stalk r3? x oval scallop none smaller? ends 21 dots x none crown? none band none red/green/blue/red",V,"Two side stems loop from root to main stem like handles; three blue pale-rimmed heads above about twenty beaded spikes; one hooked shoot."),
("H069 y y y y n? whole many 3 cut none upper? alt plain both? alt centre? cut x round scallop none same ends 7 petals 6? ball none none none none brown/green+yellow/blue/x",V+'; Geranium',"Five stalks stand on a broad flat disc; two leaves wholly yellow; dotted ball under each small flower; roots end in claw-like hooks."),
("H098 y y y y n? whole lumps 1 plain none wind? irr plain top? unclear stalk undiv x round scallop rad? same side? 20 tube? 3? teeth? none wind none animal brown/green/blue+red/x",V+'; Nymphaea',"Worm-like creatures pass through the swellings; long winding side stem carries red cups singly, only three with blue fringed petals; leaves overlap."),
("H127 y y y n? y? whole fork? 3? line none unb none plain both? opp sessile? r8? x wedge scallop none same cluster 7 ball x none none none none none brown/green/x/blue",V,"Side stems look like fronds with wedge blades in two rows, arching over; six stalked blue balls each with pale dotted disc."),
("H022 y y y y n? whole fork? 1 cut none unb none plain both opp centre lob x round fine none same cluster 20 cup? x none none none band none brown/green+brown/blue+grey/x",V+'; Petasites, banana',"Crown is a bundle of cut tubes, stalks rising from three; root twists round a hole; flower parts are flask shapes with dotted caps."),
("H051 y y y n n whole many 1 line? none upper? alt plain stem alt stalk undiv x heart? scallop none same x x x x x x none none none brown/green/x/x",V,"Three blades only, with squarish notch at the stalk; root body set sideways to the stem, its roots all to one side."),
("H080 y y y y n? whole lumps? 1 plain none unb none plain stem opp? stalk lob x wedge scallop rad smaller? one 1? brush? x tiles? none none none none brown/green/x/x",V,"Leaf edges carry finger lobes in threes; faint pointed head of small scales on several spreading stalks; root two swellings with fringed inner side."),
("H109 y y y y? n? whole lumps 1 cut none unb none plain stem opp stalk undiv x arrow smooth none same spike? 21 cup? x none none none none none brown/green/blue/x",V,"Root is a chain of five swellings; flowering axis arches over and hangs; flask-shaped blue bodies with dotted pale discs on both sides."),
]
with open('readers/ms/a-H09.tsv','w') as f:
    f.write('\t'.join(COLS)+'\n')
    for a,n,t in R:
        r=a.split()+[n,t]; assert len(r)==len(COLS),(r[0],len(r),len(COLS)); assert len(t.split())<=25,(r[0],len(t.split()))
        f.write('\t'.join(r)+'\n')
X='''H134|complete|yes|n|n|none|whole|-|root, stem, arrow leaves and bead bunches all drawn
H029|complete|yes|y|n|none|whole|stalks end in rounded tips on the blank cut face|root, stalks, leaves and one large flower drawn
H058|complete|yes|n|n|none|whole|thin barbed lines beside arms barely join the stem|root, stem, paired leaves and stalked discs drawn
H087|complete|yes|n|n|none|whole|stalks pass behind blades and come out above|root mass, stalks, blades and beaded heads drawn
H116|shortened|no|n|n|none|whole|hooked strips in forks end without blade or flower|root, stems and flowers drawn, no plain leaf blades
H011|complete|yes|n|n|none|whole|spiny ball interrupts the main stem between leaves|roots, stem, lobed leaves and spiny heads drawn
H040|complete|yes|n|n|none|whole|side stems rejoin main stem, forming two closed loops|roots, stem, leaves and two kinds of heads drawn
H069|complete|yes|y|n|none|whole|stalks end in open tips on the blank disc|root, stalks, lobed leaves and flowers drawn
H098|complete|yes|n|n|none|whole|winding stem passes behind main stem, joins near leaf stalks|swollen root, stem, round leaves and flowers drawn
H127|complete|yes|n|n|none|whole|-|root, stems, wedge blades and stalked balls drawn
H022|complete|yes|y|n|none|whole|stalks stand inside cut tube ends; other tubes empty|root, cut crown, leaves and flower head drawn
H051|shortened|yes|n|n|none|cut|root body sits sideways at the stem foot|root, stem and three leaves, no flower or fruit
H080|complete|yes|n|n|none|whole|stem foot passes between two root swellings|root, stem, leaves and faint terminal head drawn
H109|complete|yes|y|n|none|whole|stem stands inside ring on top of root|root, stem, leaves and row of blue bodies drawn'''
with open('readers/ms/x-a-H09.tsv','w') as f:
    f.write('id class sure cutface binding neighbour edge breaks deciding'.replace(' ','\t')+'\n'+X.replace('|','\t')+'\n')
