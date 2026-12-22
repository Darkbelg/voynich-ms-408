import sys; sys.path.insert(0,'tools')
from check_gq import COLS
V='Voynich manuscript (the manuscript only; no plant or identification)'
# id root stem leaf flower fruit show rootform stems join runner | habit branch surface where insert attach divide ringend outline margin veins change | pos count form petals under form2 | climb marks extra col | note
NL='x x x x x x x x x'   # where..change (9) when no leaves
NF='x x x x x x'
R={
'F068':('y y? n n n under fork 1 plain? none','h x plain',NL,NF,'none x none h/x/x/x','Neck bends left and ends open; loose loops and arcs beside the root body; limbs cross and one tapers to a narrow foot.'),
'F169':('n? y y n n above x 1 x x','unb none plain','stem alt? stalk undiv x wedge fine? none same',NF,'none none none x/h/x/x','Arching stem, eight blades all on outer side, straight side and toothed side; below it narrows to one line, dark blot there.'),
'F031':('y y? y n n whole many 6? plain none','basal none plain','base unclear stalk undiv x oval smooth none x',NF,'none none face h/h/x/x','Five long roots, each with a small face in profile bulge; short neck splits into open stalks, only one carries a club-shaped blade.'),
'F133':('y n y n n whole tap? 0 plain none','basal none plain','base unclear stalk undiv x round smooth none x',NF,'none none none h/h/x/x','About fourteen kidney-shaped blades, stalk ends curled into small loops; stalk lines stop short of the root; bristling side roots.'),
'F236':('y n? y n n whole lumps 0 line? none','basal none plain','base x stalk undiv x round? coarse none x',NF,'none none none h/h/x/x','Two hairy swellings one above the other joined by a neck, long roots below; one broad blade edged with narrow points, top faded.'),
'F097':('y y n n n under many 1 step none','h x plain',NL,NF,'none x none h/x/x/x','Flat shouldered cap under a bare tube-like stem, about nine thick curved roots below; stem ends open near page edge.'),
'F198':('y y y y n whole lumps? 1 line none','unb none plain','stem opp sessile? undiv x oval smooth none x','one 1 brush? x none none','none none none h/h/h/x','Two root bodies with pointed finger-like ends, like paws; one bent root ends in dark blob; bristly spike on top.'),
'F061':('y y? y n n whole fork 3? step none','basal? none plain','base unclear stalk cut x round? smooth none x',NF,'none none none h/h/x/x','Square crown, three root limbs with many rootlets, left limb barely attached; two blades with finger-like lobes; other stalks open-ended.'),
'F162':('y y y y? h whole tap? 1 line none','upper ring? plain','stem x stalk? lob? h h scallop? none x','cluster 3 cup? x ball none','none none none h/h/x/x','Three round bodies each with a double-toothed crown; one large lobed blade curves up the right page edge, badly rubbed.'),
'F024':('y y y n n whole fork? 1 line none','h alt? plain','stem alt sessile? undiv x oval fine? none same',NF,'none none none h/h/x/x','Two curved root legs with short middle root ending in toes; stem top and right side branches open-ended; blade edges hairy.'),
'F126':('y n y n n whole tuft? 0 line none','basal none plain','base x stalk cut x wedge? smooth? none x',NF,'none none none h/h/x/x','One blade in three long wavy-edged lobes on one stalk; root is a small bag of parallel fibres.'),
'F229':('y n y n n whole fork? 0 plain none','basal none plain','base unclear stalk lob? x h scallop none h',NF,'none none none h/h/x/x','Two stalks cross above the root; both run into one broad painted mass with pointed corners, worn along two folds.'),
'F090':('y y n n n under round? 1 line none','h x plain',NL,NF,'none x none h/x/x/x','Barrel-shaped body with bulging rings and rows of short dashes; three thin roots at base; stem stub on top.'),
'F191':('y n y n n whole horiz? 0 plain none','basal none plain','base unclear stalk undiv x round scallop none x',NF,'none none none h/h/x/x','Two painted round blades, third unpainted one between them; left blade worn at the gutter; short root bent to left.'),
'F054':('y y y n n whole round? 1 plain ext?','h alt? plain','stem alt? stalk lob? x oval? smooth none x',NF,'none none none h/h/x/x','Round root body sends a thick strand to a second root cluster without shoot; stem slants right and ends open; blade lobes lobed again.'),
'F155':('y n y n n whole fork 0 plain none','basal none plain','base x stalk undiv x round? scallop? none x',NF,'none none none h/h/x/x','One large blade, perhaps two overlapping; three parallel stalk lines suggest two stalks; root is two thin limbs.'),
}
ids='F068 F169 F031 F133 F236 F097 F198 F061 F162 F024 F126 F229 F090 F191 F054 F155'.split()
with open('readers/ms/b-F10.tsv','w') as f:
    f.write('\t'.join(COLS)+'\n')
    for i in ids:
        *p,n=R[i]; c=[i]+' '.join(p).split()+[V,n]
        assert len(c)==len(COLS),(i,len(c),len(COLS))
        assert len(n.split())<=25,(i,len(n.split()))
        f.write('\t'.join(c)+'\n')
X={
'F068':'root yes n n none whole|loose loops beside body do not connect clearly|only a forked root body with short open neck',
'F169':'leaf no n n none whole|stem outline narrows to a single line at the bottom|leafy arching shoot, no thickened root body',
'F031':'shortened yes n n touches cut|all stalks but one end open without blades|root, stalks and one blade, no flower',
'F133':'shortened yes n n none whole|stalk lines stop before reaching the root|root with stalked blades, no flower or fruit',
'F236':'shortened yes n n touches cut|blade sits almost directly on upper root swelling|root with one blade, no flower or fruit',
'F097':'root yes n n none whole|stem ends open, stray stroke beside its top|roots under a bare stem stub, no leaves',
'F198':'complete yes n n none whole|two root bodies meet separately at the stem base|root, stem, two leaves and a spike',
'F061':'shortened yes n n none whole|left root limb nearly detached; some stalks end open|root crown with two stalked blades, no flower',
'F162':'complete yes n n none hidden|blade outline interrupted by rubbing along right edge|root, stem, blade and three crowned heads',
'F024':'shortened yes n n touches whole|left blades do not quite reach stem; stem open above|root, stem and blades, top left open',
'F126':'shortened yes n n none whole|-|root, stalk and one three-lobed blade only',
'F229':'shortened yes n n touches fold|root line runs into foot of neighbouring vessel|root with stalked blades, no flower or fruit',
'F090':'root no n n touches whole|pointed root from the left neighbour overlaps the body|swollen body with thin roots and stem stub',
'F191':'shortened yes n n none fold|middle blade outlined but not painted|root with stalked blades, no flower or fruit',
'F054':'shortened yes n n touches whole|strand links root body to second root cluster|root, stem and two blades, no flower',
'F155':'shortened yes n n touches whole|third stalk line runs beside the stalk|root, stalk and large blade, no flower',
}
with open('readers/ms/x-b-F10.tsv','w') as f:
    f.write('id class sure cutface binding neighbour edge breaks deciding'.replace(' ','\t')+'\n')
    for i in ids:
        a,b,d=X[i].split('|'); assert max(len(b.split()),len(d.split()))<=12,i
        f.write('\t'.join([i]+a.split()+[b,d])+'\n')
