from pathlib import Path
lines=[s.lstrip() for s in Path('first.md').read_text().splitlines() if s.startswith('    ')]
assert len(lines)==113
lines.extend([
 'A Es sein seind zwo ader̄n an',
 'den slaffen an yetwederm tail dez',
 'hauptz do ist gút an laßen fúr',
 'vil gepresten dez hauptz der oren',
 'vnd fúr zú vil außguß der augen · ¶',
])
# Keep first.md fixed. Revisions after magnification and checking the catalogue.
changes={
 1:'In dem monat soltu alle tag',
 6:'[e]ßen so du nider Well[os]t geen die',
 7:'auß rosen oder bur[ne]tzsche bluͦ=',
 11:'ein[st]echt in dem leip vnd darūb',
 17:'oder Eppf[e] / daz Weret dir den',
 18:'[N]yeren / Du solt auch laßen auf',
 19:'[…] [d]awmen du solt auch sweiß=',
 23:'[l]atw[e]gen eßen ze nacht so du nidᷓ',
 24:'geest die gemacht sey vō Wegblútē',
 26:'man nennet die stra[u]chen · ¶',
 29:'núchterlingen eßen ein eßl[o]ffel',
 30:'vol hóniges do v́ber nacht Inn',
 36:'batonien dein haupt zwachen · ¶',
 42:'eßen vil spa[c]zier[e]n / Du solt auch',
 44:'vil sweißbaden mit vil bucken',
 49:'fleisch nach st[i]ren fleisch eßen',
 54:'tawsi[n]gbletter̄n Agrimonien vnd',
 56:'Wassertrunck tú[n] · [et cetera sign] · ¶',
 58:'In dem monat soltu núcht[er]lingen',
 63:'lac[t]ach soltu auch dick mit essich',
 64:'eßen ab salbeyen blú[e]d soltu trinckē',
 65:'zú dem nach[t]mal eßen · [loop] ¶ ·',
 66:'Wiltu Wissen Wenn[e] du laßen solt oder Wo du laßē solt So lise',
 67:'vnd verstee dise nachgeschriben materien vnd fabel gar eben',
 68:'Wo dir We sey in allem deinem leibe · So schaw[e] dise figur daz ist der ma[n]',
 71:'selben ader̄n vnd súch in hynach dem selben búchstaben vnd lise die',
 72:'fabel vnd Waz dir die sagt daz tuͦ · Wann du vindest generūg fúr alle',
 73:'gebresten der in zeit leßt · Aber sunderlich nym War der zeit dez mon[en]',
 76:'Artzt búcher vnd ist auch bewért [two groups of looped signs]',
 77:'[est] Aber seind zwo ader̄n oberhalb',
 78:'dem kn[o]dlein Inwendig an beden fúßen',
 84:'ist nach der geburt vnd von and[r]n',
 86:'vnd haupt We · [et cetera sign] · ¶ ·',
 87:'[c with raised hook] Ein ader ist auf der grossen',
 91:'vil gebresten dez antlút[z] vnd fúr',
 96:'mógten do laßen so sie ger̄n séhen',
 101:'er bey dreyen tagen hat zú seinn[e] ·',
 103:'tage die da heißen Caniculares',
 110:'den̄ gar Woll · So spricht Galie[n]',
}
for k,v in changes.items():lines[k]=v
notes={
0:'Separate red rubric. The first large red I belongs to the line below.',
1:'A short vertical follows monat. The end of tag has a long returning stroke.',
5:'Raised loop over latw[e]ge. Probably an electuary.',
6:'Left edge obscured. Compare the similar night instruction in February.',
7:'Plant word before the divided bluͦ=men uncertain. An identification with borage would be tentative.',
9:'Bar at the right. No secure ez or denne in this line as in March.',
11:'The verb may describe the effect of frost on the blood. Compare the word division and the obscured left margin.',
13:'Double f-like ascenders in the rubric.',
17:'Plant word and its ending unresolved.',
18:'Red stroke on the damaged initial. The sense of the preceding clause depends on this word.',
19:'Abrasion. Possibly a reference to the thumb, not secure.',
20:'Start lost at the left ruling.',
22:'Red stroke survives above the damaged start.',
23:'The last sign is a raised loop, here represented by a combining mark.',
24:'An overstroke is visible above the last group. The ingredient name is uncertain.',
26:'Final ailment name unclear. No modern diagnosis supplied.',
27:'Red rubric. Spelling Marcius possible, Martius also possible.',
31:'poley is a reading of the written plant name. Modern identification not established.',
32:'Du continues across columns into the next line.',
33:'More fully expressed conditional exception than in January.',
39:'Division indicated by paired strokes at right.',
40:'median occurs again on the verso in September.',
42:'Internal strokes of walking verb uncertain.',
44:'bucken may mean bending, the action is uncertain.',
49:'nach where modern German would expect noch. The second kind of meat is uncertain.',
54:'Overline near final letters. Lexical form uncertain.',
55:'Initial red stroke. Final plant name unresolved.',
56:'Black closing abbreviation followed by red mark.',
58:'Shortened or compressed form compared with January.',
63:'No closing mark. Continue at top of verso.',
64:'Last stroke over trincke. The syntax of the drink and meal instructions is uncertain.',
65:'The red July heading lies immediately below.',
66:'Final stroke of the second laßen rises over the preceding letters. Wenne and laßen checked against Zimmermann p. 10.',
67:'fabel also read in the catalogue. Do not silently substitute tabel.',
68:'Right margin rubbed. Last letter insecure.',
69:'Bar overlaps final strokes of adern. No separate expansion proposed.',
71:'súch in may have a pronominal object or a less clear word division.',
72:'Repeat of fabel. Bar above generūg.',
73:'Right edge faded. Possibly the moon as on 16r, but ending not secure here.',
74:'Faint right edge.',
76:'Black flourish groups, probably closing abbreviations.',
77:'Red index looks like est. Same outline links both inner ankles on 13v.',
81:'Word for the unnamed parts may indicate genitals. No specific condition identified.',
84:'Raised abbreviation uncertain in and[r]n.',
85:'Start partly obscured at the ruling.',
87:'Red key resembles the one at the great toes on 13v. Symbol not expanded.',
90:'The second noun resembles augen but its inner strokes are ambiguous.',
94:'The pronoun ez has no explicit noun here.',
97:'ire recht taken as an indirect reference. No written term for menstruation.',
98:'Paragraph immediately after the first red terminator of column b.',
101:'Endpoint of the three days is not spelt out.',
103:'Latin term followed on next line by a German gloss.',
105:'vohen an seems to mean begin.',
108:'Reading of the date formula left literal.',
110:'Red initial for the named authority. No claim about historical authorship.',
113:'Red A is an index, not part of Es. Repeated verb checked against Zimmermann p. 10.',
114:'Compare paired a-shaped red labels near the temples in the diagram.',
}
expand={'Wan̄':'Wan(n)','darūb':'daru(m)b','nidᷓ':'nid(er)','vō ':'vo(n) ','Wegblútē':'Wegblúte(n)','trinckē':'trincke(n)','laßē':'laße(n)','generūg':'generu(n)g','vñ':'vn(d)','den̄ ':'den(n) ','[et cetera sign]':'(et cetera)'}
# Second pass following the comparison with the independent reading.
for i,s in {
5:'Du solt auch alle nacht latwᷓge',
6:'[eß]en so du nider Wellest geen die',
7:'auß rosen oder bur[r]netzsche bluͦ=',
9:'[n]it laßen tú den[n] gar not Wan̄',
11:'[ein st]echt in den leip vnd darūb',
12:'so ist denn die léße nit gút ¶',
16:'[in] dem gestanden sey Agrimonien',
17:'oder Epp[f]e / daz Weret dir den',
18:'[Ryten?] / Du solt auch laßen auf',
19:'[…] dawmen du solt auch sweiß=',
20:'[ba]den / so die gelider switzen',
21:'trinc[k]e Wein mit Warmen',
22:'[wa]sser gemischet Du solt auch',
23:'[latw]rgen eßen ze nacht so du nidᷓ',
24:'geest die gemacht sey vō W[e]y[g]blú[t]ē',
26:'man nennet die s[n]awchen · ¶',
27:'· Mar[t]ius ·',
29:'núchterlingen eßen ein eßl[ó]ffel',
45:'Wanne sy dir die w[u]nden abenimpt',
46:'dein tr[u]nck sol sein ab salbeyen · ¶',
49:'fleisch nach stiren fleisch eßen',
50:'Wenne sie sein denne zemal gifftig',
55:'Yseren Du solt auch fruͦ einen',
56:'Wassertrunck · tún · [et cetera sign] · ¶',
58:'In dem monat soltu núchtᷓlingen',
59:'ein Wasser[s]trunck tún / daz dich',
61:'bring[e] · Du solt auch keinen medt',
63:'La[t]tach soltu auch dick mit essich',
66:'Wiltu Wissen Wenn[e] du laßen solt oder Wo dú laßē solt So lise',
73:'gebresten der in zeit leßt · Aber sunderlich nym War die zeit dez mo[nen]',
74:'alß ez hienach verschriben ist vnd Waz du vindest verschriben / do ha[b]',
75:'gúten gelauben an · Wann ez ist außgetzogen von allen maister̄n ·',
76:'Artzt búcher vnd ist auch bew[e]ret [et cetera sign] · [loop] [et cetera sign] · [loop]',
}.items():lines[i]=s
notes.update({
5:'Raised loop over latw and the join to ge. Compare [latw]rgen in February.',
9:'Bar at the right. Probably denn by comparison to March. No secure ez in this line.',
11:'ein stecht or ein flecht. Verb and spacing obscure.',
18:'Ryten suggested by the independent reader. The alternative [N]yeren also has difficulties. No diagnosis supplied.',
24:'An overstroke is visible above the last group. Wegblúte[n] also possible.',
26:'snawchen or strauchen. No modern diagnosis supplied.',
27:'Red rubric. Martius and Marcius both possible.',
45:'Neither a clear dot for i nor a secure mark for u. Winden also possible.',
54:'Overline near final letters. Possibly a name meaning thousand leaves.',
58:'Hook after t. Compare núchterlingen in January.',
67:'The other reader has tabel. Compare the similar loop and descender in fúr. Zimmermann p. 10 also has fabel.',
73:'Right edge faded. Compare der in line 5 and die in line 6. The lunar reading gains support from 16r.',
})
expand.update({'latwᷓge':'latw(er)ge','núchtᷓlingen':'núcht(er)lingen','blú[t]ē':'blú[t]e(n)'})
header='id shelfmark date origin language work topics folio location image bbox source english grammar layout caution'
passages=[header.split()]
rows=[['passage','line','diplomatic','expanded','note']]
def add(key,start,end,folio,place,box,topics,english,grammar,layout,caution):
 image='originals/'+folio+'.jpg'
 work='Aderlassregeln' if folio!='17r' and folio!='17v' else 'Monatsregimen'
 passages.append([key,'Heidelberg, Universitätsbibliothek, Cod. Pal. germ. 5','First quarter of the 15th century','Bavaria (?)','German (Bavarian written variety)',work,topics,folio,place,image,box,image,english,grammar,layout,caution])
 for i in range(start,end+1):
  d=lines[i]
  e=d
  for x,y in expand.items():e=e.replace(x,y)
  rows.append([key,str(i-start+1),d,e,notes.get(i,'')])
add('guide',66,76,'13v','Single block above figure, lines 1–11','226,242,1245,771','other|astrology',
'If you want to know when or where to let blood, read and understand carefully the following matters and account. Wherever in your body you hurt, look at this figure, the man depicted with the veins. Look at that spot on the image and note the letter for the vein. Look it up below under that same letter, read the account and do as it says. For you will find relief for all ailments [for one] who lets blood in time. Pay particular attention to the time of the [Moon?] as prescribed below. Have faith in what is written there. It has been taken from the books of the master physicians and has also been tried [closing marks].',
'Wiltu opens a condition. So introduces directives. Two instances of dir We sey locate the pain. Imperatives shift from viewing to taking note and reading.',
'Large red W, red strokes on capitals and a full-width text block above a human figure with red lettered pointers.',
'The right edge is worn. The Moon reading in line 8 is tentative. The image key is explicit even if the meaning of fabel is debated.')
add('temples',113,117,'14r','Column a, first entry, lines 1–5','179,315,706,553','other',
'A. There are [repeated verb] two veins at the temples on either side of the head. It is good to let blood there for many ailments of the head and ears and for too much discharge from the eyes.',
'Es sein seind contains a duplicated finite verb. The repeated fúr introduces indications.',
'Red A before the black opening word. Red paragraph mark at right.',
'Short cross-check selected after reading the guide and catalogue. Describes historical claims.')
add('ankles',77,86,'15v','Column a, second red key, through the next red terminator','274,631,749,1080','reproduction|other',
'[Key] Again there are two veins above the ankle on the inside of both feet. Bleeding there is said to be good for men and women, for the womb or the unnamed parts, for gravel and stone, and when a woman has given birth and has not been well cleansed after the birth, and [for other persistent ailments?] or for back and head pain, etc.',
'The datives mannen vnd frawen name recipients. fúr introduces several indications. A new clause beginning do ein frawe narrows one indication to after birth.',
'Red est-shaped key at left. The first ten lines of the contiguous pair.',
'The wording after geburt is difficult. Cleansing does not identify a specific pathology. The key is left uninterpreted.')
add('toes',87,97,'15v','Column a, third red key, through the next red terminator','275,1067,743,1539','reproduction|other',
'[Key] A vein is on the great toe on both feet. It is said to be good to bleed there for dim eyes and [flying eyes?], many other ailments of the face and all ailments of the legs, heels and calves. When women are unwell because it takes too long and does not come at the right time, they could have blood let there if they wished to see their due come to them.',
'The general list with fúr becomes a conditional clause with so. mógten makes the last action conditional. The delayed event remains a pronoun, ez.',
'Red key like a c with a raised hook. Eleven lines directly following the ankle entry.',
'An overdue menstrual period is likely, not named. Pregnancy is not stated. Translation of fliegende augen is literal and uncertain.')
add('moon',98,112,'16r','Column b, first complete paragraph, lines 2–16','709,364,1216,1033','astrology|other',
'Take note of the time. When the Moon is new, around four or five days, do not let blood. Nor when it has about three days [left?]. Pay particular attention to the days called Caniculares, that is, the dog days. They begin eight days before St Margaret’s day and end on the eighth day [of] St Lawrence’s day. Between these times no one should let blood unless there is very great need. Thus says Master [Galen], it is always time to let blood when a person needs it.',
'So der mon newe ist sets a temporal condition. So soltu nit laßen gives the negative command. Ez bedórff … denn introduces an exception.',
'Starts after a red terminator. Red strokes on internal initials and a red terminator after the maxim.',
'The other lunar endpoint and exact feast-day count are unclear. Attribution belongs to the scribe’s text. No reproductive event appears in the rule.')
add('january',0,12,'17r','Column a, January heading and 12 text lines','171,295,671,865','herbal|pharmacy|other',
'January. In this month, every day before eating, drink a draught of wine in which ginger root has lain overnight. Every night when going to bed, take an electuary made of roses or [burrnetzsche?] flowers. Do not have blood let unless absolutely necessary, since the frost then [drives?] the blood firmly into the body and therefore bloodletting is no good then.',
'The time phrase comes first, then soltu and infinitives. in dem and die introduce descriptions of the two preparations. Wan(n) and daru(m)b mark a reason and a consequence.',
'The month name in red stands over a large red I. Text ends with a red paragraph mark.',
'Plant name and the verb describing frost uncertain. The exception is less explicit than the one in March.')
add('february',13,26,'17r','Column a, February heading and 13 text lines','147,853,683,1458','herbal|pharmacy|bathing|other',
'February. In this month, every day before eating drink wine in which agrimony or [Eppfe?] has stood. This wards off [unclear] for you. Also have blood let at [the thumb?]. Also take a sweat bath. When the limbs perspire, drink wine mixed with warm water. At night, when going to bed, take an electuary made of [unclear blossoms]. It helps you against the discharge called [snawchen or strauchen?].',
'Du solt auch restarts the instruction several times. The temporal so clauses place actions during sweating and at bedtime. die and daz introduce descriptions.',
'Red heading and long initial I. The left edge of several lines is missing or rubbed. Red closing mark.',
'Most damaged block. Reading of the body part, the ingredients other than agrimony and the ailment are tentative.')
add('march_a',27,32,'17r','Column a, March heading and last 5 lines','185,1452,675,1766','herbal|bathing|pharmacy',
'March. In this month, every day before eating, eat a spoonful of honey in which poley [pennyroyal?] has lain overnight. Also take a sweat bath with agrimony. You …',
'An embedded clause with do and Inn places the ingredient in the honey. A final Du awaits its verb across the column break.',
'Red heading and long I near the foot of the left column. No closing mark.',
'Continues directly in march_b. The Latin month spelling and modern plant name are tentative.')
add('march_b',33,36,'17r','Column b, top 4 lines before April','719,330,1183,516','herbal|pharmacy|other',
'… should also have no blood let unless absolutely necessary. Drink [a preparation] of rue and wash your head with lovage and betony.',
'The word solt completes Du in the preceding column. ez tú denne gar not gives an exception. ab introduces a drink ingredient, mit introduces materials for washing.',
'No opening rubric or large initial. A red closing mark precedes April.',
'Common names for the ingredients are approximate. No fixed modern species or preparation implied.')
add('april',37,46,'17r','Column b, April heading and 9 text lines','668,503,1204,959','herbal|bathing|other',
'April. In this month reduce the blood between skin and flesh by cupping. Have blood let at the median [vein]. After the meal or eating, walk about a great deal. Also eat lamb. Take frequent sweat baths with much [bending?], for [it] takes away your [winds or wounds?]. Your drink should be of sage.',
'After the opening the phrase An der median occupies first position before soltu. The subject changes to dein trunck in the last clause.',
'Red heading, large red I and red closing mark. The verb myn=ren breaks across two lines.',
'Meaning of bucken and referent of sy uncertain. The vein is supplied in English.')
add('may',47,56,'17r','Column b, May heading and 9 text lines','674,939,1201,1395','herbal|bathing|other',
'May. In this month eat no head meat nor [bull meat?], because they are then very poisonous. Also have blood let for the head then. Also bathe in water, especially with wormwood, [tawsingblettern?], agrimony and [Yseren?]. Also take a draught of water early, etc.',
'The negative kein extends to the next item with nach. Wenne introduces a reason. The mit phrases specify the bathing mixture.',
'Red heading, large red I, abbreviated ending and red closing mark.',
'Names of the second meat and two bath ingredients unresolved. Head may refer to a target or to a named vein.')
add('june_r',57,63,'17r','Column b, June heading and last 6 lines','670,1381,1204,1745','herbal|other',
'June. In this month take a drink of water before eating so that the heat does not bring you into sickness. Do not drink mead or other sweet things. Also frequently [eat] lettuce with vinegar …',
'daz introduces the intended effect. The object of the last instruction precedes soltu, while the infinitive lies over the page.',
'Final red rubric and large red I. The sentence continues on the verso.',
'The reading of the food name and its identification as lettuce are tentative. See june_v.')
add('june_v',64,65,'17v','Column a, top 2 lines before July','285,293,757,396','herbal|other',
'… eat [it]. Of sage blossom you should drink [unclear], at the evening meal eat [unclear].',
'Initial eßen completes the previous page. The relation between trincken and the second eßen is uncertain.',
'Two lines, then a black loop and red paragraph mark. July begins below.',
'The worn text and unclear syntax preclude a secure translation of the last instruction.')
assert len(rows)-1==len(lines)
for dest,data in [('passages.tsv',passages),('lines.tsv',rows)]:
 with open(dest,'w') as f:
  for row in data:
   assert len(row)==len(data[0]) and all('\t' not in s and '\n' not in s for s in row)
   print(*row,file=f,sep='\t')
