import sys; sys.path.insert(0,'tools')
from check_gq import COLS
V='Voynich manuscript recognised; no plant, no published identification'
NOF='x x x x x x'          # pos count form petals under form2
NOL='x x x x x x x x x'    # where insert attach divide ringend outline margin veins change
# id root stem leaf flower fruit show rootform stems join runner habit branch surface | leaf | flower | climb marks extra colours | name | note
R=[
("F189 y y y y? n whole fork? 1 plain? none unb none plain","top opp sessile undiv x narrow smooth none x","one 1 tube? x none none","none none none","brown/green/brown-green/x",V,"Funnel-shaped top body with fine lengthwise strokes, stained; two drooping blades below it; two root limbs spread left and right"),
("F003 y y n n n whole many? 2 plain? none upper ring? plain",NOL,NOF,"none x none","red-brown/x/x/x",V,"Two stems from a short lying body, each splitting into several cut stubs; green behind them is show-through"),
("F057 y n y n n whole horiz? 0 scales? none basal none x","base unclear stalk lob x round coarse none x",NOF,"none none none","red-brown/green/x/x",V+"; root body resembles a four-legged animal","Root body shaped like a four-legged animal with side rootlets on the legs; middle stalk has no blade; leaf lobes notched again"),
("F110 y y n n n whole horiz? 1 line none unb? none plain",NOL,NOF,"none x none","red/x/x/x",V+"; root body resembles an animal","Thick body bends sideways with two limbs at each end; uncoloured stem stump flares and ends open with short ticks"),
("F163 y y y n n whole tap 1 plain none unb none plain","stem opp sessile undiv? x narrow coarse? none differ?",NOF,"none none none","brown/blue/x/x",V,"Three pairs and one end blade; teeth on upper edge only; lower two pairs pinched in the middle; may be one divided leaf"),
("F216 y n y n n whole tap 0 step? none basal none x","base x sessile lob? x oval? scallop none x",NOF,"none none none","brown/green/x/x",V,"Single blade curving to a hooked tip, lobed on the outer side only, sits off-centre on broad root top"),
("F030 y y y n n whole fork 1 line none upper? opp? plain","stem unclear stalk cut x oval coarse? none x",NOF,"none none none","brown/green/x/x",V,"Two thick root limbs; stem top has cut stubs and one leaf; each lobe has bumps and a long pointed tip"),
("F084 y y n n n whole horiz 1 step? none unb? none plain",NOL,NOF,"none x none","yellow-brown/x/x/x",V,"Bent thick body ends in a fan of seven pointed fingers directed up and sideways; stem is a short closed stub"),
("F137 y y y n n whole tap 3 plain? none lower irr? plain","stem unclear stalk lob? x oval scallop none same",NOF,"none none none","red-brown/green/x/x",V,"Swollen root with loose fine hairs; about eighteen blades on long stalks, some edge loops filled dark"),
("F190 y y y n n whole horiz 1 plain none unb none plain","stem opp mixed? undiv x oval smooth? none same",NOF,"none none none","brown/green/x/x",V,"Three pairs and one end blade; flat root spreads both ways, split with open gaps; upper edge wavy; may be one divided leaf"),
("F004 y y n n n whole round? 2 scales? none unb? none plain",NOL,NOF,"none x none","red-brown/x/x/x",V,"Spindle body pointed at both ends, row of small loops down the middle, curved rootlets on both sides and below"),
("F058 y y y n n whole many? 1 plain none lower opp plain","stem unclear stalk undiv x round coarse none x",NOF,"none none none","uncoloured/pale green/x/x",V,"Faded; root a wide spread of long parallel strands; paired cut stubs above, only one stalk carries a blade"),
("F111 y y n n n whole fork? 1 step? none unb? none plain",NOL,NOF,"none x none","olive-brown/x/x/x",V,"Broad root with straight flat top, two halves drawn out into pointed tails with parallel lines; stem stump open at top"),
("F164 y n y n n whole horiz? 0 line? none basal none x","base x stalk undiv x oval fine? mid x",NOF,"none none none","orange-brown/green/x/x",V,"Single blade; thin root leaves its foot at a sharp angle, runs up to the left and ends in a knob"),
("F218 y? n y n n whole tap? 0 plain? none basal none x","base x sessile? lob x oval? coarse none x",NOF,"none none none","red/green/x/x",V,"Single blade with finger-like lobes on one side; reddish tapering tail could be root or leaf stalk; small spur beside junction"),
("F031 y y y n n whole many 1 plain none upper ring? plain","top? unclear stalk undiv x oval? smooth none x",NOF,"none none face","red-brown/green/x/x",V+"; faces on the roots recalled mandrake pictures","Five long roots, each with a face in a bulge; stem top has a tuft of thin strokes, one stalk carries a blade"),
]
with open('readers/ms/a-F13.tsv','w') as f:
    f.write('\t'.join(COLS)+'\n')
    for r in R:
        row=' '.join(r[:4]).split()+list(r[4:])
        assert len(row)==len(COLS),(row[0],len(row),len(COLS))
        assert len(r[6].split())<=25,(row[0],len(r[6].split()))
        f.write('\t'.join(row)+'\n')
X="""F189|complete|yes|n|n|touches|whole|-|Root, stem, two blades and a funnel-shaped top body all joined
F003|shortened|yes|n|n|none|whole|Stems and branches end as bare stubs|Root with two branching stem stubs, no leaves or flowers
F057|shortened|yes|n|n|none|whole|Middle stalk ends without blade; stalks meet frilled crown|Root body with stalked leaves from its crown, no flower
F110|shortened|no|n|n|none|whole|Stem ends open with short ticks|Thick limbed root with only a stem stump
F163|shortened|yes|n|n|touches|fold|-|Root, stem and blades, no flower or fruit
F216|shortened|yes|n|n|touches|whole|Blade sits on one side of the broad root top|Tapering root with one blade directly on it
F030|shortened|yes|n|n|none|whole|Only one stalk has a blade, others are stubs|Root, short stem, one leaf, remaining branches cut short
F084|shortened|no|n|n|none|whole|-|Fingered root with only a short stem stub
F137|shortened|yes|n|n|touches|whole|Several stalks run behind blades, not traceable to the crown|Root with leafy stems, no flower or fruit
F190|shortened|yes|n|n|touches|whole|-|Root, stem and seven blades, no flower or fruit
F004|shortened|yes|n|n|touches|whole|Two stems end as bare stubs|Bristling root body with two stem stubs only
F058|shortened|yes|n|n|touches|cut|Only one stalk has a blade, others are stubs|Root, stem with stubs and one leaf, no flower
F111|shortened|no|n|n|none|whole|Stem line opens into the flat root top|Broad root with only a stem stump
F164|shortened|yes|n|n|none|whole|Root leaves the foot at a sharp angle|One leaf on a thin root, no stem or flower
F218|shortened|no|n|n|touches|whole|Left stalk line passes the blade as a spur|One lobed blade on a red tapering tail
F031|shortened|yes|n|n|touches|cut|Only one stalk has a blade, others are strokes|Several long roots, short stem and one leaf, no flower"""
with open('readers/ms/x-a-F13.tsv','w') as f:
    f.write('id class sure cutface binding neighbour edge breaks deciding'.replace(' ','\t')+'\n')
    for l in X.split('\n'):
        p=l.split('|'); assert len(p)==9 and all(len(q.split())<=12 for q in p[-2:]),l
        f.write('\t'.join(p)+'\n')
