import csv
S='analysis/claim-review/sources/'
CA=S+'names-a02/loperasalernita00camugoog.pdf'
F=S+'fischer-1929/djvu.txt'
A=S+'names-a02/alphitaamedicob00mowagoog.pdf'
AT=S+'names-a02/alphitaamedicob00mowagoog_djvu.txt'
L=S+'names-a02/hin-wel-all-00000417-001_djvu.txt'
D=S+'diefenbach/b21904406.txt'
W='analysis/north-italy/herbals/derived/wagner.txt'
M='analysis/north-italy/us/originals/m873/m873.'
V='analysis/north-italy/herbals/originals/marciana/'
R='analysis/herbal-index/inputs/rome/pages/'
X='analysis/herbal-index/inputs/well626/pages/'
B='analysis/garda-languages/books/originals/'
P='analysis/reproductive-tests/01-plants/originals/'
r=[]
def a(*c):
    assert len(c)==7
    r.append([c[0],'Ruled out']+list(c[1:]))
a('N017','yes',
"The claim may only describe the project's own table plants.tsv, and there it is true. One of the two counter-witnesses is also weak. Most names on Clm 5905 f. 214r (Gamandrea, Gamandreos, Camandreos) are forms of Camedreos, which the claim exempts. Its drawing, with round scalloped leaves and blue flowers in clusters at every joint, looks more like ground ivy, as Fischer himself allows.",
"The attack narrows the case but does not save 'only', which the claim does not limit to the table. Wagner lists Camepitheos in Clm 28531 f. 21v as Veronica chamaedrys, on a separate line from Camedreos (Teucrium chamaedrys). That is a label on a pictured plant, though I could not see the picture. Fischer 1929 independently lists camepitheus and infima pinus from glosses for the germander speedwell group, and gratiana and erenbris for the common speedwell group. The two labels in the claim are read correctly: Marciana f. 36r is a good speedwell, and Morgan f. 37v reads De ronica over a flowerless creeping plant with round leaves.",
f"{W}:9855-9856 ; {F}:7239,16653-16662 ; {P}214.jpg box 100,300,2000,1800 and labels at lower left and right (f. 214r) ; {S}auslasser-fischer/fischer1925.txt:1038-1048 ; {V}0117.jpg (f. 36r) ; {M}037v.jpg (lower) ; analysis/herbal-index/plants.tsv:817,866,1212,1900",
'Ruled out',
"In the project's table only two labels besides Camedreos carry a Veronica identification, but Wagner also gives Camepitheos in Clm 28531 as Veronica chamaedrys, so they are not the only such labels in the sources held here.")
a('N038','yes',
"Teasel is the normal meaning: Morgan, Rome, Wellcome 626, Wagner, the Gart, Alphita and Lyte all have it. Only one picture differs, and no modern author has identified it. The Simon of Genoa evidence is a quotation in a footnote to Alphita, not a page of Simon. The Belluno heading could have been put on the wrong drawing.",
"The attack fails. In Belluno the red heading, the opening words of the text, the name list and the drawing agree. The text begins Virga pastoris, then speaks of corigiola. The list has poligonia, centum nodia, corigiola and geniculata and ends 'est virga pastoris'. A note says the herb spreads over the ground. The plant has jointed zigzag stems with small leaves and no spiny head, so a misplaced heading does not explain it. The Alphita page image does quote Simon as equating virga pastoris with centinodia and poligonia. New: Camus no. 497 has a Latin text with branches spread over the ground and a fine white flower, while the French text describes a teasel. Camus says the two texts disagree and may not treat the same plant.",
f"{B}belluno-191.jpg box 0,60,756,1000 (f. 87r) ; {A} (PDF p. 88, printed p. 73, note 11) ; {CA} (PDF p. 139, printed p. 129, no. 497 and note 1) ; {R}r-557.jpg (left column lines 1-15) ; {M}089v.jpg ; {X}510.jpg (f. 253r) ; {W}:10243 ; {F}:5429-5431,15265-15268 ; {L}:89509",
'Ruled out',
"Virga pastoris usually means a teasel, but the Belluno herbal and Simon of Genoa, as quoted in the Alphita edition, use the bare name for knotgrass, so the name alone does not fix the plant.")
a('N043','yes',
"Clm 28531 and Vienna 2277 are related books and count as one witness. Wagner admits that the berries and small leaves are lost in the Munich drawing and calls the plant R. hypoglossum in one place and R. aculeatus in another. The Rome drawing also has no berries. Against them stand Morgan, Belluno and Munich 5905. Circa instans says outright that Sigillum sancte Marie and Sigillum Salomonis are the same herb, with white flowers and a white knotted root.",
"The attack fails on the Rome text, which needs no picture. Under the bare heading it gives the names lingua pagana, daphne alexandrina and ypogloson, small leaves in the middle of the leaves, blood-red seed the size of a chickpea, and a root like bruscus. That is a Ruscus. The entry before it, Sigillum Salomonis, is a different plant with hanging red berries and a thick knotted rootstock. The Vienna picture does show small leaves lying on the larger ones. A third sense turned up: Lyte 1578 says some apothecaries call black bryony Sigillum beatae Mariae (OCR only), and the Alphita editor quotes the same use from Gerarde.",
f"{R}r-479.jpg box 120,1110,1000,1430 ; {R}r-478.jpg ; analysis/herbal-index/inputs/wagner/pages/p177.jpg (figs. 4.3 and 4.4) ; {W}:7127-7155,10186 ; {CA} (PDF p. 127, printed p. 117, no. 440) ; {B}belluno-102.jpg (right) ; {M}086r.jpg (middle) ; {P}110.jpg ; {L}:65905-65915 ; {AT}:13949-13954",
'Ruled out',
"Sigillum sancte Marie is Solomon's seal in Morgan, Belluno, Munich 5905 and Circa instans, but a Ruscus in Rome 459 and in the related pair Clm 28531 and Vienna 2277.")
a('N046','yes',
"The politricum half is strong: Morgan, Marciana, Wagner, Fischer and both miniatures described by Camus show maidenhair spleenwort. Only Garcia Gonzalez differs, and he gives no picture. For adiantos, several counter-pictures are crude and none is a clear Adiantum, so 'not Adiantum' is hardly contradicted by a Latin adiantos picture. The Greek adianton pictures are spleenwort, and Morgan writes 'Adiantos id est politricos'.",
"The attack saves politricum only. Wellcome 626 f. 23r says that others call adiantos politricos, but that the herb called pollitricum is another herb. It gives adiantos leaves like coriander, which spleenwort does not have. Marciana f. 261r and f. 262r draw the two as different ferns, the second small with lobed leaflets like wall rue. Fischer also names the Adiantos of the Herbier as wall rue, Asplenium ruta-muraria. Morgan f. 10r is a finely forked plant and not a rough f. 73r, where the same book draws spleenwort correctly.",
f"{X}050.jpg box 480,40,830,1000 (f. 23r, right column lines 1-10) ; {V}0571.jpg ; {V}0573.jpg ; {V}0575.jpg ; {M}010r.jpg box 30,270,401,560 ; {M}073r.jpg (upper left) ; {B}belluno-068.jpg ; analysis/north-italy/herbals/originals/firenze/0139.jpg ; analysis/medieval-plant-calibration/monkshood/originals/jac_41v.jpg ; {S}names-a02/loperasalernita00camugoog_djvu.txt:5802-5805,5832 ; {F}:5972,6549,6970,11403-11405 ; {W}:10121",
'Ruled out',
"Politricum is maidenhair spleenwort in nearly every labelled picture held here, but adiantos is a different plant in Marciana and in the text of Wellcome 626, and its pictures do not agree on one species.")
a('N051','yes',
"Cowslip is the main dictionary meaning. The Gart, the glosses in Fischer and Diefenbach, the English gloss couslop and Lyte 1578 all have it, and Fischer calls the plant of the Herbier a Primula. The daisy in Rome and in Wagner belongs to the qualified name 'minor', not to the bare name. The French text in Wellcome 626 is the Circa instans text that Camus prints, so those two are one source.",
"The attack does not save the claim, because Circa instans uses the bare name for something else: herba paralisis has leaves like rue and grows like a tree. No growth stage or rough drawing turns a cowslip into that. Wellcome 626, Morgan f. 53r and Marciana f. 142r draw such a branched plant with small leaves. The Rome page is a second line of evidence. Its heading is the bare name, its text says there are two kinds, and its picture is plainly a daisy, with pink-edged white rays on leafless stalks. Its major kind, with rough leaves and hanging yellow flowers, does fit cowslip.",
f"{S}names-a02/loperasalernita00camugoog_djvu.txt:3917-3924,5856-5862 ; {X}256.jpg box 440,780,820,1040 (f. 126r, right) ; {M}053r.jpg (left plant) ; {V}0329.jpg (f. 142r) ; {R}r-251.jpg (picture and left column) ; {W}:9323-9324,10004-10005 ; {F}:4856,6856-6858,16115-16116 ; {D}:215701 ; {L}:21080-21092 ; {AT}:6440-6456",
'Ruled out',
"Herba paralisis often means cowslip in glossaries and printed herbals, but Circa instans gives the bare name to a tree-like plant with leaves like rue, and Rome 459 splits it into a cowslip-like major kind and a daisy.")
a('N054','yes',
"The counter-witnesses named so far are a glossary and a modern reading of a printed German book. The Alphita entry could mean only that weeds of the corn were lumped together under Lollium. Every labelled picture opened here fits the genus Nigella, and the rival cumin is plainly wrong for Morgan f. 66r.",
"The attack fails, and the case is stronger than recorded. Camus no. 330 reports that the miniatures at Nigella in his two Circa instans manuscripts show Agrostemma githago, although he thinks the three-cornered seeds in the text suggest a Nigella. So the corn cockle sense is also found in pictures, by an independent editor. On the Alphita page images, Lollium, zizannia and nigella are 'idem', English kokkel, and the Nigella entry itself sends the reader to that entry. Fischer gives the Gart chapter Nigella, raden, as Agrostemma. Morgan f. 66r has a blue flower, thread leaves and swollen seed cases wrapped in threads, so it is a Nigella and has no umbel.",
f"{CA} (PDF p. 106, printed p. 96, no. 330 and note 2) ; {CA} (PDF p. 81, printed p. 71, no. 217 and note 5) ; {A} (PDF p. 120, printed p. 105, Lollium) ; {A} (PDF p. 140, printed p. 125, Nigella) ; {F}:903-906,5056,14623-14625 ; {D}:128625-128640 ; {M}066r.jpg box 20,340,404,500 ; {R}r-357.jpg (left column lines 1-8) ; analysis/herbal-index/inputs/well336/pages/scan-009.jpg",
'Ruled out',
"Nigella is the genus Nigella in the labelled pictures of Morgan, Rome 459 and Wellcome 336, but Alphita, the Gart and the miniatures of two Circa instans manuscripts described by Camus use the name for corn cockle.")
a('N065','yes',
"This is the thinnest of the eight. One Munich book stands against Marciana, Morgan, Rome, Wagner, the Gart, Alphita and Lyte. Marzell calls the Munich label a mix-up, because Mercurialis was called the bad Henry. Fischer 1929 only repeats the Munich label, so he is no second witness. The label also reads Herba Mercurialis, not the bare name.",
"The verdict holds under the fixed rule, but only just. On f. 239r the drawing has single arrow-shaped leaves and one dense end spike, and Guet hainreich stands beside Herba Mercurialis, so the scribe knew which plant he had. For the use of a name, a period mix-up still counts. There is some independent support. Lyte 1578, among the names of Algood or Good Henry, seems to say that some take it for Mercury (OCR only, damaged line). Diefenbach's glosses for mercurialis include malta and hunds-melden, words of the goosefoot and orache kind (also OCR). Rome's drawing, with toothed leaves and thin flower spikes from the joints, is a further Mercurialis.",
f"{P}239.jpg (f. 239r, both captions) ; {S}auslasser-fischer/marzell1926.txt:176-178 ; {F}:15052-15053 ; {L}:96024-96104 ; {D}:120560-120600 ; {V}0269.jpg (f. 112r) ; {M}057r.jpg (upper) ; {R}r-332.jpg ; {W}:10062",
'Ruled out',
"Mercurialis means the genus Mercurialis in nearly all sources held here, but the Munich herbal of 1479 writes Herba Mercurialis under Good King Henry, so the name does not fix the genus without exception.")
a('N073','yes',
"The cocklebur sense of lappa inversa has good independent support. Besides Marciana and the Italian names in Fischer, Lyte 1578 says that shops call Xanthium Lappa minor and Lappa inversa (OCR only). The burdock sense could be one error copied from Circa instans into Alphita, and Wellcome 626 repeats the Circa instans text word for word.",
"The attack does not save the claim. Circa instans in Latin and French, with large leaves and a purple flower, and Alphita with English clote, use lappa inversa for burdock. Circa instans keeps cocklebur apart as lappacioli or lappa minor. I read the same equation on Wellcome 626 f. 42r. Diefenbach also files lappa inversa beside lappa maior. New: the bardana half is not clean either. The Rome page headed Bardana, with the synonym lappa maior, draws a plant with small jagged leaves and oval bristly burs in threes at the joints. That is the cocklebur of Marciana f. 26r and not burdock.",
f"{CA} (PDF p. 50, printed p. 40, no. 60) ; {S}names-a02/loperasalernita00camugoog_djvu.txt:1960-1970,4365-4373,4392 ; {X}088.jpg (f. 42r, left column, lines 1-10 below the plant) ; {AT}:1960-1967,6775-6779 ; {D}:107124-107128 ; {V}0093.jpg (f. 25r) ; {V}0095.jpg (f. 26r) ; {R}r-065.jpg box 200,30,1000,1300 (picture and left column lines 1-6) ; {F}:15606-15612,16692-16694 ; {L}:4484-4500",
'Ruled out',
"Bardana means burdock in the texts, although the Rome 459 picture under it looks like cocklebur, and lappa inversa means cocklebur in Marciana but burdock in Circa instans and Alphita.")
h='id tested holds attack evidence places should_be wording'.split()
for x in r:
    assert len(x)==8 and not any('\t' in c or '\n' in c for c in x)
with open('challenges/n-ro-1.tsv','x') as f:
    f.write('\n'.join('\t'.join(x) for x in [h]+r)+'\n')
import os,re
for x in r:
    for p in re.findall(r'analysis/[^ :;]+',x[5]):
        if not os.path.exists('./'+p): print('missing',x[0],p)
