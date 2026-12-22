import sys; sys.path.insert(0,'tools')
from check_gq import COLS
N='Voynich manuscript recognised; no plant'
NF='x x x x x x'  # pos count form petals under form2
R=[
# root stem leaf flower fruit show rootform stems join runner | habit branch surface where insert attach | divide ringend outline margin veins change | pos count form petals under form2 | climb marks extra colours
('F173','y y y n n whole horiz 1 plain? none unb none plain stem opp stalk cut x round coarse none same '+NF+' none none none brown/green/x/x',N,'Five leaves, one at top. Sideways root in three pieces: segmented left arm with round end, thick right arm, lower strand curling down.'),
('F227','y y y h h whole round? 1 plain? none h h plain h h h h h h h h h '+NF.replace('x','h')+' none h none brown/green/h/h',N,'Upper part and right side lost under dark stain. Stem widens into green area; one pointed tooth at left. Root a flat bumpy block.'),
('F041','y y y n n whole fork 1 plain none unb none plain stem alt? sessile? undiv x narrow smooth side? same '+NF+' none none none red/green/x/x',N,'Three leaves on one side only, with dark cross strokes. Root: two curled lobes and a long limb bending sideways. Stem top open.'),
('F094','y y y n y whole horiz 1 plain none wind none plain stem alt stalk undiv x heart? smooth none same side? 3 dots? x none bunch? none none none brown/green/x/red','Voynich manuscript recognised; a heart-leaved climber with red berries in general, no species','Thick lying root covered with hairs. Long arched stem tapering to a wavy tip. Two red beaded hanging bodies, one similar green one.'),
('F147','y y y n n whole horiz 1 step? none lower irr plain stem alt? stalk undiv x oval smooth? none same '+NF+' none none none brown/green/x/x',N,'About fifteen leaves with wavy outline and long drawn-out tips. Knobby root bends sideways, then back into a thin tail.'),
('F200','y y y y n whole round? 1 plain none upper ring joint? stem opp sessile undiv x oval? smooth none same ends 3 cup? x none none none none none brown/green/blue/x',N,'Three leaf pairs, each blade pointed at both ends and joined by its inner corner. Blue balls with open ring on top. Root tail long.'),
('F014','y y y n n whole tap? 1 plain none lower irr plain stem unclear stalk undiv x oval coarse none x '+NF+' none none none brown/green/x/x',N,'Stem gives one leaf stalk, one short open stub and one long arm bent at right angles. Bent root with lengthwise lines and side roots.'),
('F068','y y n n n under fork 1 plain none x x plain x x x x x x x x x '+NF+' none none none brown/x/x/x',N,'Root of several twisted, crossing limbs. Neck runs up without break and ends open in two points.'),
('F121','y y y n n whole fork? 1 line? ext? unb none plain stem alt sessile? undiv x oval smooth none same '+NF+' none none none brown/green/x/x',N,'Arched stem with about fourteen leaves on outer side only. Base has two pointed roots and a third arm ending in pale green oval.'),
('F174','y y y y n whole tap 1 plain none unb none plain stem opp sessile undiv x narrow? fine none same one 1 rays? x none none none none none red/green/none/x',N,'Four pairs of drooping leaves, toothed on upper edge. Bumpy root. Stem widens like a vase below flower; dark ring with small marks inside.'),
('F229','y n y n n whole fork? 0 plain none basal none x base unclear stalk lob? x arrow? scallop? none x '+NF+' none none none brown/green/x/x',N,'Two crossing stalks reach one continuous green area, perhaps two overlapping blades with horn-like corners. Brown patches. Small root with two thin limbs.'),
('F042','y y y n n whole round 1 step? none upper irr plain stem unclear stalk undiv x heart? scallop? none x '+NF+' none none none brown/green/x/x',N,'One leaf bent to left, and a short stub split in two. Root body notched at top, with long thin roots swept left.'),
('F095','y y n n n under tap 1 plain none x x plain x x x x x x x x x '+NF+' none none none red/x/x/x',N,'Long red root with paired wavy side roots, two thicker shoulders at top. Open neck curls over to right. Tip runs through writing.'),
('F148','y y y y n whole fork? 1 plain none unb none plain stem opp? stalk cut x round smooth none same one 1 tube x none none none none none brown/blue/blue/x',N,'Six star-shaped blue leaves with seven to nine narrow points. Large blue tube with open oval mouth on top. Swollen root splits in two.'),
('F201','y n y n n whole horiz 0 cut none basal none x base unclear stalk undiv x oval smooth none same '+NF+' none none none red/green/x/x',N,'Five stalked leaves stand on a flat oval face, some cut by page edge. Massive root covered with spikes, dividing into pointed limbs.'),
('F015','y n y n n whole fork? 0 scales? none basal none x base unclear centre? cut x round smooth none x '+NF+' none none none red/green/x/x',N,'One star-shaped leaf with nine points. Fan of bristles at crown, crossed by a drawn arc. Two round lumps, then long looping limbs.'),
]
X=[
('F173','shortened','yes','n','n','none','whole','dotted, broken outline where stem meets root','root, stem and leaves, but no flower or fruit'),
('F227','shortened','no','n','n','none','hidden','-','root, stem and green blade; top lost under stain'),
('F041','shortened','yes','n','n','touches','whole','stem top open; upper leaf joins only by its upper line','root, stem and three leaves, no flower or fruit'),
('F094','complete','yes','n','n','none','whole','lowest right leaf is separate from its stalk','root, long stem, leaves and hanging beaded bodies'),
('F147','shortened','yes','n','n','touches','whole','small gap and shoulder between stem and root','root and leafy stem without flower or fruit'),
('F200','complete','yes','n','n','none','cut','stem lines interrupted at the leaf pairs','root, stem, leaf pairs and three blue heads'),
('F014','shortened','yes','n','n','none','whole','two stem arms end open without leaf','root with stem and one leaf, other arms end empty'),
('F068','root','yes','n','n','none','whole','neck ends open at the top','only root limbs with a short open neck'),
('F121','shortened','yes','n','n','none','whole','stem line overlaps the root neck at the base','root and leafy stem without flower or fruit'),
('F174','complete','yes','n','n','touches','whole','stem swells and stays open under the flower','root, stem, leaves and one flower at top'),
('F229','shortened','yes','n','n','touches','fold','two stalks cross and enter one green area','root with stalks and leaves, no flower or fruit'),
('F042','shortened','yes','n','n','touches','whole','second stem arm ends in two open points','root with stem and one leaf, no flower or fruit'),
('F095','root','yes','n','n','none','whole','neck ends open; tip continues through the writing','red root with side roots, only an open neck above'),
('F148','complete','yes','n','n','touches','whole','-','root, stem, leaves and a large blue tube on top'),
('F201','shortened','yes','y','n','none','cut','leaf stalks stand separately on the flat face','large root with flat top and leaves, no flower'),
('F015','shortened','yes','n','n','none','whole','leaf stalk is lost among the bristles at the crown','root with one leaf, no flower or fruit'),
]
out=[COLS]
for i,c,n,t in R:
    r=[i]+c.split()+[n,t]; assert len(r)==len(COLS),(i,len(r)); assert len(t.split())<=25,(i,len(t.split())); out.append(r)
open('readers/ms/a-F04.tsv','w').write(''.join('\t'.join(r)+'\n' for r in out))
for r in X: assert len(r)==9 and len(r[7].split())<=12 and len(r[8].split())<=12,r
open('readers/ms/x-a-F04.tsv','w').write(''.join('\t'.join(r)+'\n' for r in [('id','class','sure','cutface','binding','neighbour','edge','breaks','deciding')]+X))
