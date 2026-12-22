H='id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split()
S='analysis/manuscript-shelf/pages/'; L=S+'ljs236/p-%03d.jpg (view %d, box %s)'; P=S+'cpp_10a_131/p-%03d.jpg (view %d, box %s)'; M=S+'cpp_10a_159/p-%03d.jpg (view %d, box %s)'; F=S+'ljs220/p-%03d.jpg (view %d, box %s)'
G='analysis/figures/fertility/comparison/originals/green.pdf#page=%d (printed p. %d, section %s)'
f3r='The passage says nothing about f. 3r. Vervain for f. 3r stays a premise: this review rates that name only Still plausible, at rank 87 in its feature comparison.'
def l(v,b): return L%(v-1,v,b)
def p(v,b): return P%(v-1,v,b)
def m(v,b): return M%(v-1,v,b)
def f(v,b): return F%(v-1,v,b)
R=[]
def a(*x): assert len(x)==13,(x[0],len(x)); R.append(x)
a('V216','Supported','All three pages state measures whose stated result is that the woman does not conceive. The rival, aid to conception, uses the opposite statement and starts only in the following sections.','high',
'A heading or closing clause with a negated verb of conceiving. An aid to conception would say that she conceives.',
'I opened all three pages. View 89 has "Si mulier non vult concipere ... et non concipiet", then bone from a stag heart and mule parts. View 90 has jet carried, the grains in the afterbirth, as many as the years she wants to be sterile, then poplar leaves drunk after menstruation, a root tied on, and a root drunk after the purging. Bodley 130 has the red-letter heading "Ut mulier non concipiat" and four mule or hinny remedies. The recorded readings agree.',
'Later on the same view 90 the next section narrows and warms the womb so that conception can happen. Both aims stand on one page, so the section as a whole is not about preventing conception.',
'A reading of the verbs that removes the negation. The words are clear, so this is unlikely.',
'The full text of the crossed-out block with its plants named, compared with other copies.',
'These are measures to prevent conception. I found no signs of not conceiving on the three pages.',
'The record left out that the writer of LJS 236 calls the afterbirth remedy "mirum et a veritate suspectum", strange and of doubtful truth, and that the grains are catapucia (caper spurge) or barley. Three long strokes cancel the whole block on views 89-90.',
're-observation',' ; '.join([l(89,'152,1000,911,1345'),l(90,'815,335,1590,1010'),'analysis/shelf-study/details/bodl130-161-1.jpg (Bodley 130 view 161, below the animal)']))
a('V217','Supported','The conception clause stands inside a list of uses of one plant water, between a lung and stomach entry and an entry on freckles. That is a real case of a fertility clause in a book that is not about fertility.','high',
'Neighbouring entries with unrelated complaints and no heading for conception. A fertility book would keep the subject across entries.',
'I opened f. 27r and f. 28v. Before the clause: lung or stomach blocked. In it: pain of the spleen, then "alas donas que desiran haver enfants, la dicha ayga fa concebre". After it: freckles, phlegm, red spots of the face. On f. 28v honeysuckle water helps women with a blocked womb who cannot have their "flors". Conception is not mentioned in that entry.',
'One book shows that the inference can fail. It does not show how often it fails, and it says nothing about what MS 408 is.',
'A heading or note that gives the whole volume a reproductive purpose. The catalogue lists none.',
'How often reproductive entries occur in books known to be about women and in general collections of the same size.',
'In Wellcome MS.418 a fertility clause is one of many uses of lemon balm water in a general collection. The purpose of MS 408 needs its text.',
'The entry opens "contra dolor de ratella", against pain of the spleen. The record read the second word as "gita".',
're-observation','analysis/medieval-reference/cases/occitan/originals/0057.jpg (Wellcome MS.418 f. 27r, box 465,2040,3550,3700) ; analysis/medieval-reference/cases/occitan/originals/28v.jpg (f. 28v, lines 9-14) ; analysis/medieval-reference/cases/occitan/originals/alt.html (catalogue, items 5-6)')
a('V218','Supported','Every cited passage opened by the two passage workers or by me brings the flow on with a plain verb or heading. The rival, stopping the flow, would need retinet, restringit or stagnare.','high',
'Verbs such as provocat, deducit, educit or "fare vegnire" with the menses as object, across several books and plants.',
'Both workers read Trotula 213, Macer 9 and 26, LJS 236 view 86, cpp 10a 131 view 33 and LJS 220 view 257 the same way. I opened the ones neither had displayed in full: Macer 10, 17, 21 and 23 have "menstrua purgat" or "solvit" (view 21 "tardantia menstrua purgat", delayed menses), Macer 85 and LJS 236 view 464 have headings for provoking them. Macer 29 adds nepita. I also read "Fare vegnire" on cpp 10a 131 view 34.',
'The books are not all independent: LJS 220 follows LJS 236 closely. Leechbook III was read only in a web edition with translation.',
'Passages in which the same verbs plainly mean checking the flow.',
'The manuscript image of Leechbook III f. 119r.',
'The aim is so common that it does not help to tell plants or books apart: 44 % of the plants in Macer bring on menstruation.',
'Move cpp 10a 131 view 34, chapter 77, to this claim: it reads "Fare vegnire", make come, not "Far retenire". The recorded conflict that mugwort also holds back the flow is a misreading. Sage is the real case of both directions.',
're-observation',' ; '.join([G%(171,152,'213'),m(9,'100,180,850,785'),m(10,'300,180,1120,1230'),m(17,'60,380,860,670'),m(21,'60,260,900,1120'),m(23,'60,1040,860,1280'),m(26,'368,1090,1040,1440'),m(85,'60,1100,620,1480'),l(86,'830,570,1560,1200'),l(464,'431,198,1542,851'),p(34,'440,980,1340,1180'),f(257,'top half')]))
a('V219','Supported','At least six cited passages say in plain words that a plant or plant remedy holds back or stops the menses. The rival, bringing on the flow, has its own verbs and headings, sometimes on the same page.','high',
'Verbs such as sistit, restringit, retinet, constringenda or stagnare with the menses as object, and a plant in the remedy.',
'Both workers agree on Trotula 216, Macer 33 and 66, LJS 236 views 87-88, cpp 10a 131 view 34 chapter 78 and view 164, and LJS 220 view 267. I checked LJS 236 view 88, cpp views 34 and 164, LJS 220 views 264 and 267, Trotula 216 and the Florence page. Florence f. 112r is headed "ad profluvium mulieris" and does not use the word menses.',
'Two of the cited passages do not carry it. Chapter 77 on cpp 10a 131 view 34 says the reverse, and LJS 220 view 264 says only "to restrain" after a section on urine.',
'A better reading that turns the verbs around. The headings make that unlikely.',
'A plant list by direction, redone after the corrected readings.',
'Most of these passages are about flow beyond measure, not ordinary menstruation. Several of the remedies are minerals or animal matter (cinnabar, coral, amber, dung).',
'Remove cpp 10a 131 view 34 chapter 77 and LJS 220 view 264 from the evidence. Read amber (carabe) on cpp view 164 and "de la moyenne", middle bark, for camomile on LJS 220 view 267. Count LJS 236 and LJS 220 as one tradition.',
're-observation',' ; '.join([G%(171,152,'216'),m(33,'105,734,825,1010'),m(66,'370,545,1050,710'),l(88,'840,340,1560,1100'),p(34,'420,1119,1332,1395'),p(164,'398,961,1275,1127'),f(264,'407,209,1397,620'),f(267,'63,374,1010,973'),'analysis/recipe-parallels/women/originals/florence/228.jpg (Plut.73.16 f. 112r, first text block)']))
a('V220','Supported','Both pages give the rule in full: one grain one day, two grains two days, three grains three days, and so on. The rival grants the rule and only denies a link with MS 408, which the claim does not assert.','high',
'A sequence of one, two and three grains with the same number of days, and an instruction to continue it.',
'I read both pages. LJS 236: "unum granum coriandri si biberit femina una die retinet, si duo duobus, si tria tribus et sic ultra". cpp 10a 131, chapter 78: one grain frees her for that day, ii for ii days, iii for iii days, "e cosi vae per raxone ... multiplicando". Both passage workers read the same.',
'The two books may go back to one authority, since LJS 236 marks the rule "dy", probably Dioscorides. They are two copies of a rule, perhaps not two independent witnesses.',
'Nothing likely. The numbers are written out.',
'The passage in Dioscorides or his Latin tradition from which the rule comes.',
'The sources give the rule. Nothing ties it to the counts of strokes in MS 408, where the reserved test of the project failed.',
'There is a third witness in the shelf books: LJS 220 view 267 gives the same rule in French. It shares its source with LJS 236.',
're-observation',' ; '.join([l(88,'840,370,1560,460'),p(34,'420,1260,1332,1395'),f(267,'63,580,1010,690')]))
a('V221','Supported','All four passages set water for the woman with fever against wine for the woman without fever, and all four stand among childbirth remedies.','high',
'In each passage both conditions and both liquids, in a remedy for birth or its after-effects.',
'I read all four. LJS 236 view 95: fig juice or powdered dittany with water for the feverish and wine for the others, to expel a dead fetus. View 96: eggs cooked in water or wine for pain after birth. cpp view 169: betony boiled in water or white wine for a quick birth. View 170: eggs cooked in water or wine for pain after birth.',
'The rival, a general medical rule that fevers get water and not wine, explains the same passages and is probably the reason behind them. So the contrast is no mark of childbirth.',
'Reading one of the four as a remedy for something else.',
'A count of the same water and wine rule in remedies outside childbirth.',
'Two passages concern the birth itself and two concern pain after it. In the last two the liquid is for cooking eggs for a plaster, not for drinking.',
'These are not four independent witnesses. LJS 236 view 96 and cpp view 170 are the same recipe: eggs, fat and mugwort juice as a plaster.',
're-observation',' ; '.join([l(95,'161,677,915,847'),l(96,'830,735,1570,1050'),p(169,'49,733,920,883'),p(170,'420,255,1245,572')]))
a('V222','Supported','The three plant entries each say that the herb makes a pregnant woman miscarry or drives out the child. The lines on the menses are separate lines, so the rival use does not replace this one.','medium',
'The word pregnant with a verb of miscarrying, separate from any line on the menses.',
'I read views 29, 30 and 36. Nepita: "Si bibit hanc pregnans aut tritam subdit abortit". Pennyroyal: "Sepius hanc pregnans herbam si sumit abortit", then a new line on the menses. Savory: "Hanc herbam caveat mulier ... pregnans", then that applied below it drives out the child.',
'Only savory has a word of warning, caveat. The other two are plain statements of what happens, and a reader could use them either way.',
'A gloss or a parallel text that recommends nepita or pennyroyal for this effect in the same poem.',
'A comparison of the last savory line with a printed Macer. The contrast between chewing and applying is not fully clear on this page.',
'Macer states that nepita and pennyroyal make a pregnant woman miscarry, and openly warns pregnant women against savory.',
'The word "warns" fits the savory entry only. For nepita and pennyroyal write "states".',
're-observation',' ; '.join([m(29,'140,970,1000,1430'),m(30,'375,505,1080,1140'),m(36,'355,795,1060,1460')]))
a('V223','Supported','Section 96 says that vervain drunk with wine, water or vinegar does the same as the savory of section 95, which brings out the fetus alive or dead. The run of sections 91-99 is on difficult birth.','high',
'Vervain in a childbirth section with a verb of the child coming out. As an eye remedy it would stand under a heading on eyes.',
'I opened the printed page, Latin and English. [91] "Mulieri difficile parturienti", [94] dead child, [95] savory tied on the belly, "exibit fetus sive vivus sive mortuus", [96] "Idem facit verbena potata cum vino vel aqua vel aceto". The project record agrees.',
'Section 96 does not name the effect itself. It takes it from "Idem facit". The eye remedy in section 208 of the same compendium is just as real.',
'A manuscript witness in which section 96 follows a different section. The edition notes no such change.',
'The same sentence on a photographed Trotula manuscript.',
'The Trotula edition gives this use of vervain. '+f3r,
'-','re-observation',G%(119,100,'91-99'))
a('V224','Supported','The page says that ground vervain given to drink with cold water expels the fetus at once. Which of the two aims was meant is not part of the claim, and the heading before it favours help in a difficult birth.','high',
'The plant name, a cold drink and a verb of expelling the fetus.',
'I read views 94 and 95: "Item verbenam trita da bibere cum frigida statim eicit fetum. gilb." The item before it, on another herb, has "cum aqua frigida statim sine dolore fetum eicit", which supplies the water. The heading on view 94 is "Contra difficilem partum et de aborsu".',
'The heading names miscarriage or abortion as well as difficult birth, so the rival purpose is not excluded.',
'Another reading of the plant name. The letters are clear.',
'The passage in the authority cited as "gilb", probably Gilbertus.',
'In a section on difficult birth, LJS 236 gives vervain in cold water to expel the fetus. '+f3r,
'The verb is "eicit", expels, not "eiciet", will expel. The mark after it is probably the name of an authority, Gilbertus.',
're-observation',' ; '.join([l(94,'810,560,1555,1330'),l(95,'150,340,890,474')]))
a('V225','Supported','Section 208 lists six plants for eye pain and vervain is the fifth. A menstrual or childbirth use would stand under another heading.','high',
'A heading on eyes, six plant names and vervain in fifth place.',
'I opened the printed page. "Ad dolorem oculorum, accipe malvam, herbam violarum, summitates rubi, rosas siccas, verbenam, siler montanum", then a plaster of the same herbs with white of egg.',
'The same compendium uses vervain for menses, birth, testicles and hair, so this use does not mark the plant as an eye herb.',
'Manuscripts with another order of the plants. The edition notes none for this place.',
'A full reading of Pal. lat. 1304 f. 48r, where only part of the name is legible.',
'The Trotula edition gives this use of vervain. '+f3r,
'-','re-observation',G%(169,150,'208'))
a('V226','Supported','Section 213 is a remedy "ad menstrua provocanda" that begins with vervain and rue, cooked with bacon and eaten.','high',
'A verb of provoking the menses, the two plants first, and cooking with bacon or lard.',
'I opened the printed page. "Ad menstrua provocanda, accipe verbenam, rutam, et pista fortiter, et coque cum lardo, et da pacienti ad comedendum." Then root of willow and of madder, juice with wine. Both passage workers read the same.',
'Vervain next to rue also opens an eye remedy elsewhere (recorded for Heidelberg Cpg 644, not opened by me), so the pair alone does not give the purpose.',
'A manuscript with constringenda in place of provocanda. The edition notes none.',
'The verb on a photographed Trotula manuscript.',
'The Trotula edition gives this use, with the herb and not the root of vervain named. '+f3r,
'-','re-observation',G%(171,152,'213'))
a('V227','Supported','Section 223 is a hot application for swollen testicles and vervain is the third of its seven plants, with henbane and mugwort after it.','high',
'A heading on swollen testicles, vervain third, and the two other names in the list.',
'I opened the printed page. "Ad testiculos inflatos fomentum, accipe malvam, absinthium, verbenam, bismalvam, cassillaginem, arthimesiam, caules", cooked in wine, then a plaster with honey.',
'Henbane rests on the translation by the editor of cassillago. The next section uses mugwort on swellings in general, so a general use against swelling fits too.',
'A good reason to translate cassillago as another plant.',
'The same list on a photographed Trotula manuscript.',
'The Trotula edition gives this outward remedy for swelling. It says nothing of preventing conception. '+f3r,
'The dossier notes "no nightshade in the list". That holds for the name nightshade only. Henbane belongs to the same family.',
're-observation',G%(175,156,'223'))
a('V228','Supported','Section 268, to make hair thick, names root of vervain and root of willow next to each other.','high',
'A heading on hair and the word root attached to vervain.',
'I opened the printed page. "Ut capilli fiant spissi. Accipe agrimoniam et corticem ulmi, radicem verbene, radicem salicis, abrotanum", then burnt linseed and reed root, cooked in goat milk or water. A search of the whole edition finds vervain in five remedies, and only this one names its root.',
'Large roots are drawn on many plant pages, so a named root here is no evidence for the plant on f. 3r.',
'A manuscript that has the herb in place of the root. The edition notes none.',
'Herbal pictures that show which part of vervain medieval painters stressed.',
'The Trotula edition names vervain root in a hair wash of seven ingredients. '+f3r,
'-','re-observation',G%(193,174,'268'))
open('judges/b-11.tsv','w').write('\n'.join('\t'.join(r) for r in [H]+R)+'\n')
