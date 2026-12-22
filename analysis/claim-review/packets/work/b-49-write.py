H='id verdict why confidence prediction observations counterexample change missing narrower correction kind places'.split()
CS='analysis/claim-review/sources/names-a02/loperasalernita00camugoog_djvu.txt'
AL='analysis/claim-review/sources/names-a02/alphitaamedicob00mowagoog_djvu.txt'
FI='analysis/claim-review/sources/fischer-1929/djvu.txt'
F5='analysis/claim-review/sources/auslasser-fischer/fischer1925.txt'
WA='analysis/north-italy/herbals/derived/wagner.txt'
MO='analysis/north-italy/us/originals/m873/'
MA='analysis/north-italy/herbals/originals/marciana/'
AU='analysis/reproductive-tests/01-plants/originals/'
RO='analysis/herbal-index/inputs/rome/pages/'
R=[]
def r(*a):
    assert len(a)==13,(a[0],len(a)); R.append(a)
r('N063','Weakened',
 'The Morgan pictures side with the claim against their own catalogue, but viticella was not a fixed name: medieval glosses also give it to white bryony, so the second half does not hold for every book.','medium',
 'The Morgan BRIONIA should have tendrils and a huge root, the VITICELLA smooth heart-shaped leaves on a twining stem without tendrils. If the catalogue were right it would be the other way round.',
 'I looked at both Morgan pages. BRIONIA has many coiled tendrils, angular toothed leaves, red berries and a huge forked root, which is white bryony. VITICELLA has smooth pointed heart-shaped leaves, red berries and no tendrils, which is black bryony. The Marciana index gives Brionia as Bryonia dioica, Wagner gives Vitecella as Tamus communis, and Camus gives Viticella as Tamus communis and calls the miniature recognisable. Fischer lists viticella under Tamus and again under Bryonia (Gart, Albertus). Alphita equates viticella with brionia.',
 'The two Morgan pictures, Wagner, Camus and the Marciana all agree with the claim. The opposing glosses have no pictures and may only have run two climbers together.',
 'Opening the Gart and Albertus passages: if viticella there also means black bryony, the claim would be Supported.',
 'The Gart entry for viticella with its picture.',
 'Brionia is white bryony (rank of species open between dioica and alba). Viticella is black bryony in the Circa instans family, including Morgan M.873 and Clm 28531.',
 'The Morgan catalogue names should not be used as a conflict: its drawings show the plants the other way round from its English glosses.','new',
 f'{MO}m873.020r.jpg (f. 20r) ; {MO}m873.089v.jpg (f. 89v, viticella) ; {RO}r-559.jpg (p. 560, Viticella) ; {MA}0232.jpg (f. 93v) ; {CS} (nos. 80 and 498) ; {FI} (lines 14933-14942 and 16493-16502) ; {AL} (line 16154) ; {WA} (lines 9831 and 10245)')
r('N064','Weakened',
 'Volubilis does cover both bindweeds, but the Morgan drawing does not look like the hedge kind. Its small pink striped funnels and narrow arrow leaves fit field bindweed better.','medium',
 'A hedge bindweed should have few, large white funnels and broad heart- to arrow-shaped leaves, as in the Marciana and Carrara pictures.',
 'I looked at Morgan f. 91r: five short pink-red striped funnels, narrow arrow leaves, two stems wound round each other. The Marciana Volubilis minor has one very large pale funnel and broad leaves. Wagner gives maior as hedge and minor as field bindweed. The Grand Herbier names four kinds, the great one with a white flower. Fischer lists volubilis under both species.',
 'The Morgan Library catalogue itself says hedge bindweed, and pink forms of hedge bindweed exist. The painter may have coloured freely.',
 'A second specialist naming of the Morgan plant, or another copy of the same picture with maior or minor in its label.',
 'A sister picture of the Morgan drawing with maior or minor written beside it.',
 'Volubilis was used for both hedge and field bindweed. The Morgan Uilubidis is a bindweed of open species.',
 'The Morgan gloss "hedge bindweed" is one catalogue opinion that the flower colour and leaf shape do not support. Volubilis also reaches beyond the bindweeds (honeysuckle in the glosses printed with Alphita).','new',
 f'{MO}m873.091r.jpg (f. 91r, centre) ; {MA}0067.jpg (f. 12r) ; {WA} (lines 10249-10250) ; {CS} (no. 493 and its note 1) ; {FI} (lines 15129-15142) ; {AL} (line 2703)')
r('N065','Ruled out',
 'As a rule for one genus it fails: the Munich herbal writes Herba Mercurialis beside a clear Good King Henry, named so by Fischer and Marzell. By the fixed naming rule two independent books with different plants are enough. Mercurialis is still by far the usual meaning.','medium',
 'Every labelled plant should show opposite oval leaves and thin flower spikes. The rival would show arrow-shaped leaves and one thick terminal spike.',
 'I looked at Munich f. 239r. The label reads Herba Mercurialis and Guet hainreich. The leaves are triangular with back-pointing corners, set singly, and one thick knobbly spike ends the stem. That is Good King Henry. Marciana f. 112r and Morgan f. 57r show opposite oval toothed leaves, which is mercury. Wagner, Fischer and the Circa instans gloss give mercury.',
 'Marzell calls the Munich label a confusion with mercury. One Tyrolean mistake need not count as a second meaning.',
 'Proof that the Munich label was set beside the wrong plant would lift the exclusion. Its German name fits the drawing, which speaks against that.',
 'A second German book that uses the name for Good King Henry.',
 'Mercurialis means the genus Mercurialis in Marciana, Morgan M.873, Clm 28531 and the Greek line. The one recorded exception is Munich Clm 5905.',
 'The question mark after Guet hainreich can go: the caption is clearly legible and Fischer 1925 reads it the same way.','new',
 f'{AU}239.jpg (f. 239r, both captions) ; {MA}0269.jpg (f. 112r) ; {MO}m873.057r.jpg (f. 57r, upper) ; {F5} (no. 144) ; analysis/claim-review/sources/auslasser-fischer/marzell1926.txt (no. 144) ; {WA} (Mercurialis, Mercurialis perennis) ; {FI} (lines 15052-15053 and 15794-15799)')
r('N067','Supported',
 'Independent books and scholars agree that the plain name is hemp. Other plants appear only when a word for wild is added.','high',
 'The plain name should stand beside hand-shaped leaves with narrow toothed leaflets, and another plant only beside a word such as agreste or siluestris.',
 'I looked at the pictures. Morgan CANAPPA and Rome Canapa domestica have hand-shaped leaves with seven or more narrow toothed leaflets. The Marciana index, the Morgan catalogue, Camus and Fischer all say Cannabis sativa. The wild kinds look different: Rome Canabum agreste, Sloane Canabum agreste and Morgan CANAPA SILUESTRIS have feather-like or paired leaves. Camus takes the wild kind as hemp agrimony.',
 'Cotton f. 30r writes the English word henep beside a plant that the edition calls ground pine.',
 'A book that puts the plain Latin name, without agreste or siluestris, beside another plant.',
 'Nothing essential for the name. Whether f. 16r shows hemp is a separate question.',
 '-',
 'The Cotton f. 30r word is Old English henep, not canabum, so it is not a counterexample to the Latin name.','new',
 f'{MO}m873.030v.jpg (f. 30v, lower) ; {MO}m873.031r.jpg (f. 31r, upper) ; {RO}r-101.jpg (p. 102) ; {RO}r-102.jpg (p. 103) ; {MA}0387.jpg (f. 171r, index record only) ; analysis/reproductive-tests/05-recipes/originals/vit/068.jpg (f. 30r) ; {CS} (no. 99) ; {FI} (lines 14973-14975)')
r('N068','Supported',
 'The word itself is odd, but its place settles it. The next page of the same book has Canabum agreste, and the Rome sister book has camomile, tame hemp, wild hemp in the same order. The label stands where tame hemp stands.','medium',
 'If it names hemp, wild hemp should follow and a related book should have tame hemp at this place. An unknown plant would have no reason to stand there.',
 'I looked at Sloane f. 25r and f. 25v. The label looks like "Campisce dr. sicen". The plant has hand-shaped leaves of seven to nine narrow toothed leaflets. Overleaf the label is "Canabum agreste" with a second name like agriocannabis. Rome pp. 101-103 has Camomilla, Canapa domestica, Canabum agreste, and its wild hemp is the same picture as Sloane f. 25v.',
 'The letters read Camp- and not Can-, sicen is unexplained, and the two large spiny heads are not drawn like hemp flowers.',
 'Another copy of this picture book with a clear and different name at the same place.',
 'The same page in another illustrated copy of this family, such as Egerton 747.',
 'The picture stands for tame hemp in its book. The spelling of the label remains garbled.',
 'P18 can be closed as hemp by the overleaf label and the Rome sequence. The question mark belongs to the spelling only.','exploratory',
 f'{AU}E11.jpg (f. 25r, right, label below centre) ; analysis/manuscript-shelf/originals/sloane4016/0060.jpg (f. 25v, left) ; {RO}r-100.jpg (p. 101) ; {RO}r-101.jpg (p. 102) ; {RO}r-102.jpg (p. 103)')
r('N069','Supported',
 'Borage is the plain borago in all books checked, and those books draw buglossa as a different plant. Buglossa is a group name for Anchusa and rough-leaved relatives. The Echium part is the thinnest.','medium',
 'Borago pictures should have blue stars with pointed petals and a dark cone. Buglossa pictures should have small round-petalled flowers and narrower leaves.',
 'I looked at both pairs. Marciana de boragine and Morgan BOURIAGO have blue pointed stars and broad leaves. Marciana de buglossa and Morgan BUGLOSSA have small round-petalled flowers and narrow leaves. Wagner, Camus and Fischer give borago as Borago officinalis. Wagner and Fischer give buglossa as Anchusa. The Circa instans divides buglossa into three kinds, which Camus takes as Anchusa or Alkanna, a Heliotropium or Galium, and Onosma. Fischer has Echium vulgare as buglossa silvestris.',
 'Echium is called buglossa only with the word wild added, and its own medieval name was lingua hircina. Fischer also has borago rusticorum for Anchusa.',
 'A plain borago label beside an Anchusa or Echium.',
 'A picture labelled buglossa that is clearly Echium.',
 'Borago is borage. Buglossa is mostly Anchusa, and sometimes other rough-leaved plants.',
 'Lingua ircina = Echium in Morgan is no evidence that buglossa covers Echium. The evidence is Fischer, who cites Brunschwig for buglossa silvestris.','new',
 f'{MA}0645.jpg (f. 297r) ; {MA}0648.jpg (f. 298v) ; {MO}m873.016v.jpg (f. 16v, lower) ; {MO}m873.018v.jpg (f. 18v, lower) ; {CS} (nos. 77, 83 and 281) ; {WA} (Borrago, Buglossa, Buglossus masculus) ; {FI} (lines 14712-14716, 14915-14917 and 15290-15292)')
r('N070','Weakened',
 'No labelled picture of Astrantia was found, so half of it stands. But period names for it are held here: Fischer lists astricum, astritia, dyapensia and gross sanickel. Herba imperatoris is therefore not the nearest name.','medium',
 'The index and the word lists held here should have no Astrantia, and the sanicula picture should be another plant.',
 'I searched the index of 4,659 pictures for the plant and its names and found no row. Marciana de sanicula shows separate round dark burs on long stalks and no pointed collar, so it is Sanicula and not Astrantia. Fischer gives Astrantia maior its own medieval names. He and Pritzel-Jessen say the same words were used for masterwort, Peucedanum ostruthium. Wagner gives herba inperatoris as Peucedanum ostruthium.',
 'Because astricum and astrantia were shared with masterwort, no period label can be tied to Astrantia for certain. That is close to what the claim says.',
 'A labelled Astrantia picture in a book held here would rule it out. Proof that Fischer has no source of his own for Astrantia would restore it.',
 'A check of unlabelled umbellifer pictures in the books held here for a pointed collar under the flowers.',
 'No picture in the index is labelled or identified as Astrantia, and the Marciana sanicula is not one. Herba imperatoris is Peucedanum ostruthium.',
 'Say "no labelled picture" and not "no label": Fischer 1929, p. 212 and the plant glossary, gives medieval names for Astrantia, shared with masterwort.','new',
 f'{MA}0162.jpg (f. 58v) ; {FI} (line 12437, lines 14855-14857 and 15544-15549) ; analysis/claim-review/sources/pritzel-jessen/djvu.txt (lines 5787-5791 and 28704-28708) ; {WA} (line 10010) ; analysis/north-italy/herbals/derived/obbiso.txt (lines 4333-4336) ; analysis/herbal-index/plants.tsv')
r('N072','Ruled out',
 'Semperviva is houseleek, but barba Iovis is not one plant. The Pavia and Florence herbals and the Circa instans line give it to yellow stoechas, an everlasting flower, while Munich gives it to houseleek.','medium',
 'Every barba Iovis picture should be a fleshy rosette. The rival would show another plant under the same name.',
 'I looked at the pages. Munich f. 206r has Barba Iouis maior and Semperuiua beside pointed fleshy rosettes. Pavia and Florence have "Sticados que alio nomine dicitur barba Iouis" beside three tall leafy stems with round heads of many small knobs and no rosette. The Circa instans says the same of sticados citrinum, which Camus takes from the miniatures as Helichrysum. Alphita has both meanings. Munich also has barba Iouis minor for Sedum acre. Semperviva is a rosette in Morgan and Marciana, and houseleek for Wagner, Camus and Fischer.',
 'The two names share a gloss, sticados, so the Pavia and Florence caption may have been moved from houseleek. A flowering houseleek also has a leafy stem and a flat flower head.',
 'Proof that the Pavia and Florence plant is a houseleek in flower.',
 'A specialist naming of the Pavia and Florence sticados picture.',
 'Semperviva without an addition is houseleek (Sempervivum tectorum) in the Latin herbals. Barba Iovis is houseleek in Munich and in one sense of Alphita.',
 'The record that both names are agreed in the Latin sources overclaims. The project index already held Pavia and Florence pictures with barba Iouis beside another plant.','new',
 f'{AU}206.jpg (f. 206r) ; analysis/north-italy/herbals/originals/pavia/0154.jpg (scan 154, left, red caption) ; analysis/north-italy/herbals/originals/firenze/0169.jpg (scan 169, left) ; {MA}0779.jpg (f. 364r) ; {MO}m873.078v.jpg (f. 78v, centre) ; {CS} (nos. 432 and 465) ; {AL} (lines 1957-1963 and 13641-13648) ; {F5} (nos. 111 and 112) ; {WA} (Semper viva, Stichados citrinum)')
r('N073','Ruled out',
 'Bardana is burdock, but lappa inversa is not one plant. It is cocklebur in the Marciana book, while the Circa instans, Alphita and Bartholomew give lappa inversa as another name of bardana, burdock itself.','high',
 'Books that have lappa inversa should keep it apart from bardana. The rival has the two as names of one plant.',
 'I looked at the Marciana pages. The bardana has large leaves and round prickly heads with red caps. The lapa inversa has lobed leaves with clusters of oval burs at the leaf joints, which is cocklebur. Its name list adds lapa minor. The Marciana bardana list itself has lapa reversa. The Circa instans says bardana "alio nomine dicitur lapa inversa", with purple flowers and great leaves, and keeps lappa minor apart. Alphita has bardana, lappa inversa, lappa maior on one line.',
 'Fischer lists lapa inuersa under cocklebur, from Rinio, which is the Marciana book, and from the Italian alchemical herbals.',
 'Nothing likely for the general claim. The passages are plain.',
 'How many further books use lappa inversa in each sense.',
 'Bardana is burdock in all Latin sources checked. Lappa inversa is cocklebur in the Marciana herbal only as far as pictures go.',
 'The record "agreed" and "uncontested" is wrong for lappa inversa. For cocklebur the safer medieval name is lappa minor or lappaciolum.','new',
 f'{MA}0093.jpg (f. 25r) ; {MA}0094.jpg (f. 25v, name list left) ; {MA}0095.jpg (f. 26r) ; {MA}0096.jpg (f. 26v, name list left) ; {CS} (nos. 60 and 263) ; {AL} (lines 777, 1964-1967 and 1999-2000) ; {FI} (lines 14757-14759 and 16691-16693) ; {WA} (line 9829)')
r('N074','Weakened',
 'Enula is elecampane in every labelled picture opened. But incensaria, which the record counts among its names, was a different low plant, and the Circa instans has a second, garden enula.','medium',
 'All the listed names should stand beside a tall plant with very large leaves and big yellow heads on a tall stem.',
 'I looked at the pages. Morgan ENULA and Marciana de enula have large pointed leaves and tall stems with yellow heads. Wagner, Camus and Fischer give elecampane for enula and enula campana. Morgan INCENSARIA is a low rosette with five short-stalked yellow heads lying among the leaves. That fits the Circa instans text: it spreads on the ground and its flowers stand a finger high. Camus takes incensaria as Cerinthe, Onosma or Pulicaria odora, Fischer as other species of Inula.',
 'Incensaria is hardly a variant of the word enula. Without it the claim would be close to Supported.',
 'Dropping incensaria from the list, and showing that the garden enula is also elecampane.',
 'A source that uses incensaria for elecampane apart from the Morgan catalogue.',
 'Enula, enula campana and Greek elenion are elecampane (Inula helenium).',
 'Take incensaria out of the elecampane names. The Morgan catalogue only said probably, and drawing and medieval text speak against it.','new',
 f'{MO}m873.039r.jpg (f. 39r, lower) ; {MO}m873.055v.jpg (f. 55v, lower left) ; {MA}0757.jpg (f. 353r) ; {CS} (nos. 174 and 239 with note 3) ; {FI} (lines 15549-15563) ; {WA} (line 9951)')
r('N077','Weakened',
 'Both example names rest on doubtful plants. The Munich label plainly says germander, and Fischer took the plant for a speedwell first. The Morgan Sistra has feather-like leaves that ground ivy never has. The books that do name ground ivy call it earth ivy.','medium',
 'Both pictures should show ground ivy, with kidney-shaped leaves in pairs on a creeping stem, under unrelated names.',
 'I looked at both pages. The Munich captions read Gamandrea or Chamandrea, Gamandreos, Camandreos, Amarola, Sand Pauls chraut and Trost all weld, beside round scalloped leaves and blue flowers in the leaf joints. Fischer 1925 names it Veronica arvensis or chamaedrys, says the leaves also suggest Glechoma, and notes Edera terrestris in the list. The Morgan Sistra has leaves of paired round leaflets with a larger end one, no flowers and a yellow taproot. The Cotton label is Earth ivy, the Greek rows have chamaikissos, which also means ground ivy, and Fischer lists hedera terrestris.',
 'The names under pictures called ground ivy in the project index do differ, so the claim is right about those records.',
 'A specialist naming of the Morgan Sistra as ground ivy.',
 'A labelled picture of hedera terrestris in a Latin herbal held here.',
 'The project index has different names under pictures that modern catalogues call ground ivy. The Munich caption is a germander name.',
 'The Munich caption is not tentative: it is a list of germander names. Sistra should not be used as a name or picture of ground ivy.','new',
 f'{AU}214.jpg (f. 214r, both captions) ; {MO}m873.086r.jpg (f. 86r, upper centre) ; {F5} (no. 119) ; {FI} (lines 15456-15461 and 16526-16529) ; {CS} (nos. 313 and 447 on sistra) ; analysis/herbal-index/plants.tsv (cotton-108-01, jac-0396, nap-0408, m652-0423)')
open('judges/b-49.tsv','x').write('\n'.join(['\t'.join(H)]+['\t'.join(x) for x in R])+'\n')
