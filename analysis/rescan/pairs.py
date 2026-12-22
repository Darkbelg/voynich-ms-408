"""Observations and source rectangles. A missing rectangle means the entire saved view."""
items = []
def add(section, anchor, title, caption, notes, *panels):
    items.append((section,anchor,title,caption,notes.split(),panels))

add('Plants','spines','Six prickly heads above star-shaped leaves',
    'Look at the combination. Tall stalks carry leaves divided into long points, with spiny round bodies above them. Venice has six on one upright axis. MS 408 has six on two branches of three. Rome gives the best comparison for the two sprays, but adds pink flowers and more heads. Neither book explains the larger prickly disk crossing the Voynich stem halfway down. I would test castor first, with the identification still open.',
    'marciana simples plantcheck',
    ('14','MS 408 · f. 6v',(1010,530,2695,3705)),
    ('ma:0525','Venice · Marciana Lat. VI, 59 · f. 240r',(65,12,1240,1777)),
    ('rom:390','Rome · Casanatense 459 · PDF p. 390',(12,42,1100,1695)))

add('Plants','names','The same name in Venice and Rome',
    'Venice lists cici and Catapucia maior on the reverse of the picture. Compare minor on the preceding leaf. The end of the Rome entry refers to another chapter under Catapucia maior. Check the opening beside the large P as well. There is cici on the first line and the name Catapucia maior runs across the line break. The readers selected the pictures separately, yet this overlap in the lists of names suggests the books may draw on the same tradition. Neither gives the spelling of a Voynich word.',
    'marciana simples',
    ('ma:0526','Marciana · f. 240v · list of names',(240,186,695,671)),
    ('rom:390','Casanatense · end of right column',(597,1045,996,1415)),
    ('ma:0524','Marciana · f. 239v · different entry',(223,160,737,621)),
    ('rom:390','Casanatense · opening of left column',(75,991,535,1194)))

add('Plants','stars','A test against other star-shaped leaves',
    'The Morgan catalogue calls its lower plant castor. Three star-like leaves and a small terminal cluster support the comparison. MS 408 f. 16r has very similar leaves too, but its top splits into sprays of small red marks. Globe thistle also fits the heads on f. 6v. It fits the radiating leaf divisions less well. The leaves and heads together carry more weight than the count of six.',
    'plantcheck marciana',
    ('14','MS 408 · f. 6v · upper plant',(1070,525,2690,3005)),
    ('mo:074r','Morgan M.873 · f. 74r · Palma Christi',(23,321,384,507)),
    ('31','MS 408 · f. 16r',(843,213,2630,2900)))

add('Plants','order','Do the plants on either side match?',
    'Read each row from left to right. The centres resemble one another. The flanking plants do not. In particular, compare the single star of narrow points on f. 7r with the many overlapping broad blades on f. 241r. In Venice the writing occupies the intervening sides. This checks one proposed match in the present order of the books. It cannot rule out rearrangement.',
    'marciana',
    ('13','MS 408 · f. 6r'),
    ('14','MS 408 · f. 6v'),
    ('15','MS 408 · f. 7r'),
    ('ma:0523','Venice · f. 239r'),
    ('ma:0525','Venice · f. 240r'),
    ('ma:0527','Venice · f. 241r'))

add('Plants','water','A notched leaf and a scaly horizontal base',
    'The base is the best reason to take a water lily seriously. Look at the crowded, dotted ends on the right of f. 2v. The Italian Nenufaro has a similar base and separate long leaf and flower stalks. The French picture has two crossing scaly bars, followed on the next page by Nenufar. In MS 408 one shaft reaches the base. The large green blade obscures how the flower connects. The two Wellcome books may reflect one convention.',
    'otherbooks us',
    ('6','MS 408 · f. 2v',(200,105,2665,3675)),
    ('it:26','Wellcome MS.336 · f. 11r',(109,340,520,789)),
    ('fr:360','Wellcome MS.626 · f. 178r',(314,515,612,876)),
    ('fr:361','Wellcome MS.626 · f. 178v',(67,70,366,244)))

add('Plants','water-control','Why the notch alone is a poor guide',
    'The asaro leaves are even rounder, but they join at a plain patch. Compare the differently shaped bases in the two Morgan pictures. The little notched leaves near the tricolour vessel on f. 101v also lack a clear repeat of the horizontal scaly base. I would leave their short inscriptions unassigned.',
    'otherbooks us',
    ('179','MS 408 · f. 101v · second row',(277,488,1950,1540)),
    ('itn:0007','Wellcome MS.336 · f. 2r · asaro',(270,160,2205,2310)),
    ('mo:065v','Morgan M.873 · f. 65v · Nenufar',(6,54,213,367)),
    ('mo:074v','Morgan M.873 · f. 74v · right plant',(325,64,537,357)))

add('Plants','fans','Three fans above paired leafy branches',
    'The middle head rises above two others. Narrow leaflets line ascending branches on both sides. Rome’s Valeriana has three main tiers of leafy branches, red sprays and roots swept to one side. MS 408 has four tiers, three pale fans and long spreading roots. A second Rome page comes closer at the fans, but the leafy branches divide again. The drawing does not pick a unique name.',
    'simples',
    ('165','MS 408 · f. 90r',(690,116,2590,3685)),
    ('rom:542','Casanatense 459 · PDF p. 542',(171,30,990,1004)),
    ('rom:217','Same book · PDF p. 217',(90,96,1094,1637)))

add('Plants','beads','Small beads along one side of a curve',
    'Both artists drew rows of round units above broad, pointed leaves. On f. 30v four curved stalks meet together, the two outside ones bearing their dots above the curve. In the Lingua canis entry, six sprays leave the stem at different heights and carry their dots below. The thick horizontal root in MS 408 is a further obstacle.',
    'simples',
    ('60','MS 408 · f. 30v',(642,615,2847,3759)),
    ('rom:295','Casanatense 459 · f. 147v · left entry',(135,65,667,1137)))

add('Plants','threes','Three groups of three, with a red root',
    'Compare the drooping outer flower on each side. In Florence the teeth run up the flower stems. In MS 408 two broad saw-edged blades sit behind the sprays. The red root has six pale cut ends. Florence has three tapering ends, two of them looped. Florence repeats the three trios with a very different root on image 140. This is a shared arrangement.',
    'florence plantcheck',
    ('28','MS 408 · f. 14v',(960,911,2780,3650)),
    ('fl:0064','Florence BL 2 106 · image 64',(402,123,2968,3105)),
    ('fl:0140','Florence · image 140'))

add('Plants','bands','Alternating red and green arcs',
    'Both pictures stack curving red and green strips with dotted edges. The Cotton artist separates the red tips from green blades on three stems. In MS 408 pale dotted strips follow both colours above a single bare shaft. The comparison gives a reason to check for two kinds of parts, even where the paint touches.',
    'restored',
    ('7','MS 408 · f. 3r',(1190,142,2520,2270)),
    ('vit:054','Cotton Vitellius C III · f. 23r',(56,72,363,575)))

add('Plants','bands-roots','Beneath the red and green arcs',
    'Follow the stem down on f. 3r. The single stalk ends in a loose fan of reddish-brown roots. The longest on the right bends down, runs out sideways and turns up at the tip. Several paler threads hang between thicker strands. In Cotton three stems meet a short curved rim. A dense fringe of thin wavy roots hangs below it. The shared tuft gives little support for identifying the two as the same plant. The pictures are enlarged separately.',
    'restored',
    ('7','MS 408 · f. 3r · base of the single stalk',(890,2660,2370,3620)),
    ('vit:054','Cotton Vitellius C III · f. 23r · base of three stems',(85,431,305,574)))

add('Plants','vervain','Can the roots and red sprays identify the plant?',
    'Cotton f. 23r is the closer match for the simple green blades and long red arcs. But two leaves later the mugwort entry combines a similar tuft of roots with dotted red sprays and even has a single upright stem. Its green branches divide into smaller points. Look closely at MS 408. The dots follow pale margins on both colours. It remains possible that each red band belongs to a blade below it. I would test vervain first of these two, with the identity open.',
    'restored',
    ('7','MS 408 · f. 3r',(910,197,2500,3620)),
    ('vit:054','Cotton · f. 23r · vervain',(56,72,363,575)),
    ('vit:059','Cotton · f. 25v · mugwort',(172,182,469,672)))

add('Plants','vervain-name','Which picture carries the name?',
    'On the left, the red name Æsc þrote is split across the Cotton stems. The name recurs in the first lines beneath the roots. Cockayne translates the entry as vervain. In the middle, read the split name just above the mugwort roots. On the right, the Morgan catalogue identifies the plant marked Berbena as vervain. Its stalks branch repeatedly and the spikes sit at the ends. That name alone does not predict the stack of alternating arcs on f. 3r.',
    'restored',
    ('vit:054','Cotton · f. 23r · heading and opening',(78,311,356,664)),
    ('vit:059','Cotton · f. 25v · heading and opening',(175,485,459,774)),
    ('mo:019r','Morgan M.873 · f. 19r · upper plant',(2,26,387,295)))

add('Plants','f3r','Vervain on f. 3r · one long passage and three short ones',
    'We are holding vervain fixed for the full plant. Read down the left side. Two readers independently found ten lines above a gap, then four, three and three below. In each of the last two groups the first two lines face short stretches across the stalk. The last line stops early. A longer account followed by three uses is worth testing. A single block of directions below the gap is also possible.',
    'f3r/ink-a f3r/ink-b f3r/README',
    ('7','MS 408 · f. 3r · full page'),
    ('7','A · ten lines',(303,470,1435,1410)),
    ('7','B, C and D · the lower writing',(238,1510,2337,2601)))

add('Plants','four-starts','What changes at the four openings?',
    'Compare the first tall form. Two shafts alternate with one shaft and a returning arm. Look immediately to the right of that initial for a bar with two feet, one additional cup and a rounded stroke. A and C have faint traces above the bar. The oval in C is open at the top. B and D share the diagonal tail, then D continues. The four openings share a pattern. They do not give four identical spellings.',
    'f3r/ink-a f3r/ink-b',
    ('7','A · 7001001–5',(343,494,771,694)),
    ('7','B · 7011001–5',(303,1556,731,1756)),
    ('7','C · 7015001–8',(339,1907,767,2107)),
    ('7','D · 7020001–8',(291,2200,719,2400)))

add('Plants','vervain-repeat','Does the first shape sequence stay with the plant?',
    'The visual index points from the start of A to the end of a line on f. 54r. Look above the paired feet in each. The raised mark is much clearer on f. 54r. At the end of C’s matching stretch an extra low arch appears before the hook. I would keep all three apart when looking for a name.',
    'f3r/ink-a f3r/ink-b f3r/README',
    ('7','f. 3r · A · 7001001–5',(340,480,750,748)),
    ('107','f. 54r · 107012021–25',(1180,2240,1590,2508)),
    ('7','f. 3r · C · 7015001–8',(340,1860,750,2128)))

add('Plants','vervain-compare','The second opening beside other plants',
    'B begins with one tall shaft, a barred pair, an extra cup, a round shape and a descending diagonal. The visual index returns similar openings on three other leaves. Compare the next shapes. Does the sequence continue alike? A name and an instruction could both recur. The position alone cannot distinguish them.',
    'f3r/ink-b f3r/README',
    ('7','f. 3r · B · 7011001–5',(288,1550,758,1770)),
    ('104','f. 52v · 104007001–5',(767,883,1237,1103)),
    ('177','f. 100r · 177001001–5',(245,1239,715,1459)),
    ('178','f. 101r · 178010001–5',(3118,1716,3588,1936)))

add('Plants','vervain-eight','How far does the opening repeat?',
    'Both passages begin below an earlier block of text. The first eight indexed shapes agree in order, even if we ignore the gaps. The left arm of the tall initial curves back on f. 3r and trails off on f. 52v. After the second diagonal f. 3r has a hook and f. 52v has an oval. I would test a common opening to different directions first. An ingredient common to both entries remains possible.',
    'f3r/ink-b f3r/README',
    ('7','f. 3r · 7011001–8',(302,1560,946,1780)),
    ('104','f. 52v · 104007001–8',(788,895,1432,1115)))

add('Plants','vervain-formulas','Vervain and rue occur together for two purposes',
    'The Vatican copy puts vervain fifth of six plants for sore eyes in the lower left column. In the right column it is first, before rue, in a formula for bringing on menstruation. In Heidelberg the same pair follows fennel in a remedy for the eyes. To test the menstrual reading, look for the further change from two herbs eaten with pork fat to two roots whose juice goes with wine. The plant pair alone would miss this distinction.',
    'f3r/medicine f3r/README',
    ('pal:48r','Vatican Pal. lat. 1304 · f. 48r · §208',(266,1992,955,2225)),
    ('pal:48r','Same leaf · §213',(948,1137,1679,1441)),
    ('hd:088r','Heidelberg Cpg 644 · f. 88r',(257,218,1089,555)))

add('Plants','vervain-roots','Does the writing have room for two named roots?',
    'The third line of B gives the closest formal parallel to “root of one plant, root of another”. The second and fourth groups look alike in the index. Compare the left eye of the tall form, then the mark over the low pair. All four gaps are uncertain. The first four groups also share their first three indexed shapes. It is too early to read the repeated part as “root”.',
    'f3r/ink-a f3r/README',
    ('7','B · third line · 7013001–29',(351,1743,1614,1953)),
    ('7','Second · 7013007–12',(575,1768,859,1934)),
    ('7','Fourth · 7013019–24',(1086,1768,1370,1934)))

add('Plants','vervain-astrology','The name under Taurus and under Venus',
    'The first two books share the same tradition. The Taurus entries mention eyes. In the third picture another text in the Montpellier volume associates the plant with Venus and describes wearing the root at the neck for scrofula. It matters whether the writer is naming the plant, setting a gathering time or describing what to do with it.',
    'f3r/medicine f3r/README',
    ('bel:134r','Add MS 41623 · f. 134r · Taurus',(125,567,1157,935)),
    ('hl:069','Montpellier H 277 · f. 32r · Taurus',(416,476,927,966)),
    ('hl:078','Montpellier H 277 · f. 36v · Venus',(239,477,726,906)))

add('Plants','vervain-jars','Can the small drawings carry the name?',
    'The strongest leaf comparison in the earlier lists is no. 163. Its tooth-like points sit on blue divisions and the narrow base ends in a single swelling. The best root comparison is no. 205 beside vessel 39. Look at its top edge. Two little points on the left and three on the right also occur on f. 47v. The f. 3r roots join without that double row of points. I would keep both small drawings unassigned to vervain.',
    'f3r/v39 f3r/README',
    ('178','f. 101r · no. 163',(4980,940,5900,1740)),
    ('180','f. 102r2 · no. 205',(5460,242,6950,1025)),
    ('94','f. 47v · competing root',(530,2810,2880,3750)),
    ('7','f. 3r · vervain premise',(890,2660,2370,3620)))

add('Plants','vervain-rue','If no. 205 were vervain, where is the rue?',
    'Testing the first pair of §213 against vessel 39 would require the drawing on the right to supply rue, assuming two plants in written order. Its large blue flower and the arm reaching towards the broad leaf differ from the fine branching tips in both rue pictures. The Morgan drawing marked Ruta is the middle plant. No second pair of willow and madder roots has been established.',
    'f3r/v39 f3r/README',
    ('180','MS 408 · f. 102r2 · vessel 39 and both drawings',(5140,220,8130,1370)),
    ('mo:076v','Morgan M.873 · f. 76v · Ruta',(155,11,330,350)),
    ('an:128v','Morgan M.652 · f. 128v · garden rue'))

add('Plants','poppy','Four swollen tips, one drooping left',
    'This resemblance to a plant catalogued as poppy survives the count and the bend of the left stalk. It weakens at the openings. The Voynich artist repeats a red rim and a pale side patch. The Morgan artist gives different caps and continues the leaves among the heads. Yet another four-tip silhouette occurs elsewhere in that book.',
    'morganold',
    ('13','MS 408 · f. 6r'),('an:100r','Morgan M.652 · f. 100r'),('an:67v','Same book · f. 67v'))

add('Roots','face','A face where the stem meets the root',
    'A forehead, eyes, nose and mouth sit against the stem on f. 101v. The root tapers sideways below the chin. Vienna puts a face under a basal fan of leaves and shows fruit and a dog. Pavia has a looping tail beneath the face. The comparison supports a deliberate face, but the Vienna mandrake scene cannot supply the name of the Voynich plant.',
    'pavia older',
    ('179','MS 408 · f. 101v · third row',(1480,1325,2228,2145)),
    ('vi:083','Vienna · Cod. Ser. n. 2644 · f. 40r',(191,201,969,1198)),
    ('pa:0066','Pavia Aldini 211 · f. [31]r',(335,58,1015,1695)))

add('Roots','coil','A thick root doubles back on itself',
    'The left plant on f. 43v has tight bends, fine hairs and one long tapering tip. Compare the bends below the plain blades in Venice and Wellcome. In MS 408 three-pointed fans attach at successive heights. The other plants carry a basal fan. Bistort remains a lead from the root alone.',
    'marciana otherbooks',
    ('86','MS 408 · f. 43v · left plant',(350,984,1310,3665)),
    ('ma:0909','Marciana · f. 426r'),('it:49','Wellcome MS.336 · f. 22v',(335,269,615,817)),
    ('ma:0910','Marciana · f. 426v · name',(232,76,834,379)))

add('Roots','chains','Swellings strung along cords',
    'Belluno and Morgan both show a form of Filipendula with small pale crowns, divided foliage and swellings beneath. Follow each thread. Their swellings mostly hang separately. On f. 65r several lie in series and a middle strand divides again. The narrow-leaved plant on the last page also has chains. No one feature identifies the plant.',
    'belluno',
    ('117','MS 408 · f. 65r'),('bl:029','Belluno · Add MS 41623 · f. 6r'),
    ('mo:043v','Morgan M.873 · f. 43v',(32,35,279,366)),('bl:222','Belluno · f. 102v'))

add('Roots','hand','A hand-shaped root can mislead',
    'Three coloured tips above paired leaves and five root projections recall the Pavia drawing labelled palma xpi. Pavia draws a thumb and four short fingers. MS 408 has long tapering roots with side spurs. The rounded leaf tiers match a different Pavia entry better. Even the name Palma Christi accompanies a very different star-leaved plant in Morgan M.873 f. 74r.',
    'pavia',
    ('74','MS 408 · f. 37v',(1170,202,2740,3680)),
    ('pa:0051','Pavia · f. [23]v',(300,72,1195,1655)),('pa:0024','Pavia · f. 10r',(258,71,1095,1766)))

add('Roots','vine','The shoots start in different places',
    'Arrow-shaped leaves, trailing branches and a thick root bending left make a compelling silhouette. In Vienna and Naples the hanging branches start at the root crown alongside upright shoots. Both pictures repeat that design, so count them together. The Voynich branches start high. The Carrara vine has tendrils and fruit opposite the leaves.',
    'carrara greek',
    ('174','MS 408 · f. 96v',(874,295,2800,3666)),
    ('gh:jac_331v','Vienna Dioscorides · f. 331v'),
    ('gh:nap_155r','Naples Dioscorides · 155 right'),
    ('ca:073','Egerton 2020 · f. 31v',(90,126,528,979)))

add('Roots','inside','The facing pages give a closer test',
    'On the bottom row of f. 99r look for the small green spray as well as the two hanging ones. The notched blades resemble f. 96v on the facing page. The stem continuing in waves beyond the bunches is closer to f. 17v, which has broader leaves and several root swellings. Two different drawings win depending on which part is compared.',
    'us carrara greek',
    ('175','MS 408 · f. 99r · bottom',(530,2270,2638,3598)),('174','f. 96v · leaves and bunches',(908,1115,2823,2970)),
    ('34','f. 17v · wavy end',(330,112,2645,1905)))

add('Roots','ink','A near repeat on the reverse',
    'The small group above the bent root on f. 99r resembles one between stalks on f. 99v. Compare the paired tall shafts, oval, crossed loop, hook, low pocket and second hook. The left group ends in a descending curl. The other starts with an extra oval. The high loops also differ. Only a shorter sequence turns up on f. 17v and on the unrelated f. 96r. No full label repeat was established on either proposed plant page.',
    'us',
    ('175','f. 99r · ink 175134001–7',(513,2345,1014,2683)),('176','f. 99v · ink 176017001–7',(2015,721,2533,1072)),
    ('34','f. 17v · line 2',(1252,636,1758,948)),('173','f. 96r · line 5',(1197,447,1697,778)))

add('Canisters','shelves','Two kinds of vessel in one pharmacy',
    'Look at the shelves. Above are swelling, narrow-necked vessels on low feet. Below are striped cylinders with projecting tops. MS 408 has both silhouettes and combines bands with much longer stems. The comparison makes a pharmacy context plausible. It does not explain the extra tiers or the plant rows. The Sloane image survives here as a small reproduction.',
    'pharmacy vessels',
    ('175','MS 408 · f. 99r · upper cylinders',(160,176,914,1615)),
    ('sl:5','Sloane 1977 · f. 49v · reproduction'),
    ('162','MS 408 · f. 89r · upper vessel',(5150,164,5908,1230)),
    ('161','MS 408 · f. 88r · middle vessel',(163,1165,988,2360)))

add('Canisters','entries','Can a vessel mark an entry?',
    'Rome uses small vessels above successive entries for oils. It also draws seven vessels beneath just one tree, where they catch drops. Compare f. 99r. Three cylinders sit beside sets of roots, while the fourth is beside a single long plant. A vessel could organise an entry without naming every plant on that line. I found no outside page with the full Voynich arrangement.',
    'pharmacy simples vessels',
    ('175','MS 408 · f. 99r'),('rom:368','Casanatense · f. 184r · oil entries'),
    ('rom:67','Casanatense · f. 33v · one tree'))

add('Canisters','inscriptions','Where the writing sits',
    'On f. 99r a short group occupies the top ellipse. Other groups lie across the red bodies. On f. 102v one continuous silhouette carries two separate inscriptions, one on the drum and one on the base, divided by a blue waist. On f. 101r a pale cylinder stands within a row of plants. Record each written area separately before testing whether it recurs in a nearby paragraph. One label per jar would lose evidence.',
    'vessels pharmacy',
    ('175','f. 99r · top ellipse',(175,177,767,891)),('175','f. 99r · body',(182,945,735,1669)),
    ('181','f. 102v · drum and foot',(188,407,772,1534)),('178','f. 101r · in the row',(3235,2680,4345,3589)))

add('Canisters','apparatus','Could the tiers be fitted parts?',
    'The alchemical drawing shows the same two units separated and fitted together above a furnace. Its dome and seam resemble the green vessel. MS 408 continues into a stem and spreading foot, with a root beside it. There is no comparable drawing of assembly or heat here. A seam alone is weak evidence for apparatus.',
    'vessels',
    ('164','MS 408 · f. 89v',(510,146,1530,1430)),('alc:085','Science History Institute · MS 2 · f. 41r',(149,436,1498,3091)))

add('Writing','stem','A stem can split a word',
    'In both books writing fits between upper branches and runs along both sides of the lower stem. In Florence the bottom line reads “in ma | rina” across the trunk. Higher up, compare “pa | titur dolor | em dentium”. A conspicuous physical gap can occur inside a word. The five facing lines on f. 2r deserve to be tested across the stem. The sixth sits on the left alone.',
    'florence',
    ('5','MS 408 · f. 2r'),('fl:0268','Florence BL 2 106 · image 268'))

add('Writing','join','Inspect the gap at reading size',
    'The branch cuts through the first word on the Florence line. The trunk interrupts the second. The lowest example gives another break, inside marina. With MS 408, preserve the gap and test for continuations among groups that recur on unobstructed lines. Horizontal alignment is evidence for a possible join. It cannot settle the boundaries by itself.',
    'florence',
    ('5','MS 408 · f. 2r · facing lines',(325,2220,2450,3035)),
    ('fl:0268','Florence · upper passage',(1170,1722,2470,1990)),
    ('fl:0268','Florence · bottom line',(1045,2960,2656,3230)))

add('Writing','margins','Marks beside blocks of instructions',
    'Cambridge crosses sit beside instructions introduced by Take and Stamp, with separate headings indented above them. Voynich stars also pick out passages in a crowded single block. I see no comparable hierarchy of indented headings here. A star could mark a step within a topic as easily as the start of a new subject.',
    'paired',
    ('183','MS 408 · f. 103r',(111,104,2400,1490)),('cu:36','Cambridge Add. 9309 · f. 17v',(66,821,1165,1644)))

add('Baths','arches','An arcade below the water',
    'Both artists place bathers in green water over a narrow strip of decoration and round-headed arches. MS 408 has seven small blue openings on the left and a stepped front. Morgan has tall bays across the full width. This makes a constructed pool a better reading of the lower edge. It gives no location or named treatment.',
    'restored baths',
    ('142','MS 408 · f. 78v',(810,1270,2775,2325)),('ga:003ra','Morgan G.74 · f. 3r',(29,294,380,575)))

add('Baths','above','An arcade above the water?',
    'The València arches rest on solid columns that reach down into the pool. Some of the wavy descents on f. 84r stop at raised hands or hang short. Compare the separate descents above heads on f. 75v. Water falling from above deserves testing alongside a roof supported by pillars.',
    'baths',
    ('153','MS 408 · f. 84r · top',(48,85,2450,929)),('ba:32r','València BH Ms. 838 · f. 32r',(96,391,952,1391)),
    ('136','MS 408 · f. 75v',(208,912,2482,2172)))

add('Baths','fountain','One figure in a footed basin',
    'Both show a figure, a ringed support and a channel above the rim. Fontana gives a central pipe, overhead spray and a pipe below the foot. The Voynich figure stands in blue, the channel turns to a side mouth, and the foot ends in lobes. Compare a fountain before assuming that every such silhouette represents a medicine jar.',
    'olderdiagrams',
    ('140','MS 408 · f. 77v',(460,1985,1087,2966)),('fo:050','Fontana · Munich Cod.icon. 242 · f. 23r',(1225,46,2338,2800)))

add('Baths','roundels','Linked pools or separate birth positions?',
    'Montpellier encloses single or paired figures in separate circles with a squared projection. A caption on the first page mentions a midwife. In the two Voynich examples a continuous line links groups of people. I count seven above and eight below in each. F. 81r varies the count. The connections make the two Voynich pages closer to each other than to the birth diagrams.',
    'h277',
    ('154','MS 408 · f. 84v',(1502,77,2750,2791)),('141','MS 408 · f. 78r',(1068,762,2445,3520)),
    ('hl:329','Montpellier H 277 · f. 162r'))

add('Zodiac','scales','The scales and thirty places',
    'This is the strongest diagram comparison. In the Vatican book thirty wedges surround the scales. Each pairs a picture and a caption for a degree. In MS 408 I count ten people inside and twenty outside, also around the scales. They carry stars. Writing follows the rings, with no spokes joining each person to an entry. Testing a sequence of degrees is justified. The picture alone cannot decide between degrees and days, set the order or show a pregnancy calculation.',
    'olderdiagrams older belluno',
    ('132','MS 408 · f. 72v · scales',(357,348,2950,3025)),
    ('ast:0022','Vatican Reg. lat. 1283 pt. A · f. 6v',(366,176,2705,2769)))

add('Zodiac','series','Follow the centres, then check the people',
    'The bull, twins, crustacean, lion, maiden, scales, scorpion and archer occupy corresponding positions in the sequence. MS 408 divides the bull between two circles of fifteen. The Vatican book uses one. Its outer scenes change subject from wedge to wedge. Look for the physician with a flask and the wolf around its scales. Their sequence does not reappear around the Voynich scales.',
    'olderdiagrams',
    ('130','MS 408 · ff. 71v–72r · two bulls',(329,288,4188,2461)),('ast:0012','Vatican · f. 1v · one bull',(323,529,2682,3042)),
    ('ast:0022','Vatican · f. 6v · physician',(1496,458,1895,1280)),
    ('ast:0022','Vatican · f. 6v · wolf',(448,1189,1279,1611)))

add('Zodiac','twins','Two clues stronger than a circle alone',
    'The twins face one another, a short tunic on the left and a long garment on the right. A crustacean follows. In MS 408 there are two animals facing opposite ways. Morgan has one with red stars on its body. The order and poses support the zodiac reading. They offer much less evidence for how to use the outer figures.',
    'us paired vatican',
    ('130','MS 408 · f. 72r · twins',(4757,1041,5519,1757)),('ge:2','Vatican Pal. lat. 291 · f. 109v',(43,15,381,405)),
    ('130','MS 408 · f. 72r · Cancer',(6585,932,7446,1777)),('mi:005v','Morgan M.355 · f. 5v',(164,257,319,453)))

add('Zodiac','calendar','What the numbers cannot settle',
    'The Wellcome wheel has month names and numbered compartments. No corresponding ruled calendar appears on the Voynich fish page. Two readers counted 19 outer people and 10 inner people there, plus two separate stars tied to the fish. Counting people and counting stars are different tests. A uniform thirty-place rule needs to explain this page too.',
    'older belluno',
    ('127','MS 408 · f. 70v · fish'),('we:0212','Wellcome MS.19 · f. 102v',(1070,282,3925,2950)))
