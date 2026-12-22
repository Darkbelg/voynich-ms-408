"""Compile a checked extract from existing local historical editions and registers."""
import csv
from pathlib import Path
from hashlib import sha256
import re
import sys
import io

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
def register(name, delimiter='\t'):
    with (ROOT/name).open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter=delimiter)

books = {}
def book(code, title, path, url, author, day, digest, source):
    books[code] = [title, path.split('#')[0], url, author, day, digest, source]

cam = 'Estense Tractatus de herbis and French parallel, ed. Giulio Camus (1886)'
dor = 'Le livre des simples medecines, Paris BSG 3113, ed. Paul Dorveaux (1913)'
dio = 'Dioscorides, De materia medica, German tr. J. Berendes (1902)'
seditions = {'loperasalernita00camugoog': ('C', cam), 'BIUSante_pharma_032591': ('D', dor),
             'despedaniosdios00pedagoog': ('B', dio)}
index = 'analysis/claim-review/sources/SOURCES-a-02.tsv'
for row in register(index):
    stem = Path(row['local_path']).stem.replace('_djvu','')
    if stem in seditions:
        key, title = seditions[stem]
        book(key + ('t' if row['local_path'].endswith('.txt') else ''), title, *row.values(), index)
index = 'analysis/reproductive-tests/05-recipes/sources.csv'
for row in register(index, ','):
    if row['path'].endswith('leechdomswortcun01cock_djvu.txt'):
        book('E', 'Old English Herbarium, tr. T. O. Cockayne, Leechdoms I (1864)',
             str(Path(index).parent / row['path']), row['url'],row['creator'],row['retrieved'],row['sha256'],index)
index = 'analysis/recipe-parallels/german/sources.tsv'
for row in register(index):
    if row['local_path'].endswith('LeidigFrauenheilkunde.pdf'):
        book('L', 'quoted by Dorothée Leidig, Frauenheilkunde (2004)',
             str(Path(index).parent / row['local_path']),row['original_url'],row['author_institution'],
             row['retrieved'],row['sha256'],index)
index = 'analysis/herbal-index/sources.tsv'
plants = {r['id']: r for r in register('analysis/herbal-index/plants.tsv')}
for row in register(index):
    if row['id'] in plants:
        book(row['id'], plants[row['id']]['title'], row['original'],row['url'],row['institution_or_author'],
             row['retrieved'],row['sha256'],index)
columns = 'plant witness locator local url name passage gloss properties qualification prediction'.split()
rows, used = [], set()
def add(plant, code, loc, name, passage, gloss, properties, qualification, prediction, work=''):
    used.add(code)
    title, path, url = books[code][:3]
    if work:
        title = work + ', ' + title
    if code in plants:
        loc = code + ', ' + plants[code]['location'] + (', ' + loc if loc else '')
    page = re.search(r'PDF (?:p\. )?(\d+)', loc)
    if page:
        url = url.split('#')[0] + '#page=' + page[1]
    if code == 'L' or path.endswith('.txt'):
        edition = (ROOT / 'analysis/recipe-parallels/german/auxiliary/study.txt'
                   if code == 'L' else ROOT / path)
        lines = edition.read_text().split('\n')
        start, end = map(int, re.search(r'L(\d+)–(\d+)', loc).groups())
        if code == 'L':
            assert '\n'.join(lines[:start]).count('\f') + 1 == int(page[1])
        block = ' '.join(' '.join(lines[start-1:end]).split())
        for part in passage.split(' … '):
            assert part in block, (plant, part, loc)
    rows.append([plant,title,loc,path,url,name,passage,gloss,properties,qualification,prediction])

add(56,'Ct','199, fol. LXIII, L3562–3566','Fragia, fragula / Fragaria, fragula, frasier',
    'nascitur inter castaneta … pourte les freses',
    'The Latin places it among chestnuts in clean, shady places. The French names the fruit as well as the plant.',
    'fruit|shade','Camus assigns a strawberry group. The two versions are related.',
    'The French account predicts similar stems for plant and fruit at F178. Five leaves on one stalk would favour cinquefoil.')
add(56,'E','XXXVIII.1–2, p. 139, L14942–14961','fraga (fragaria), strawberry (translation)',
    'For sore of milt (spleen) … same wort, which we named fragaria, and honey',
    'After habitat, juice of the herb with honey to drink for spleen pain.',
    'juice|honey|drink|spleen|pain','Cockayne n. 4 flags Latin penis against a possible reading splenis. The organ is unstable.',
    'Test honey with herb juice in a drink. A spleen term alone cannot identify this remedy.')

add(57,'rome-463-m','left column, especially final four lines','Satyrion, orchis, palma xpi',
    'Satyrion sive orchis idem est … quatuor genera … radices habet quasi due manus',
    'One heading covers four kinds. Twin rootlets like testicles occur in one, roots like two hands in the fourth, called palma xpi and by some orchis.',
    'root|paired|hand-shaped','Expanded Latin after local N012 readers, checked against page. The pictured pair has rounded tubers. F205 has only one reported palm and its blade attachment is disputed.',
    'Test a common stem at F198 and F205 with a hand qualifier at F205. The separate entries in Camus predict different headings.')
add(57,'C','352, fol. CXV, p. 100, PDF p. 110','Palma Christi, Palma christi',
    'herba est similis satirionum … tachees de taches qui ont couleur de ciel',
    'Compared to satirion, with sky-coloured marks on leaves and a damp, shaded habitat among chestnuts.',
    'leaf|spotted|shade','Camus n. 5 assigns Orchis to the pictures. A comparison does not imply identical names.',
    'If F205 is the hand-root kind, an orchid term might recur in its description but fail to head both labels.')
add(57,'C','421, fol. CXXV, p. 114, PDF p. 124','Satirion, priapiscus, serapias, orcis, testiculi leporis / testiculus leporis, veme, viam',
    'alii serapias, alii orcis, alii testiculi leporis',
    'Alternative names include hare’s testicles in plural Latin and singular in the parallel. Then mountains and plains.',
    'mountain|plain','Camus n. 2 assigns whole-tubered orchids. The name alone cannot specify a species or divided roots.',
    'Expect repeated alias frames in longer lists and a variable term for the animal. An isolated shared root term is weaker.')
add(57,'C','Estense appendix, p. 135 n. 1, PDF p. 145','Kerua, palma Christi',
    'Kerua (1) i. palma Christi.',
    'The glossary equates the two names. Camus identifies Kerua with castor and cites extraction of oil from seed.',
    '','Collision control only. Oil and seed belong to the editor’s castor parallel, excluded from orchid properties.',
    'Test H011 castor alongside F198 and F205. A shared label could be the same name for unlike plants.')
add(57,'D','§1077, p. 184, PDF p. 212, glossary Daucle','Satirion, Satyrion, manuscript sartirion in n. 4',
    'croist sperme … prenez daucles et satirion … o miel',
    'Hot and dry in the third degree. Increases semen. Prescribe dates and satyrion prepared with honey.',
    'hot|dry|dates|honey|increase semen','The plant is not assigned to a particular tuber form. Increase of semen is distinct from conception.',
    'Look for dates and honey as neighbouring ingredients. Absence of either weakens this particular formula.')
add(57,'L','106 [3], f. 45a–b, Norrbom p. 121, Leidig p. 208, PDF p. 209, text L9228–9241','schandelwort, scandelwort, schandelwart',
    'Stot schandelwort … stote droghe schandelwart … so vntfenget se sunder twyuel',
    'Crushed juice used externally by both partners. Dry powder can replace juice for the woman. A separate wine preparation and mare’s milk precede intercourse and a promise of conception.',
    'juice|crush|powder|conception','Orchid is Leidig’s identification. The wine is made with other plants. Norrbom uses multiple witnesses.',
    'Expect repeated plant material paired with two alternatives for the woman. A single oral satyrion drink would fit poorly.',
    'Düdesche Arstedie, ed. Norrbom')
add(57,'auslasser-202r','no. 107, N049','P(r)imula veris fusca, Hym(e)l schlussell, Ständ(e)l wurcz',
    'P(r)imula veris / fusca',
    'An orchid-like plant with a dark qualifier. N049 reports alba beside a related white-flowered plant on the next leaf.',
    '','N049 readers restore fusca missing from the index. Rounded roots do not settle species. The same Latin base can label cowslip.',
    'Check F160 beside F198 and F205. A match with F160 could reflect a shared spring name.')

add(58,'Ct','218, fol. LXIX, L3755–3755','Glandes, quercubus (inflected tree name)',
    'Glandes (7) fructus idem sunt ex quercubus.',
    'The heading names the acorns, then identifies the tree they come from.',
    'fruit|acorn','An acorn heading does not require the oak name to head a leaf label.',
    'At F220 test separate fruit and tree terms. Only the tree term is expected in the F231 habitat comparison.')
add(58,'Bt','I.142–143, L7469–7493','Eiche, Eicheln (German translation)',
    'Die ganze Eiche … Die Abkochung davon … an Dysenterie',
    'Astringent and drying. The layer under the bark and that beneath an acorn shell precede a decoction for stomach ailments, dysentery and spitting blood. Next the acorns have their own heading.',
    'astringent|bark|acorn|decoction|stomach complaints|dysentery|bleeding',
    'The fresh-wounds leaf claim is bracketed and textually disputed. Drawing F220 has no reported acorn.',
    'Do not score an oak leaf alone as a wound label. Bark and acorn language with a drink favours this description over a leaf-only account.')

add(59,'D','§§288–291, p. 52, PDF p. 80','Capilli Veneris',
    'Quant il sunt verz … Metez en cel sirop … tente de coton',
    'Moderately cold and dry, diuretic, potent fresh. Decoction syrup for a heated liver. Add hot diuretic seed for the spleen. Apply cotton with herb juice over the liver.',
    'cold|dry|urination|fresh|decoction|syrup|liver|spleen|juice|cotton|apply',
    'The hot seed belongs to the added ingredient. The same page begins cypress, another diuretic.',
    'At F165 test the syrup plus seed contrast. Cotton followed by external application contrasts with insertion in cyclamen §§194–195.')
add(59,'Bt','IV.134 (136), L25671–25693','Frauenhaar (German translation), Polytrichon',
    'Wurzel ist nutzlos. Die Abkochung des Krautes … Sie befördert die Menstruation',
    'Cut leaflet tips on small black branches. Root called useless. Herb decoction to drink for difficult breathing, urinary retention and stones, also to stop diarrhoea and promote menstruation and cleansing after childbirth. Damp walls and springs.',
    'leaf|black|herb|decoction|drink|breathing difficulties|urination|stones|stop diarrhoea|bring on menstruation|childbirth|wall',
    'Explicit rejection of the root. Alternative names in the fern group overlap.',
    'Predict herb rather than root for F165 and the reverse for F231. A shared wall habitat alone cannot separate them.')
add(59,'Ct','383, fol. CXIII plus n. 7, L5802–5832','adiantos, supercilium terre, Politric',
    'alii vocant eam adiantos … les autres le sourcil de la terre',
    'Another fern carries the name adiantos and the epithet eyebrow of the earth.',
    '','Camus identifies the miniatures here as Asplenium trichomanes. Capillus veneris has a separate entry at no. 103.',
    'Treat an adiantos match alone as compatible with the spleenwort rival.')

add(60,'Ct','80, fol. XXVII, L2185–2194','Brionia, cucurbita agrestis, vitis alba, courge sauvaige',
    'Sunt autem due species, scilicet alba et nigra … Alia facit semen album',
    'Large root in damp sandy places and hedges. Two kinds. Red seed marks the black kind. The other bears white seed.',
    'root|large|hedge|seed|white','The red seed is reserved for the rival in this account. Historical colour names do not fix species.',
    'Test a colour contrast after a shared seed term. Assigning red to the white kind would reverse this passage.')
add(60,'Bt','IV.181 (184), L27512–27540','Weisse Rebe, weisse Ampelos (German translation)',
    'Die Blätter, Früchte und … scharfe Kraft … die Nachgeburt heraus',
    'Rough vine with tendrils and yellow fruit. Cooked young shoots promote urine and purge. Root with wine externally for swellings. Applied to the womb to draw out fetus and afterbirth.',
    'leaf|fruit|yellow|shoot|cook|urination|purge|root|wine|swelling|womb|expel afterbirth',
    'IV.182 says the black root has similar powers. Berendes associates black Ampelos with Bryonia alba at L27584. A historical colour is not a botanical epithet.',
    'A repeated afterbirth term at F016 and F006 should occur with different routes, local application versus drinking beer. It cannot decide white versus black bryony.')
add(57,'m873-159-01','and m873-159-02, x48–300 y72–395','Satirion, Satiria',
    'Satirion / Satiria',
    'Two captions side by side. Left, plain leaves with paired rounded bodies. Centre, spotted leaves with one fingered base.',
    'leaf|spotted|paired|hand-shaped','Morgan catalogue, also N013. F198 reportedly has a pair of divided bodies, so the two kinds are not an exact match.',
    'A common beginning and changed ending between F198 and F205 would fit this pattern better than two identical full labels.')

add(61,'L','111 [1], f. 47a, Norrbom p. 123, Leidig p. 214, PDF p. 215, text L9505–9520',
    'aquilegensaet','aquilegensaet myt den bladen … sede dat in olden bere',
    'Retained afterbirth. Columbine seed with leaves, wypperiuen, beueritten and bay berries in equal amounts. Boil in old beer and drink. A urine prognosis follows.',
    'seed|leaf|bay|equal parts|boil|beer|drink|expel afterbirth',
    'The middle two ingredients are uncertain. The colour series white, yellow, red and black belongs to the prognosis.',
    'A seed and leaf pair followed by beer and drinking fits F006 better than a celandine root preparation.',
    'Düdesche Arstedie, ed. Norrbom')
add(61,'L','55, ff. 39v–40v, edition p. 58, Leidig p. 250, PDF p. 251, text L10993–11011',
    'akeleyensat','akeleyensat vnde ok de blade … Naderwort, beuergeylen, lorberen',
    'After early delivery and retained afterbirth, the same parts lead a list ending in bay berries. Again equal quantities boiled in old beer, drinking, then urine prognosis.',
    'seed|leaf|bay|equal parts|boil|beer|drink|expel afterbirth',
    'Related version of Düdesche 111 [1], count the formula once. Middle names differ.',
    'Where this formula repeats, expect a stable first pair and closing operation even if two intervening names change.',
    'Utrechter Arzneibuch')
add(62,'Ct','167, fol. LVII, L3207–3211','Edera nigra, esdre noir / Edera magna, yedre noire',
    'Edera nigra … yedre noire … croist contre les arbres',
    'Black ivy climbs trees. The printed French parallel has a heading meaning great ivy but glosses it as black.',
    'black|climb|tree','Camus marks the fuller parallel G. H. Do not equate great with black across plants.',
    'A tree host at F176 favours climbing ivy over ground ivy, but also check F231 for tree language.')
add(62,'Bt','II.210, pp. 254–255, L14822–14861','Hedera, Epheu (German translation)',
    'zweimal im Tage getrunken … gegen Dysenterie … Reinigung getrunken, bewirken sie Unfruchtbarkeit',
    'Three kinds. A pinch of flower in wine twice daily for dysentery. Crushed fruit clusters inserted to promote menses, but a drachm drunk after cleansing for infertility. A honey-coated young shoot inserted to bring on menstruation and expel the embryo.',
    'flower|wine|drink|dysentery|fruit|bring on menstruation|infertility|shoot|honey|insert|expel embryo',
    'Claims depend on part, timing and route. No death of the embryo is specified.',
    'One fruit-cluster term could persist while insertion changes to drinking with an after-cleansing clause. A common fertility tag would obscure the contrast.')

add(63,'Ct','381, fol. CVIII, L5789–5793','Polipodium, Polipode',
    'super quercus, lapides et muros crescit … croist sus murs, sus pierres et sus chesnes',
    'A fern-like herb on oaks, rocks and walls. The French reverses that list.',
    'fern|oak|rock|wall','Oak is a host, not a component of this preparation.',
    'At F231 a secondary term shared with F220 could mean oak. An identical headword would need another explanation.')
add(63,'D','§§908–910, pp. 156–157, PDF p. 184','Polipode, faugiere',
    'La racine sechiee au soleil … fanoil o anis o comin',
    'Hot and dry in degree two. Sun-dried root keeps two years, preferably green within. Purges phlegm then melancholy. Fennel, anise or cumin counters wind. Next a chicken broth with fennel and anise. Then cakes of fresh roots, flour and egg that loosen the bowels.',
    'hot|dry|root|green|purge|phlegm|melancholy|fennel|anise|cumin|decoction|broth|egg|flour',
    'Oak here needs the editor’s correction chesnes at n. 4. Camus 381 supplies a clear parallel. Alternative recipes, not a single list.',
    'Fennel and anise together predict the broth version. Flour and egg predict the separate cake version.')
add(63,'Bt','IV.185 (188), L27673–27689','Tüpfelfarn (German translation), Skolopendrion',
    'am liebsten von Eichen … wie Fangarmen des Meerpolypen … mit Hühnerfleisch oder Fischen',
    'Old trunks, especially oak. Tentacle-like root fibres. The scraped root is green inside and slightly sweet. Cooked with chicken or fish among alternatives to purge. Dried in honey drink it carries off phlegm and bile.',
    'oak|root|sweet|green|cook|chicken|fish|purge|phlegm|bile',
    'Similarity to the French root and chicken description may reflect transmission. Bile and melancholy are kept distinct.',
    'Shared chicken and green-inside terms favour this family over the F165 herb decoction.')

add(64,'C','359, fol. CXIII, p. 102, PDF p. 112','Penthapilon, Penthaphilon, quinte fueille',
    'habet quinque folia in uno pendente … elle a .v. feuilles pendans a une queue',
    'Shady sandy places and meadows, five leaves from one stalk, a yellow flower, spreading over the ground.',
    'leaf|five|stalk|flower|yellow|creeping',
    'Camus n. 2 gives Potentilla reptans and relatives. N034 documents an upright example with the same name.',
    'F150 should share a leaf term with other leaf descriptions and a count with independently identified fives. F173 might instead use the next distinct heading.')
add(64,'C','482, fol. CXXXVII, p. 126, PDF p. 136','Torbentilla, eptafilos, fistularia, tagliasana / Tormentille, fistulaire, tagliasaire',
    'similatur pentafilon … Elle ressemble a quinte feulle',
    'Tormentil receives its own synonyms, then is said to resemble cinquefoil. Mountains and hollow places follow in French.',
    'mountain','A comparison rather than an equivalence. Does not license transferring all remedies to F150.',
    'Under separate names the best F150 parallel may be inside the F173 description instead of at its opening.')
add(64,'E','III.2–5, pp. 87–89, L11963–12055','fiveleaf, Cinquefoil (translation)',
    'two spoons full … take the roots of fiveleaf, boil in water … drink fiveleaf in wine',
    'Two spoonfuls of juice for belly pain. Root boiled in water to sip for mouth, tongue or throat pain. Later, drink the herb in wine and smear the head for a nosebleed.',
    'juice|pain|root|boil|water|drink|mouth|throat|wine|stop bleeding|nosebleed',
    'The nosebleed remedy does not specify root. The preceding headache remedy uses a different application.',
    'A bleeding term could recur for both cinquefoil and tormentil. A specific nose term would favour this fiveleaf entry.')
add(64,'L','468, f. 78v, Leidig pp. 339–340, PDF p. 340, text L14922–14938, compare 612 f. 104v L15046–15052',
    'tormentil','contra omnes fluxus virorum seu mulierum … menstrua … Nim tormentil, nater=/wurtz … camphora',
    'Against fluxes in men or women including menses. Equal lots of tormentil and naterwurtz, smaller equal measures of spices. Pound, boil with aged wine, strain, add camphor, drink evening and morning.',
    'stop bleeding|reduce menstruation|powder|boil|wine|strain|camphor|drink',
    'Naterwurtz may be bistort. No part specified for tormentil. No. 612 uses serpentin and leaves the excess implicit.',
    'Test F173 against F237. A shared menstrual term could take opposite predicates. Wine and straining favour this bleeding formula over cyclamen water.',
    'Anton Trutmann, Arzneibuch')

add(65,'carrara-132-01','lower chapter LXXXV','Secacul, seccacul',
    'De secacul … Alguni pensa ch’el sea iringi ma no e cosi',
    'The text rejects the identification with iringi and compares the knotted root with ginger.',
    'root|knotted','Prior reader N041 a-06, supported for knotted roots by b-06. Botanical identification is disputed across witnesses.',
    'A knotted root term favours the Carrara account. An isolated secacul name cannot distinguish a thistle rival.')
add(65,'Ct','431, fol. CXXXII, L6361–6365','Seccacul, yringi, calcatrippa, cardanelli / Secacul, yringe',
    'Seccacul (6) yringi, calcatrippa, cardanelli idem … une maniere de chardon',
    'This witness equates the disputed names. The French calls it a broad-leaved thistle.',
    '','Rival only, excluded from Polygonatum properties. Compare Carrara f. 61r.',
    'Test any inferred secacul label at independently proposed thistles before treating it as specific to F213.')
add(65,'Ct','440, L6462–6473','Sigillum sancte Marie, sigillum Salomonis, le seau Salemon, le seau Nostre Dame',
    'Sigillum sancte Marie ou sigillum Salomonis … petites fleurs blanches',
    'Two seal names, shaded woods, small white flowers, ordered red seeds, white knotted root compared to butcher’s broom.',
    'shade|flower|white|seed|red|root|knotted',
    'Camus n. 3 assigns Polygonatum multiflorum. The reported red seeds caution against using that species assignment as certain.',
    'Two related names could share a first element and differ in a second. A root qualifier should be independent of this shared element.')
add(65,'Bt','IV.6, L21732–21746','Polygonaton',
    'eine weisse, weiche, grosse, vielknotige … fingerdicke Wurzel … Flecken im Gesicht',
    'Broad smooth leaves, white flowers, white soft many-knotted root a finger thick and strongly scented. Root dressing for wounds and removal of facial marks.',
    'leaf|broad|flower|white|root|knotted|wounds|skin complaints|apply',
    'Sigillo di Salomone is in Berendes’s own comment. No evidence that this Greek entry used the Italian wording.',
    'Compare the facial mark application with lily and bryony. A shared skin term would need the knotted-root description to distinguish this entry.')

add(66,'Ct','275, L4482–4515, compare 441 L6475–6478','Lis, domesticum, silvestre',
    'aliud domesticum (3), aliud silvestre … pourte fleur jaune',
    'Domestic and wild then two wild flower colours, reddish or purple preferred to yellow. Garden lily white.',
    'flower|white|yellow|red|wild|cultivated',
    'Camus n. 4 assigns martagon to the purple type. No. 441 also gives martagon to a different plant. F071 lacks flowers.',
    'A colour term must attach to flower before it can distinguish kinds. Pale bulb scales do not settle the garden kind.')
add(66,'D','§§595–598, p. 103, PDF p. 131, glossary Bocete de lilion','Lilion, lilium domeche, lilion sauvage',
    'Lilion est chauz et moites … Por fere belle color … eve rose',
    'Hot and moist. Cultivated lily cooked in oil for a swelling. For hardened spleen, lily, branche ursine and elecampane root steep fifteen days in wine and oil, cook, strain, add wax as ointment. Wild bulb dried and powdered with rose water repeatedly for complexion.',
    'hot|moist|oil|cook|swelling|spleen|wine|strain|wax|ointment|bulb|powder|rose water|skin complaints',
    'The glossary specifies bulb for bocete. The explicit root in the spleen formula belongs to elecampane.',
    'Match the fifteen-day wine and oil formula with cyclamen §196. A shared term with rose water instead predicts the distinct wild bulb operation.')

add(67,'Ct','387, fol. CXIV, L5855–5862','Primile veris, Primula veris, primerolle, primerole, primule de ver, paralisis',
    'prime veris producit florem … la premiere fleur en printemps',
    'Aliases include St Peter and paralysis herb. Named for flowering first in spring. Woods and meadows in French.',
    'flower|spring|meadow',
    'A medicinal-sounding name does not assert treatment for paralysis. N048 documents overlap with daisy and orchid.',
    'A shared spring name at F160, H119 or F198 cannot identify cowslip without supporting flower terms.')
add(67,'auslasser-124r','no. 30, N050','Bethonica, Gännsel pluem',
    'Bethonica … hat gelb plümel',
    'A white betony name with yellow flowers on the primrose-like picture.',
    'flower|yellow',
    'Both N050 readers prefer initial G to the register’s H. Their reading of another word in the white betony note differs. Primula in pencil is later.',
    'Test open betony comparisons alongside F160, particularly if a contrasting modifier is present.')
add(67,'L','Clm 14851 no. 76, f. 119r, Wilhelm p. 101, Leidig p. 101, PDF p. 102, text L4390–4416, n. 265',
    'Celidius','Celidius … dev dem manot vergiht ist … in allem dem daz si nivzet',
    'Give to a woman in everything she takes. Leidig understands painful menstruation.',
    'menstruation|pain',
    'Tentative only. Primula is Leidig’s attribution after Fischer. The name is not explicitly equated to Primula in the remedy.',
    'A menstrual phrase with oral intake would fit this tentative link better than a spring name alone. Exclude from strict species tests.',
    'Munich Clm 14851, ed. Wilhelm')

add(68,'D','§§292–295, pp. 52–53, PDF p. 80','Cyprès',
    'Le fust et la folle sunt diurétiques … la poudre du fruit … la poldre del fust',
    'Hot in degree one, dry in two. Fruit powder with food and cooking water to drink for diarrhoea from weakness. Repeat that complaint with wood and leaf powder. Reuse the latter in wine for difficulty passing urine.',
    'hot|dry|fruit|wood|leaf|powder|water|drink|diarrhoea|urination|wine',
    'The first two recipes change parts while keeping the indication. The third keeps material and changes indication.',
    'Look for the same initial complaint with different powder complements, then a different opening with a reference back. Fruit, wood and leaf distinguish this from a savin label.')

add(69,'D','§§190–195, pp. 34–35, PDF p. 61, glossary Nature de fame, Tente, Triffe magne',
    'Cyclam, Ciclam, cassamus, panis porcinus, malum terre, cyclamen, ciclamen',
    'Por fere avoir à feme nature et por mondefier la marriz … tente de coton … et metez par desoz',
    'Hot and dry in degree three. Name can refer to root. Gather late autumn, quarter, string and dry. Apply juice and then powders for swollen external piles. For menstruation and cleansing the womb, boil triffe magne with oil and juice, wet cotton, insert. Next, juice, oil, heat and cotton again for constipation.',
    'hot|dry|root|autumn|juice|powder|swelling|haemorrhoids|apply|oil|boil|cotton|insert|bring on menstruation|womb|constipation',
    'Menstrual gloss by comparison with Nature de fame. Route alone cannot establish the purpose. Triffe magne names a preparation.',
    'Only the womb indication should correspond to mint §690. The cotton and insertion instruction should recur for the bowel complaint in §195.')
add(69,'Dt','§§196–197, p. 36, L2808–2826','malum terre, ciclament',
    'metez en vin et en huile temprer par .xv. … au malade sus le ventre … .iij. parz',
    'For spleen, crush and steep in wine and oil for fifteen days before wax, vinegar and cooking. A waning moon Thursday observance cuts the plant over the spleen in three and dries it, then applies the ointment.',
    'spleen|crush|wine|oil|wax|vinegar|cook|ointment|waning moon|three',
    'An explicit lunar instruction for a spleen complaint. Three ritual parts are distinct from four for drying in §190.',
    'A moon term close to this preparation does not predict conception. A fifteen-day steep plus spleen should match lily §597.')
add(69,'L','67, f. 15r, Leidig p. 333, PDF p. 334, text L14631–14639',
    'panis porcinus alias ciclamen','panis porcinus alias ci=/clamen die wurtzel … bringt menstrua … mit wasser getruncken',
    'Dice the root and hold locally in cloth for cleansing. Then drunk with water it brings menses.',
    'root|womb|water|drink|bring on menstruation',
    'The two names refer to one root. The local and oral instructions have different ends.',
    'Oppose bringt menstrua to Trutmann 468 on tormentil. A common menstrual object with changing action is stronger than a shared drink ending.',
    'Anton Trutmann, Arzneibuch')

add(70,'Ct','310–312, L4918–4939','Menta, ortolana, mentastrum, menta romana vel sarracenica, menta silvatica, mentastre',
    'mentastrum dicitur … menta romana vel sarracenica … plus longues et plus',
    'Opens as a division into two kinds, garden and wild. Adds a third Roman or Saracen mint with longer, broader, more pointed leaves.',
    'leaf|long|broad|pointed|wild|cultivated',
    'Related to Dorveaux §685. Comparative dimensions require another mint as baseline.',
    'F196 might carry a qualified name. Its broad blades alone cannot distinguish the third form from wild mint.')
add(70,'D','§§685–688, p. 118, PDF p. 146','Mente, mentastre, mente sarrazine',
    'Mente est chaude et seche el segunt degré … Faites sause de mente',
    'Hot and dry in degree two. Wild mint heats more, Saracen mint is more diuretic. Dry garden mint in shade. Vinegar, cinnamon and pepper sauce for appetite. Salt water and vinegar with mint against vomiting.',
    'hot|dry|urination|shade|vinegar|cinnamon|pepper|appetite|water|vomiting',
    'The enhanced diuretic property belongs specifically to Saracen mint. Shade here is a drying instruction.',
    'Separate appetite and vomiting by accompanying spice versus salted water. Vinegar matches both.')
add(70,'D','§§690–696, p. 119, PDF p. 147','mente, mentastre',
    'Por mondifier la marriz … faites en suppositoire, et metez par desoz … Contre la tous',
    'Cook mint in wine and insert to cleanse the womb. Wine and oil bound over the breasts for accumulated milk. Wild mint in wine drunk for cough or digestion, in water as wash from navel to thighs for a cold womb.',
    'womb|wine|cook|insert|oil|lactation|cough|drink|digestion|water|wash',
    'Accumulated milk does not specify promoting or suppressing lactation. Cleansing the womb does not itself specify menstruation.',
    'Compare cyclamen §194 for womb and insertion. Mint §694 keeps wine and cooking but changes to drinking for cough.')

add(71,'D','§§3, 12, pp. 1–3, PDF p. 28, glossary Apium emoroidarum',
    'apium emoroidarum, apium emorroidarum',
    'Contra la dolor des emorroïdes … cuit en vin et metez per desus comme emplastre',
    'Pain and swelling of non-flowing piles. Cook in wine and apply as a plaster. Powder of burnt herb with honey to dry them. The text explains the name from the complaint.',
    'pain|swelling|haemorrhoids|wine|cook|apply|plaster|powder|honey',
    'Dorveaux assigns lesser celandine. Camus 38 assigns only Ranunculus. §11 on menstruation still concerns apium risus.',
    'At F042 a name-derived stem could recur in a piles complaint, including cyclamen §191. Menstrual language alone would fit the neighbouring entry better.')
add(71,'Ct','364, fol. CXVI plus n. 1, L5599–5628','Pes leporinus',
    'et radix eius alba, et multi testiculi … parvi ut testiculi leporis',
    'Chicory-like leaves, yellow flower and white root, many small bodies likened to hare’s testicles.',
    '','Rival only. Camus suggests Crepis bulbosa, with Ficaria possible as a local substitute. Properties excluded.',
    'Hare’s testicles also names Satirion at no. 421. A match between F042 and F198 could be a comparison, not a shared identity.')
# Keep catalogue spellings apart from descriptive and therapeutic prose.
for plant, key, gloss, prediction in [
    (56,'m873-088-01','Two names explicitly linked with an abbreviation for id est.','F178 could include an alias marker. It should recur in other double headings.'),
    (57,'bologna153-024r','A named hand-root comparison, identified as orchid by the Bologna catalogue.','At F205 test hand language against a castor control at H011 as well as F198.'),
    (58,'m873-096-02','The catalogue reads GLAUDES over an oak with acorns. Retain its U.','A match to the acorn term would predict agreement with fruit entries, not necessarily every oak host.'),
    (59,'m873-050-01','Maidenhair above cypress, the same order as in Dorveaux.','Cypress and maidenhair adjacency in another list would need an alphabetical-order control.'),
    (60,'carrara-072-01','Vernacular white vine heading.','A free white qualifier should recur with other plants that have separate colour names.'),
    (61,'auslasser-117r','Vernacular columbine names alongside a Latin name.','A seed modifier could vary while the Ackeley-like stem persists between label and recipe.'),
    (62,'carrara-077-01','Vernacular ivy heading, different from Edera.','A match to this name need not contain the black modifier in Camus 167.'),
    (63,'m873-140-01','Single polypody name, with no host in the catalogue heading.','Oak should be stronger in a description than in a single F231 heading.'),
    (64,'ma592-053r','Tormentil heading for the F173 comparison.','Test a separate heading at F173 alongside the five-leaf formula at F150.'),
    (67,'m873-145-02','Cowslip in the catalogue. The heading is also used of other plants.','Test F160 against H119 and F198 before treating the Latin base as unique.'),
    (68,'m873-050-02','Cypress below maidenhair.','A shared term with maidenhair could signal diuresis. The names differ despite proximity.'),
    (69,'m873-044-01','Single cyclamen name.','At F237 test a short name as well as the two-word alias in Trutmann.'),
    (70,'m873-122-01','The Morgan label uses the name for wild mint in Camus.','Reserve the garden and Saracen qualifiers as rivals for F196.'),
    (70,'auslasser-258r','Several mint names together, including red and watercourse terms.','A repeated base with changing modifiers could be a list of names instead of multiple ingredients.'),
]:
    data = plants[key]
    label = data['label'].replace('|',', ')
    add(plant,key,'PDF p. 37' if key == 'ma592-053r' else '',label,'Register reading of caption, ' + label,gloss,'',data['note'],prediction)

def save(filename, columns, entries):
    output = io.StringIO()
    writer = csv.writer(output, delimiter='\t', lineterminator='\n')
    writer.writerow(columns)
    for entry in entries:
        assert len(entry) == len(columns)
        assert not any('\t' in str(value) or '\n' in str(value) for value in entry)
        writer.writerow(entry)
    dest = HERE / filename
    if '--check' in sys.argv:
        assert dest.read_bytes() == output.getvalue().encode(), f'{filename} needs rebuilding'
    else:
        dest.write_text(output.getvalue(), encoding='utf-8')

assert {r[0] for r in rows} == set(range(56,72))
sources = {}
for k in sorted(used):
    title, local, url, author, day, digest, register_file = books[k]
    if local in sources:
        assert sources[local][-2] == digest
        continue
    path = ROOT / local
    assert path.is_file() and url.startswith('https://'), (local,url)
    with path.open('rb') as f:
        h = sha256()
        for block in iter(lambda:f.read(1024*1024),b''):
            h.update(block)
    assert h.hexdigest() == digest, local
    sources[local] = [local,url.split('#')[0],author,day,title,digest,register_file]
save('sources.tsv','local url author retrieved edition sha256 register'.split(),sources.values())
save('evidence.tsv',columns,sorted(rows,key=lambda r:r[0]))
print(f'{len(rows)} records for 16 plants, {len(sources)} checked offline sources.')
