H='id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split()
SP='Still plausible'; SU='Supported'
VP='A hollow object would show the far rim or the inside of its wall, a closed base, and no joining line to a plant or a frame. A solid ornament or row marker would show a closed or merely patterned top.'
CORR='The recorded confidence is about how the marks like writing belong to the object (shelf-study/vessels.md), not about it being a container.'
CTRL='The open-mouth rule found only 11 of 32 known containers and also passed 3 of 20 solid objects'
CH='A picture of the same object with something put in or taken out, or a rule for open mouths that passes its controls.'
MI='A labelled medieval drawing of a hollow object and of a solid stand in this same stacked form.'
XC='The recorded confidence is about whether marks like writing belong to the drawing (shelf-study/vessels.md), so it never measured how sure the plant part reading is.'
XP='A plant part would be joined to stalks above and its side lines would run on into strands or show a cut face. '
R=[]
def v(i,n,scan,box,fol,why,conf,obs,ce,nar,corr=CORR,places=None):
    R.append([i,SP,why,conf,VP,obs,ce,CH,MI,nar,corr,'re-observation',places or f'scan {scan} box {box} ({fol})'])
v('V041','V40',180,'5216,1121,5552,1819','f. 102r2',CTRL+', so the open top cannot settle it. Nothing seen speaks against a container.','medium',
 'Both readers: stands free, open top with nothing emerging, two tiers, base ring with three feet. Both saw a surface or level inside, one also the inner wall. I saw a hatched inner wall with a green oval lower down. The left side is worn and near the fold.',
 'The green oval lies inside a hatched ring, which looks like a level inside a mouth. That goes further than a solid ornament needs.',
 'V40 is drawn as a free-standing object on feet with an open mouth and a green surface inside it.')
v('V042','V41',180,'5212,1840,5561,2743','f. 102r2',CTRL+', so the open top cannot settle it. Nothing seen speaks against a container.','medium',
 'Both readers: stands free, open top with nothing emerging, two tiers, closed base ring, inner wall visible. One doubtfully adds a level inside. I saw nested ovals with a hatched inner wall and a small faintly coloured oval.',
 'The hatched inner wall below the rim is what a mouth would look like, and a closed base ring speaks against an optical tube.',
 'V41 is drawn as a free-standing two-part cylinder with an open mouth and a closed base ring.')
v('V043','V42',181,'243,413,611,1464','f. 102v2',CTRL+', so the open top cannot settle it. The narrow blue shaft between the two drums leaves a stand or ornament possible.','medium',
 'Both readers: stands free, open top with nothing emerging, inner wall visible, three feet, marks like writing on two parts. They differ on whether the body is stacked tiers or swellings. I saw a hatched inner wall in the top oval and one narrow shaft joining two drums.',
 'The mouth is clearly drawn with a rim and a hatched wall. The marks on two drums would suit two filled parts, but their meaning is not used here.',
 'V42 is drawn as one free-standing assembly of two drums on three feet with an open mouth at the top.')
v('V044','V43',181,'243,1460,718,2512','f. 102v2',CTRL+', so the open top cannot settle it. Nothing seen speaks against a container.','medium',
 'Both readers: touched or overlapped by a plant without joining it, open top with nothing emerging, inner wall visible, separate feet, closed lower end. I saw a deep hatched mouth, and the leaf at the right stays outside the outline.',
 'The deep hatched mouth is among the clearest on these pages.',
 'V43 is drawn as a separate object with an open mouth and a closed base on curved feet. A plant crowds it but is not joined.')
v('V045','V44',182,'350,245,711,1455','f. 102v1',CTRL+', so the open top cannot settle it. Two narrow shafts and a base like a fan of strands also suit a stand or ornament.','low',
 'Both readers: overlapped by a plant without joining, open top with nothing emerging, a level inside (one doubtful), base like root strands. One doubtfully saw rootlets. They differ or doubt how the lower end closes. I saw a rim round a blue oval with inner rings, and a small collar splitting into about eight pointed strands.',
 'The drums narrow twice to thin painted shafts and the foot looks like strands, so a single hollow body is not what the outline suggests.',
 'V44 is drawn as one made-looking object with a rimmed, blue-centred top. No line joins it to the plant whose leaf touches it.',
 CORR+' The pointed feet of the record were coded as root-like strands by both readers.',
 'scan 182 box 350,245,711,1455 (f. 102v1) ; scan 182 box 330,1050,780,1500 (f. 102v1, foot) ; scan 182 box 350,230,750,560 (f. 102v1, top)')
v('V046','V45',182,'418,1676,808,2600','f. 102v1',CTRL+', so the open top cannot settle it. The mouth is filled with brown paint, which could be a level inside or a solid top.','low',
 'Both readers: touched by a plant without joining, open top (one doubtful), a level inside (both doubtful), closed base ring, no feet. I saw a rim round an evenly brown oval, with no inner wall between rim and paint.',
 'The thick rim round the brown oval looks like a filled mouth. Against that, the narrow link between the two drums suits a stand or two pieces.',
 'V45 is drawn as a separate object of two drums on a closed base ring, with a rimmed brown oval on top.',
 CORR,'scan 182 box 418,1676,808,2600 (f. 102v1) ; scan 182 box 400,1680,720,1980 (f. 102v1, top)')
def x(i,ver,scan,box,fol,why,conf,pred,obs,ce,ch,mi,nar,corr,extra=''):
    R.append([i,ver,why,conf,pred,obs,ce,ch,mi,nar,corr,'re-observation',f'scan {scan} box {box} ({fol})'+extra])
x('V047',SP,161,'1170,1490,1270,1650','f. 88r','The rule fixed for plant parts needs both readers to see a joining line and a continuing outline, rootlets or cut face. One reader saw no continuation. The open lower end speaks against a holder but does not show the plant running on.','medium',
 XP+'A small holder would have a closed bottom or foot and stand apart from the leaf.',
 'Both readers: open rims, leaf at the top, no foot, lower end runs on without a closing line, joined to a plant (one doubtful). They differ on the outline: continues, or none (doubtful). I saw the leaf end stand inside the upper ring, a second ring below it, and two loose strokes that do not meet.',
 'A holder with no bottom, hanging below a leaf in the middle of a row of roots, makes little sense. The same rule in its earlier form (lower end runs on) is met by both readers.',
 'A second drawing in MS 408 or elsewhere where such nested rings are clearly part of a root or leaf, or clearly a holder.',
 'A clear parallel for a leaf whose tip ends in nested rings.',
 'X01 has no closed bottom and no foot, and the end of the F007 leaf stands in its upper ring.',XC,
 ' ; scan 161 box 1000,1300,1450,1750 (f. 88r, with the leaf and root of F007)')
x('V048',SU,161,'1390,1320,1625,1500','f. 88r','Both readers saw it joined to the plant, with a continuing outline, rootlets and a cut face. A bowl would need a closed bottom and has none.','high',
 XP+'A bowl would have a closed bottom with the roots hidden or outside it.',
 'Both readers: joined, two stalks at the top, irregular outline, root strands, outline continues, rootlets, cut face, lower end runs on. I saw the two side lines go down from the flat oval directly into the orange root strands, with fine rootlets.',
 'The flat oval with its crisp front edge does look like the rim of a bowl.',
 'A closing line under the oval, which is not there at this resolution.',
 'None needed for this question. Which plant has such a flat crown is another matter.','-',XC+' The remark that a bowl and a root crown are both possible can go.')
x('V049',SU,162,'1960,1290,2355,1625','f. 88v','Both readers saw it joined, with an outline that continues into the plant and its root. Jars would be separate bodies with closed bottoms.','medium',
 XP+'A group of jars would show separate bodies, each with its own closed bottom.',
 'Both readers: joined, stalks at the top, irregular outline, root strands, lower end runs on. One doubtfully saw rootlets, the other doubtfully a cut face. I saw round ends at several angles on one curved body, stalks standing in three or more of them, and long strands running right from that body.',
 'That the ends are cut was coded by one reader only, and with doubt. They could be natural buds or sockets of old stems.',
 'Side lines that close below the round ends, or a drawing of the same plant with natural round knobs.',
 'A labelled medieval root drawing with the same round ends, to tell cut stubs from natural ones.',
 'The round ends belong to one branched rootstock of F019 that bears stalks and runs out into roots. Whether they are cut is open.',XC,
 ' ; scan 162 box 1750,1050,2700,1800 (f. 88v, with stalks and root strands)')
x('V050',SU,164,'4380,2680,4690,3270','f. 90r1','Both readers saw it joined, with a continuing outline and cut faces. A stemmed cup would have an open mouth, and both saw a closed top.','high',
 XP+'A stemmed cup would show an open mouth or a rim across the top and a foot of its own.',
 'Both readers: joined, closed top that runs on into the stalks, irregular outline, cut faces, roots. I saw the leaf stalks run down into the body with no rim between, three round stubs at its shoulder, a ring at the waist, and side lines that spread into the roots.',
 'The ring at the waist and the peg below it with a rounded, closed lower end look like a cup on a stem or a piece set into the root.',
 'A rim line across the top between stalks and body, which is not there.',
 'A labelled drawing with a similar peg set into a spreading root, to explain the ring and the rounded end.','-',
 XC+' The record calls the link to the root direct, but both readers saw the central peg closed below, with the roots starting beside and under it.',
 ' ; scan 164 box 2962,0,5379,3761 (f. 90r1, whole plant)')
x('V051',SU,164,'4200,380,4860,965','f. 90r1','Both readers saw it joined to a stalk, with the outline running on into the plant. A vessel on its side would be a separate object with a base.','high',
 XP+'A vessel on its side would lie free, with a foot or flat base at one end.',
 'Both readers: joined, one swelling, no base, outline continues, and both called it a flower head. They differ on whether the dotted disc is an opening. I followed the stalks of both heads down to the same stock of H121. Both heads are alike. The readers were asked about one head only.',
 'The dotted oval at the end could pass for an open mouth, and one reader doubtfully coded it so.',
 'A break in the stalk or a base on the blue body, neither of which is there.',
 'What the dotted disc is (seeds, florets or the crown of a fruit), which would tell flower from fruit.','-',XC,
 ' ; scan 164 box 3180,1440,3720,2150 (f. 90r1, second head) ; scan 164 box 2962,0,5379,3761 (f. 90r1, both stalks to the stock)')
x('V052',SU,164,'6650,1695,7080,2130','f. 90r2','Both readers saw it joined to the plant, with side lines that run on into the two cords below and no closed bottom. A vase would have a bottom or foot.','medium',
 XP+'A vase would have a closed bottom or foot, and the plant would not go on below it.',
 'Both readers: joined, stalks at the top, one bulging body, root strands, outline continues, no foot, lower end runs on. Both doubtfully coded an open top. I saw the left side line run straight into the left cord. The right side line ends in a dark point where the right cord begins. The cords cross and reach the brown knobs of the root.',
 'The broad dotted rim round the stalks and the green bands look like a decorated pot, and one reader called it pot-like. A pot drawn over a stem that shows again below would look much the same.',
 'A closing line at the bottom of the body, or a labelled plant picture with a pot drawn in this way in mid-stem.',
 'A labelled medieval drawing of a bulb or swelling with such a rim and bands.',
 'The body has no bottom and runs on into the two cords of the root. What its rim and bands show is open.',
 XC+' The three earlier judgements (ambiguous, plant favoured, rejected) can be replaced by plant part, with the vase-like rim noted.',
 ' ; scan 164 box 6650,1950,7100,2300 (f. 90r2, lower end) ; scan 164 box 6350,1400,7400,2700 (f. 90r2, with stalks and root)')
x('V053',SU,175,'1380,160,1690,700','f. 99r','Both readers saw the tubes joined to a plant and running on below with no closed bottom, and both named roots in their description. Separate tubes or vessels would be closed or stand apart.','medium',
 XP+'A group of tubes or vessels would show separate bodies with their own closed ends.',
 'Both readers: joined (one doubtful), open round ends, no foot, lower end runs on (one doubtful). One saw the outline continue and doubtfully a cut face, the other doubtfully saw neither, yet described stem and roots. I saw seven round ends, a stalk standing in the top one, and the outer lines of the lower tubes run down into one bundle that splits into curved tips.',
 'One reader coded no continuing outline (doubtful) and no root base, so the coded rule for plant parts is not met by both. The verdict rests on the lower end, their descriptions and my look.',
 'A third blind reader who sees closed ends or gaps between tubes and root.',
 'A clear view by a new reader of the join between the lower tubes and the root tips.',
 'The seven tubes form one drawing with a stalk above and root tips below. Whether they are cut stems, hollow stems or stubs of the rootstock is open.',XC,
 ' ; scan 175 box 1330,430,1760,730 (f. 99r, tubes running into the root)')
open('judges/a-04.tsv','x',encoding='utf-8').write('\n'.join(['\t'.join(H)]+['\t'.join(r) for r in R])+'\n')
