import sys; sys.path.insert(0,'tools')
from check_gq import COLS
R='''R197 y y y n n whole tap? 3 plain none unb none hair stem ring sessile undiv on oval smooth none same x x x x x x none none none brown/green/x/x|cleavers; Dioscurides manuscript|Five hairy stems from one crown; about 6-8 blades per ring; stem tips end in small blade tufts; other drawings intrude at right.
R198 y y y y n whole horiz 2 plain none unb none plain stem opp? sessile undiv x oval smooth none same axil 21 tube x none none none none none brown/green/white/x|Solomon's seal|Thick jointed horizontal root with short stubs; uncoloured tubes hang in groups of two to four below the blades.
R199 y y y y n whole tap 1 plain none upper? ring plain stem opp stalk undiv x heart smooth none smaller ends 7 brush? x collar none none none none brown/green/pink/x|clover|Branches start near mid-height; each head has a large pointed green body in front and two spreading blades below.
R201 y y y y n whole many 1 plain none unb none plain stem opp sessile undiv x oval smooth mid smaller one 1 petals 4? none none none none none brown/green/blue/x|periwinkle or gentian|Flower has four visible petals and a pale centre; lower part of stem bare.
R202 y n y n n whole many 0 plain none basal none x base unclear sessile undiv x narrow coarse mid x x x x x x x none dots none brown-green/green/x/x|hart's tongue fern|Three upright blades; only the middle one has yellow dots; four thick roots with toothed edges.
R203 y y y y? n whole many 1 plain none upper? irr plain stem mixed? stalk undiv x heart smooth none smaller ends? 7 tube? x none none none none none brown/green/white/x|birthwort|Four short stalks widen to empty drawn circles; one sits against a branch; three large lower blades, small upper blades unnotched.
R204 y y y n? y? whole tap 1 plain none lower opp plain stem opp stalk undiv x oval scallop mid smaller axil? 21 dots x none none none none none brown/green/x/green|figwort|Stalks carry two rows of green beads; each beaded stalk counted as one body, over twenty; unclear whether flowers or fruits.
R205 y y y y n whole tap 1 plain none unb? none plain both alt? stalk f5 x oval coarse none smaller axil? 3 petals 5? none none hook? none none brown/green/orange/x|cinquefoil; Dioscurides manuscript|Three tufts of brown threads sit on the stem at leaf joints, not counted as bodies; stem top damaged; stem bends left.
R207 y y y y n whole tap 3 line? none unb? none hair both alt? sessile undiv x narrow smooth none smaller spike 21 petals 5 ball? none none none none brown/green/blue/x|viper's bugloss|About five stems at crown, six spikes; each blue star tips a bristly oval body; bodies in two rows.
R208 y y y n? y? whole round? 1 step? none lower opp plain top ring? sessile undiv x oval fine mid same ends? 20 ball x none none none none none red/green-blue/x/red|Old English herbal manuscript (script visible); no plant name read|Three blades end each branch with stalked red balls between them; white dots along stems; right side torn; show-through.
R209 y y y y n whole fork? 1 plain none unb? none plain stem ring? sessile undiv on? oval smooth none x one 1 tube x none none none band none none/green-red/green-black/x|herb paris|Four red-edged blades form a cross; tube with black tip rises beyond; root uncoloured, hairy outline; small two-tone oval nearby.
R210 y y y y n whole round 1 step? none upper? ring? plain stem unclear stalk f8? x oval smooth mid same ends 3 cup? x none none none none none brown/green/green-red/x|dragon arum|Thick speckled stem splits into five stalks: three leaves with blades along an arched rib, two pointed sheaths with reddish spike.'''
out=['\t'.join(COLS)]
for l in R.split('\n'):
    a,n,t=l.split('|'); f=a.split()
    # ringend follows divide; expect 32 leading fields
    if len(f)!=len(COLS)-2: print(f[0],len(f),len(COLS)-2, list(zip(COLS,f)))
    if len(t.split())>25: print(f[0],'note',len(t.split()))
    out.append('\t'.join(f+[n,t]))
open('readers/deck/a-14.tsv','w').write('\n'.join(out)+'\n')
