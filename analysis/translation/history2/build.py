"""Reproduce the local source joins and check quoted text. No manuscript processing."""
from pathlib import Path
import csv
import hashlib
import io
import sys
import unicodedata

here = Path(__file__).resolve().parent
root = here.parents[2]
def records(path, sep='\t'):
    with (root/path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=sep))

def index(path, key):
    return {r[key]: r for r in records(path)}

headers = "plant witness locator local url name passage gloss properties qualification prediction".split()
rows = []
items = index('analysis/herbal-index/plants.tsv','id')
art = index('analysis/herbal-index/sources.tsv','id')
shelf = index('analysis/shelf-study/evidence.tsv','ref')
views = {(r['id'],r['view']):r for r in records('analysis/manuscript-shelf/views.tsv')}
shelf_files = index('analysis/manuscript-shelf/sources.tsv','local')
shelf_books = index('analysis/manuscript-shelf/catalogue.tsv','id')
witnesses = {
    'alph': 'Alphita, ed. J. L. G. Mowat (1887)',
    'BIU': 'Livre des simples medecines, Ste-Geneviève 3113, ed. P. Dorveaux (1913)',
    'desp': 'Dioscorides, De materia medica, German translation J. Berendes (1902)',
    'mittel': 'H. Fischer, Mittelalterliche Pflanzenkunde (1929), editorial synthesis',
    'hin-': 'H. Lyte after Dodoens, A niewe herball (1578), later control',
    'Dehis': 'L. Fuchs, De historia stirpium (1542), later control',
    'deviri': 'Macer Floridus, De viribus herbarum, ed. L. Choulant (1832)',
    'leech': 'Old English Herbarium, T. O. Cockayne, Leechdoms I (1864), English translation',
    'green': 'The Trotula, ed. and trans. M. Green (2001)',
    'ingredients': 'Middle English Lylye, Connelly, del Genio & Harrison (2020), Data Set S1',
}
texts = {}
for path in ('analysis/claim-review/sources/SOURCES-a-02.tsv','analysis/claim-review/sources/SOURCES-commonness-a-02.tsv'):
    for r in records(path):
        file = Path(r['local_path'])
        if file.suffix == '.txt':
            for key in witnesses:
                if file.name.startswith(key):
                    texts[key] = (file.as_posix(),r['url'],r['sha256'])
r = records('analysis/reproductive-tests/05-recipes/sources.csv',',')[1]
texts['leech'] = ('analysis/reproductive-tests/05-recipes/'+r['path'], r['url'], r['sha256'])
r = records('analysis/recipe-parallels/trotula/sources.tsv')[0]
texts['green'] = ('analysis/figures/fertility/comparison/originals/green.pdf',r['url'],r['sha256'])
r = index('analysis/recipe-parallels/english/sources.tsv','local_path')['originals/ingredients.pdf']
texts['ingredients'] = ('analysis/recipe-parallels/english/originals/ingredients.pdf',r['original_url'],r['sha256'])
hashes = {}
def add(n,w,loc,src,name,p,g,props,q,test):
    local,url,digest = src
    local = local.split('#')[0]
    assert url.startswith('https://') or url.startswith('http://')
    if local not in hashes:
        hashes[local] = hashlib.sha256((root/local).read_bytes()).hexdigest()
    assert hashes[local] == digest, local
    assert 13 <= n <= 26 and name and p and g and q and test
    assert len(set(props.split('|'))) == len(props.split('|'))
    rows.append([n,w,loc,local,url,name,p,g,props,q,test])

def compact(s):
    return ''.join(unicodedata.normalize("NFKC",s).split()).replace('-','')

def book(n,k,loc,lines,name,p,g,props,q,test):
    src = texts[k]
    if k=='ingredients':
        data = (root/'analysis/recipe-parallels/english/entries.tsv').read_text().split('\n')
    else:
        path = 'analysis/reproductive-tests/05-recipes/derived/green.txt' if k=='green' else src[0]
        data = (root/path).read_text().split('\n')
    a,b = lines
    assert 1 <= a <= b <= len(data)
    region = compact(' '.join(data[a-1:b]))
    for part in p.split('…'):
        assert compact(part) in region, (n,k,lines,part)
    kind = {'green':'green.txt','ingredients':'entries.tsv'}.get(k,'OCR')
    add(n,witnesses[k],f'{loc} ({kind} L{a}–{b})',src,name,p,g,props,q,test)

def caption(n,id,g,q,test):
    r,meta = items[id],art[id]
    name = r['label'].split('|')[0] if id.startswith('marciana-') else r['label']
    if id.startswith('marciana-'):
        scan = str(int(id.split('-')[1])+1).zfill(4)
        section = r['note'].split(',')[0]
        assert str(int(scan)) in section
        # The heading belongs to the facing text scan, not the illustration.
        path = f'analysis/north-italy/herbals/originals/marciana/{scan}.jpg'
        raw = next(x for x in records('analysis/north-italy/herbals/sources.tsv') if path.endswith(x.get('path','~')) and x.get('path'))
        src = (path,raw['url'],raw['sha256'])
        loc = f'{id}, heading scan {scan}, upper left'
    else:
        src = (r['original'],r['url'],meta['sha256'])
        loc = f"{id}, {r['location']}"
    add(n,r['title']+' ('+r['date']+')',loc,src,name,'Indexed caption: '+name,g,'',q,test)

def shelfentry(n,id,name,g,props,q,test):
    r = shelf[id]
    k = r['book']
    entry = views[k,r['view']]
    file = entry['original'].split('#')[0]
    src = ('analysis/manuscript-shelf/'+file, entry['source_url'], shelf_files[file]['sha256'])
    title = shelf_books[k]['title']
    loc = f"{id}, {entry['label']}, box {r['box']}"
    add(n,entry['shelfmark']+' · '+title,loc,src,name,r['original'],g,props,q,test)

caption(13,'m873-149-02','Dove-foot name in isolation.','Morgan assigns long-stalk cranesbill. Preserve the unexpected ending as catalogued.','Compare both cranesbill passages for a two-part name with a changing second ending.')
caption(13,'marciana-0285','After de, pede columbino is ablative. Compare the isolated PES COLUMBINUM.','The later Elenchus gives Geranium molle. A second species assignment and case change are confounded.','Test whether a recurrent heading particle also accompanies a change of ending in no. 18.')
caption(13,'marciana-0287','Herb of Robert. The second noun is already genitive.','The Elenchus assigns G. dissectum. No guarantee both cranesbills have one name.','A common herb term with a varying second word competes with the dove-foot pairing.')
book(13,'desp','III.121, both kinds',(20228,20249),'Geranion, Pelonitis, Trika','eine rundliche, süsse, essbare Wurzel … 1 Drachme in Wein','Cut leaf, round sweet edible root. One drachm in wine for distension of the womb. The second kind has beaked projections and no medicinal use here.','leaf|divided|root|round|sweet|one|drachm|wine|drink|womb','Greek tradition in German. The treatment belongs only to the first, tuberous kind.','At f5v and f57r test a shared name separately from a dose plus wine phrase. A beaked-fruit description alone does not predict the dose.')
book(13,'green','De curis mulierum §214, pp. 152–153, glossary sparagus',(7299,7354),'radicem sparagi','radicem sparagi … coque in aqua fortiter … usque ad mamillas','For pain from hardness of the womb, take six herbs, the last a named root. Cook in water and have the patient sit up to the breasts. Mallow and mugwort recur after the bath with camphor.','root|water|boil|bath|pain|womb|mugwort','Green translates dove’s-foot cranesbill. Her glossary (green.txt L14144–14149) allows butcher’s broom and reports asparagus. No independent species match.','Look for two shared ingredients across the bath transition with the root absent from the second list. A recipe naming the herb after the bath alone fails.')

caption(14,'pavia-0085-02','Third lunaria. The register assigns this caption jointly to two stems.','Working caption, shared with pavia-0085-01. Numbering need not count individual plants.','Test whether a variety marker follows the name, distinct from an ingredient count.')
shelfentry(14,'ljs46-088-1','Lunaria Tertia','Third lunaria.','','A related illustrated tradition could transmit the ordinal.','A name plus ordinal should recur in other multi-kind entries even without dosage units.')
shelfentry(14,'ljs419-160-2','Herbe lunarie','Five kinds of lunaria are said to multiply gold and silver. Make powder of these herbs.','five|powder|gold|silver','The local reader interprets loro as l’oro. This is a material operation, no stated medicinal indication.','At f94r test a repeated family noun near a numeral and a pair of materials. Powder alone fails to distinguish herbal from metal work.')
shelfentry(14,'ljs419-160-3','Queste lunarie, la lunaria azurina','Mountain sites, collection in June or July, then a blue form. Plural lunarie alternates with singular lunaria.','habitat|collection|june|july|blue','Continuation of the same text. Verb expansion uncertain.','A harvesting hypothesis predicts a late pair of adjacent calendar months separated by an alternative. A lone Moon term is insufficient.')

caption(15,'belluno-029-01','The project locates the red name at x407–534 y202–250.','Existing local caption reading.','Compare the isolated label with plant names in a root phrase before accepting a generic root word.')
book(15,'alph','p. 66, Filipendula, left column',(5547,5551),'Filipendula, phisalidos, patrision, uiscago','similis est in foliis … cuius radix ualet contra … habet multos testiculos','Leaves resemble saxifrage. A root against stone and many little testicles on the root follow.','leaf|root|stones','The antecedent of cuius may be saxifrage. Mowat allows water dropwort. Testiculos is anatomical comparison, no reproductive effect stated.','At f65r a root term should recur around the stone and multiple-swelling clauses. Contrast no. 13’s single round root.')
book(15,'green','De ornatu mulierum §§292–293, pp. 183–185',(8758,8808),'philipendula','Valet ad idem auancia et philipendula, et grana in ﬁne radicis inuenta','For the same fistula as above, avens and dropwort, then grains at the end of a radix.','fistula','Green translates radish and allows meadowsweet for philipendula (glossary). The noun need not name the illustrated root nodules.','Look for a repeated same-indication phrase linking a preceding complaint to an additional pair of herbs.')
book(15,'leech','LV.1, p. 159',(16060,16070),'Dropwort, Oenanthe in edition','If one may not pass water … pounded to dust, administer in wine, two cups','Pound roots to dust and give in wine, two cups, for inability to pass water.','root|powder|wine|two|cup|urination','Cockayne’s water dropwort is an alternative, not a second identification of Filipendula.','Test a two-cup dose against the unmeasured root wording in Alphita.')
book(15,'hin-','p. 41, Dropwurte, virtues A–C',(7608,7621),'Filipendula, Dropwurte, Roode ſteenbreeck','Strangury … paynes of the bladder … in wine with Fenellteede','Root boiled in wine for difficulty passing water and bladder pains. Another use combines powder, wine and fennel seed for stomach wind.','root|boil|wine|drink|urination|bladder|pain|powder|fennel|seed|stomach','Later English comparison only. OCR corrupts fennel seed.','Two wine clauses differing in preparation and the addition of seed are stronger than a single stone reference.')

caption(16,'m873-095-01','An equivalence marked by abbreviated id est.','The catalogue calls this corncockle or campion and lists NIGELLA separately on 66r.','A synonym pattern should include a recurrent equating marker between two names rather than a quantity.')
caption(16,'m873-131-03','A separate heading, catalogued as cumin.','Neither the label nor a modern catalogue fixes the kind used in recipes.','Test a single plant heading against the explicit two-name form on 48r.')
book(16,'BIU','§§519–523, Git',(5630,5651),'Git, de git','Git est chauz et ses el tierz degré … semence noire … forchie en trois … la poldre de git','Hot and dry in the third degree. Black, three-forked seed among wheat. Cook in wine and give to drink for blockages or bowel pain. Worms prompt powder with honey and a wormwood-juice plaster over the navel.','hot|dry|third degree|seed|black|three|urination|wine|drink|pain|bowels|powder|honey|wormwood|juice|worms','Dorveaux indexes this as N. arvensis at OCR L14215–14217. The opening describes the seed, not the number of capsule horns.','At f29v test for a black seed description before the remedies and paired internal and external worm preparations.')
book(16,'deviri','LXIV, Lolium, vv. 2015–2028 and editorial note',(6914,6946),'Lolium, Nigellam (accusative)','Frumentis nocuam Lolium … Quam nostri dicunt vulgari more Nigellam … Parturiens mulier si se subfumiget illa','A grain weed. Wounds with radish and salt, later fumigation during childbirth to hasten delivery.','','Choulant disputes the equation. Rival sense only. Do not assign the delivery claim to black cumin.','A fumigation plus childbirth clause would favor this tradition over seed pills timed to menses.')
shelfentry(16,'cpp_10a_135-014-2','farine nigelle','To provoke menses, skimmed honey and flour of nigella occur in a pill recipe. Give two or three chickpea-sized pills on the night menses are due. Abundant flow is promised, then excess is addressed.','honey|flour|pill|two|three|night|bring on menstruation','Species open. Green’s glossary nigella (green.txt L13821–13823) also allows corncockle and darnel. Count refers to pills here, days at cpp_10a_135-013-1.','Test the same menses expression in purpose, due time and outcome, with a two-or-three count before the latter two. A single night marker fails.')
book(16,'desp','III.83, Melanthion',(18752,18785),'Melanthion, Schwarzkümmel in translation','ein zierliches, längliches Köpfchen … mehrere Tage getrunken, die Menstruation, den Harn und die Milchabsonderung','Partitioned poppy-like head with black seed kneaded into bread. Taken over several days to promote menses, urine and milk. Wine for breathing trouble. Excess said to kill.','seed|black|bread|drink|day|bring on menstruation|urination|lactation|wine|breathing difficulties','The editor discusses the possibility of different plants under this name. The poppy analogy need not imply sleep.','Compare a seed and capsule phrase against poppy pages, then test for a three-effect list and a distinct wine clause at f29v.')

caption(17,'auslasser-275r','Stone-breaking names.','Herniaria glabra comes from a modern filename. Saxifraga can refer to several remedies. No secure species-specific treatment recovered.','At f21r compare any stone phrase with f65r. Recurrence across them weakens its use as a unique rupturewort name.')
caption(17,'jac-0106','Purdue labels the plant elleborine.','The identification as smooth rupturewort is editorial. Berendes IV.107 objects to this attribution.','The rival text predicts a tiny-leaved shrub in a poison context instead of a stone-breaking heading.')
book(17,'desp','IV.107, Epipaktis and commentary',(25044,25056),'Epipaktis, Elleborine, Borion','nennen sie Elleborine … gegen tödtliche Gifte und Leberleiden','Tiny-leaved shrub drunk for deadly poisons and liver ailments.','','Rejected transfer. The commentator objects that Herniaria has many radiating stems flat on the ground.','A radiating habit plus small leaves would weaken this shrub reading even if the historical name matched.')
book(17,'mittel','Glossary, Herniaria glabra and hirsuta',(15503,15504),'hernicola, poligonio minore, millegrana, paralitica vs arniaria, ambrosia','hernicola, poligonio minore, millegrana … paralitica (Rinio)','Fischer groups the first four names under smooth rupturewort and the latter two under hairy rupturewort.','','Retrospective assignments, no treatment evidence.','A minor term shared with knotgrass-like names argues for a category modifier rather than a stone remedy.')

caption(18,'m873-128-01','Latin heading in isolation.','Morgan catalogue glosses yarrow.','Compare an isolated heading with the de form and the ingredient-list form.')
caption(18,'marciana-0377','After de, milefolio has ablative ending and single l.','The Elenchus supplies the modern assignment. Spelling and case both vary relative to Morgan.','Look for systematic ending changes after a recurrent introductory word across nos. 13 and 18.')
caption(18,'auslasser-142r','Latin form with expanded final letter and a possible German alternative.','Project reading. The tentative second name must stay tentative.','A second form after a Latin name may be vernacular. Test if similar double naming recurs at entry starts.')
book(18,'leech','XC.1–6, p. 195',(18074,18113),'millefolium, Achillea, yarrow in translation','For tooth ache, take a root … pounded with grease … pounded into butter … ooze of this same wort with vinegar','After Achilles, root eaten fasting for toothache, herb pounded with grease on iron wounds, butter on swelling, juice with vinegar to drink for difficult urination, then butter again on a chilled wound.','root|toothache|pound|grease|wounds|butter|swelling|juice|vinegar|drink|urination','Cleanse a wound is not bowel purging. These are parts of one entry.','At f87v look for repeated topical frames around a contrasting drink instruction. Butter should recur in both outer applications.')
book(18,'ingredients','De Vulneribus_5, PDF p. 21 rows 15–19',(675,679),'millefolii (genitive in normalized list)','juse of betonice … juse of verbene … millefolii … kyne mylke … womman mylke','Betony juice and vervain juice, millefolii, cow’s milk and woman’s milk. A wound list.','wounds|vervain|betony|milk','Normalized published list. Juice is explicit only before the first two names.','Predict two parallel pairs around the plant, one with shared first term and one with shared last term. Test the second juice name against both vervain drawings.')
book(18,'desp','IV.101, Stratiotes',(24882,24902),'Stratiotes, thousand-leaved','Federn eines jungen Vogels … Die Blüthen sind weiss … an Wegen','Leaves like the feathers of a young bird, dense heads of small white flowers, dry fields and paths. Bleeding, old and new wounds and fistulas.','leaf|divided|flower|white|habitat|bleeding|wounds|fistula','Schafgarbe is Berendes’ assignment. This is the description of one named kind.','A paired old and fresh distinction with wounds supports this entry over the tansy comparison.')
book(18,'mittel','Achillea and Tanacetum',(12986,13001),'garwa, tusentbleter, schafgarb vs tanacetum, matricaria maior, reinefano','schafgarb … tanacetum, matricaria maior … gegen Würmer','The synthesis gives yarrow a thousand-leaves name. It assigns a root against worms to tansy.','','Rival check only. No tansy indications attributed to yarrow.','A worms-plus-root phrase without a wound frame would favor the rival for f87v.')

caption(19,'carrara-073-01','On the black vine, paired with the white vine on 31r.','BL catalogue identifies this one as Dioscorea communis. The name alone does not establish fruit colour.','Compare f17v and the white bryony candidate F016 for a shared noun plus a colour term.')
caption(19,'carrara-072-01','White vine, the partner to the black heading.','Control for no. 19. Assigned to Bryonia dioeca in the register.','A colour term independently seen on pale material would strengthen a shared vine-name reading.')
book(19,'desp','IV.180, wild vine',(27495,27510),'wilder Ampelos, Wilde Rebe','bei der Reife roth … Die Wurzel in Wasser gekocht … mit Meerwasser versetzt … zu 2 Bechern','Round clustered fruit ripens red. Boil root in water. Two cups with seawater-mixed wine for dropsy, to remove watery matter.','fruit|round|red|root|water|boil|wine|seawater|two|cup|drink|dropsy','The wild vine is the entry assigned to Tamus by the translator. It is separate from the black vine in IV.182.','Test a red-fruit phrase and two-cup preparation against the black-fruit and contrasting-root-colour entry.')
book(19,'desp','IV.182, black vine',(27562,27585),'schwarze Bryonia, schwarzer Ampelos','bei der Reife wird sie schwarz … Die Wurzel ist aussen schwarz … Sie treiben den Harn','Fruit turns black. Root black outside and boxwood-coloured inside. Young shoots eaten as vegetables are said to promote urination and menses.','','Rival only. Assigned to Bryonia alba by the translator. No transfer to the red-fruited wild vine.','Repeated black in consecutive fruit and root clauses would distinguish this version from IV.180.')
book(19,'green','De ornatu mulierum §294, pp. 184–185',(8763,8816),'brionie, uiticelle','parum brionie, uiticelle, cucumeris … ad medietatem bulliant','Skimmed honey, two bryonies in Green’s translation, squirting cucumber and rosewater. Boil down by half and anoint the lips.','','Green renders white and red bryony. Neither name guarantees Tamus.','Two unlike bryony terms adjacent before a half-reduction and lip application would favor this formula over a white and black contrast.')

caption(20,'auslasser-165r','Consolida and a tentative second name.','Prunella vulgaris is a modern file identification. Consolida alone does not isolate self-heal.','At f32r a common plant-class term may need a second word to select a kind.')
shelfentry(20,'canon408-093-1','Consolida mediana, Consolida minor','Two drawings with a common heading word and different adjectives.','','No species assigned here. Compare Volubilis minor on the next view, canon408-094-1.','The word for lesser should transfer to a different plant family, the first word to another Consolida.')
book(20,'ingredients','De Vulneribus_3, PDF p. 20 rows 19–22',(646,649),'consolida major, consolida media, consolida minor','consolida major … consolida media … consolida minor … plantago','Three successive kinds in a wound list, immediately followed by plantain.','','Normalized data. Different editors associate minor with daisy, self-heal or bogbean.','Test a three-part repeated stem with three contrasting endings followed by the proposed plantain name from f25v.')
book(20,'mittel','Entries 133–134 and Brunella',(5729,5732),'Consolida minor, Brunella vs Consolida rubea siue Bistorta','Consolida minor … Brunella … Consolida rubea siue Bistorta','Fischer reports lesser Consolida for self-heal, red Consolida for bistort.','','These are editorial mappings. Green’s note 13 (green.txt L11447–11449) assigns minor to daisy. Compare no. 24.','Compare f32r and f43v for a shared name with contrasting modifiers and separately test the modifier against daisies.')
book(20,'hin-','pp. 132–133, Bugle and Prunell',(22931,23033),'Prunell, Carpenters herbe, Consolida media (also Bugle)','thickefet togither … Carpenters herbe … With wine or water … decoction of Prunell','Terminal mass of flowers. A decoction with wine or water to join wounds. Repeated rinsing of the mouth for sores and a swollen black tongue.','flower|wine|water|decoction|wounds|wash|mouth|swelling|tongue|black','Later English comparison. Bugle shares both the class name and wound treatment.','A mouth wash plus swollen tongue is a stronger discriminator than wounds alone. Verify the alternative liquids in a parallel preparation slot.')

caption(21,'m873-051-02','Inscription catalogued as germander speedwell.','Veronica chamaedrys is the catalogue assignment. The label also occurs in the germander tradition.','At f26r and f45v a shared heading would support common naming. It cannot alone distinguish Veronica from Teucrium.')
caption(21,'marciana-0103','Heading with de, form camedreos retained.','The later Elenchus assigns Teucrium Chamaedrys. Compare Morgan’s different gloss.','Unlike pede and milefolio, a borrowed name may retain its ending after a heading particle. Test against other borrowed names.')
book(21,'alph','p. 28 left column, Camedreos and Camepiteos',(2593,2602),'Camedreos, polion, serfulla minor, trisogus','serfulla minor … Foliis et floribus cum sti- … pite utimur, valet contra quartanam','Leaves and flowers with the stalk for quartan fever. Lesser forms here contrast with greater for Camepiteos.','','Germander-name control. The French account reverses the relative size. Neither identification licenses a Veronica treatment.','A leaf, flower and stalk list followed by quartan fever would favor this wording over the urinary formula in French.')
book(21,'BIU','§§302–303, Camedreos',(3795,3808),'Camedreos, quercula le greignor, camepiteos as partner','quercula le greignor … o tote la flor … ne pue[e]nt pissier … en vin et en huile et en eve salee','Called the greater. Hot and dry in degree three. Gather with flower, discard root, dry, keep one year. For difficulty passing urine cook either or both herbs in wine, oil and salt water, apply externally.','','Conditional Camedreos comparison only. Term for greater conflicts with Alphita, and the recipes cover both herbs.','Test a parallel series wine, oil, salt water against the same vehicle order in Trotula §159. It cannot identify either herb by itself.')
book(21,'BIU','§310, compare §526',(3854,3862),'Camedreos, ceste herbe','por purgier la marriz et eschaufer … laver … del nombril … cuisses … en huile','To bring on a woman’s flow and cleanse and warm the womb, cook in water, wash from navel to thighs. A powder, oil and cotton preparation follows.','','Conditional germander tradition. The same wash boundaries recur under a different herb at §526 (OCR L5677–5679).','If the two speedwell pages share only a bathing frame with other plants, prefer an instruction to a shared name.')
book(21,'alph','Iposmia, right column, and editorial note',(6855,6892),'Iposmia, yposellina, fabaria, lemeke, lemoke','Iposmia uel yposellina … aquatica est nascens in locis aquo- … foliis fabe similia … mores ualet','Aquatic herb with bean-like leaves, used for swellings.','water habitat|leaf|swelling','Mowat suggests brooklime, Veronica beccabunga. Only this possible kind is implicated.','An aquatic habitat plus a bean-leaf comparison would favor brooklime over a germander recipe.')
book(21,'Dehis','p. 169, De Veronica, cap. LIX',(11829,11879),'Veronica mas, female counterpart','Veronica mas … Amaritudinem quandam … Tumores','Two creeping kinds. Male with oblong toothed leaves versus female with round uncut leaves. Bitter and astringent, inferred hot and dry. Wounds, ulcers and swellings.','leaf|toothed|round|bitter|hot|dry|wounds|swelling','Later Latin comparison. Contrasting leaf traits belong to different kinds. Hot and dry are the writer’s inference from taste.','A male and female pairing predicts different modifiers even with a shared name. If both describe toothed leaves this particular opposition fails.')

book(22,'mittel','p. 212, Astrantia and previous entry',(12426,12439),'astricum, astricia, astrenze, astriz, groß sanickel','Astrantia maior, ist die astricum bzw. astricia … astrenze, astriz, groß sanickel','The greater sanicle name is assigned to Astrantia. The stomach and wound references before it concern Sanicula.','','No secure treatment of Astrantia here. Even astricum also appears under Imperatoria.','For f34r test a productive greater modifier against a simple name. A generic wound term cannot confirm masterwort.')
book(22,'mittel','Glossary, Imperatoria ostruthium',(15544,15549),'astricum, astritia, astrens, astrenze, astriz, meisterwurz, perkwurz','astricum, astritia … astrenze, astriz … meisterwurz, perkwurz','A second plant shares the Latin and German names.','','The explicit meisterwurz mapping is to Imperatoria, not securely to Astrantia.','If the proposed name occurs with more than one umbellifer, test a broad category before inferring identity.')
caption(22,'marciana-0463','Scabious, the comparison cited for f34r.','The cited Marciana plate supplies a rival only. Its caption provides no evidence for an Astrantia name.','A form matching independently identified scabious would count against the masterwort hypothesis.')
book(22,'hin-','p. 400, masterwort, names and virtues',(50448,50468),'Aſterantium, Imperatoria','Aſterantium … The roote thereot dronken in wine','The later Imperatoria entry puts the root in the hot and dry third degree and mentions poison, wine and a pounded application for swellings.','','Control for a false transfer from a later masterwort. Astrantia is unresolved.','A poison treatment plus root in wine should trigger a check of the Imperatoria rival rather than count as evidence for Astrantia.')

caption(23,'m873-035-02','Latin headword in isolation.','Catalogue name, not a modern species determination.','Compare the form with the recipe occurrence bistorte before a quantity in LJS 236.')
shelfentry(23,'ljs419-056-1','Erba bistorta, la sua radice','Root, belly and stomach pain, pound with wine, then a woman with mal de madre, a womb complaint.','root|pain|stomach|pound|wine|womb','The drawing interrupts the text. Do not extend the wine preparation to the womb clause.','At f43v test two adjacent complaint constructions. The second may introduce a patient rather than repeat a plant.')
book(23,'BIU','§§175–177, Bistorte',(2636,2648),'Bistorte, de bistorte','Bistorte est froide et seiche … Contra vomite de feblece … l’aubun d’uef … confite o le jus de plantain','Cold and dry, degree expressly undetermined. For vomiting from weakness mix powder with egg white, cook and eat. For dysentery mix the powder with plantain juice.','cold|dry|vomiting|powder|egg white|mix|cook|dysentery|plantain|juice','Bistort is explicit in §176. §177 carries the powder over by context. OCR garbles part of that clause.','Two consecutive powder frames should exchange egg white for juice. Compare the reverse ingredient order in §498.')
book(23,'BIU','§§178–181, Bistorte then Bdellium',(2650,2681),'Bistorte, jus de bistorte','Por restreindre nature … en eve de pluie … Por aider à concevoir … demie livre dou jus de bistorte et demie livre … eve rose … autre tel baign','To restrain a woman’s nature, cook in rainwater and have her enter to the waist. For conception make an electuary with half a pound of bistort juice and half a pound of aromatic spice powder, some rosewater and the earlier bath.','rainwater|cook|bath|conception|electuary|half|pound|juice|powder|spices|rose water','Waist reading is imperfect in OCR. Nature may denote a woman’s flow or genital parts. Bdellium also aids conception in §181.','Expect two adjacent equal half-pound measures and a reference back to the bath. A generic conception phrase also fits the next herb.')
book(23,'alph','p. 23, Bistorta',(2120,2123),'Bistorta, French Bistorte','Bistorta virtutem habet constringendi … et valet … ad concipiendum','Astringent and strengthening, useful for conception.','conception|astringent','Shared medical vocabulary with the French herbal. Treat possible source overlap as one tradition for testing.','An astringency-plus-conception sequence without amounts would fit this short gloss better than the full French recipe.')
shelfentry(23,'ljs236-092-1','bistorte, likely genitive in the list','A conception electuary. Dates one pound. Hypericon two drachms, nutmeg and cinnamon one each. Later galangal two, ginger one, bistort one, then sugar and honey.','conception|electuary|one|two|pound|drachm|dates|cinnamon|ginger|sugar|honey','Local reading with uncertain word and sugar fraction. Bistorte may look like French Bistorte without having the same syntactic role.','Unlike the French pair of equal half pounds, expect a run of one and two after the same unit, including consecutive single amounts near the end.')
book(23,'leech','VI.1–2, p. 97',(12488,12502),'viperina, adder wort in translation','another name adder wort … For bite of adder … mix with wine … called April','A bitterish herb of water and arable ground. Pound and mix with wine to drink for adder bite. Gather in April.','','Cockayne’s assignment to bistort is editorial. A snake name alone is inconclusive.','A collection month plus snakebite and wine would favor this rival over the conception formulas.')

book(24,'mittel','Menyanthes trifoliata, Agilon reference',(15793,15794),'consolida minor','Menyanthes … trifoliata L. consolida minor (Agilon)','A proposed medieval name for bogbean.','','No securely identifiable treatment of bogbean recovered. The same synthesis uses this name for Brunella, and Green for daisy.','Test whether f30r and f32r share the two-word class name and whether either component also occurs with daisies.')
book(24,'mittel','Gart der Gesundheit no. 397',(5392,5392),'Trifolium, klee','Trifolium klee Trifolium pratense, T. repens und Menyanthes trifoliata','Fischer includes two clovers and bogbean under one entry.','','A broad editorial grouping rather than a labelled bogbean plate.','A name shared with a clover-like drawing may describe three leaves. Test against other three-part leaf drawings before assigning a species.')
book(24,'desp','III.113, Triphyllon',(19932,19946),'Triphyllon, Menyanthes, Trifolium acutum, odoratum','Andere Menyanthes … drei an jedem Trieb … vom Samen 3 Drachmen … 4 Drachmen','Three leaves per shoot and a changing smell. Seed and leaves in water for several complaints including suppressed urine. Three drachms of seed versus four of leaves.','','A homonym control only. The bituminous-smelling plant is not a secure Menyanthes trifoliata.','If a shared three-leaf name is proposed, require paired 3 and 4 doses with different parts to support this text specifically.')
book(24,'leech','Charms, p. 399, agricultural rite',(29173,29190),'buckbean(?) in translation','except the buckbean(?) only','The uncertainly identified herb is expressly excluded from the mixture for a field.','','Negative control. No medicinal use or ingredient combination follows from the surrounding list.','Do not count neighboring oil, milk or honey as positive associations. An exclusion marker would reverse the interpretation.')

caption(25,'trento1591-035r','Lance-shaped name or dog’s tongue.','Riva’s reported spelling, p. 146, PDF p. 14. No located plate here. Dog’s tongue overlaps the competing identification.','At f25v a tongue name alone cannot decide between plantain and hound’s tongue. Test for a modifier or paired leaf shapes.')
book(25,'alph','Plantago maior and minor',(10788,10797),'Plantago maior, lingua agni, planteyne, weybred[e] vs Plantago minor, lancelata, launcele, ribbewort','lingua agni … Plantago minor … gal. launcele … ribbe- … wort','The lamb’s tongue gloss belongs to greater plantain. Lesser has a lance name, French launcele and English ribbewort.','','The two species may have wholly different vernacular names. Compare dog’s tongue in Trento.','A pair of names with only greater and lesser changing would favor the Latin classification. A lance epithet favors ribwort over greater plantain.')
book(25,'deviri','Plantago, vv. 196–210',(2625,2640),'Plantago, Plantaginis (genitive), lanceolatam (accusative)','Plantaginis huius … Sunt geminae species … quam vulgo lanceolatam … cum melle … Cum sale','Two kinds. Lesser so called because leaves rise pointed like a lance. Cooling and drying in degree three. Apply with honey for wounds, cook with salt and vinegar to restrain loose bowels.','two|leaf|pointed|cold|dry|third degree|honey|wounds|salt|vinegar|cook|diarrhoea','Verse 203 has damaged OCR. Do not infer the stronger kind from the corrupted word.','Expect two kinds and a lance comparison before degree and remedies. A dog’s tongue without a kind contrast would be weaker.')
book(25,'deviri','Plantago, vv. 229–243',(2685,2723),'Radices eius, Vini tres cyathos','Succus cum lana matrici subditus eius … Radices eius tres contere … Vini tres cyathos … Bis binae quoque quartanis','Juice on wool applied to the womb checks excessive bleeding. Later crush three roots, add three cups of wine and the same water for tertian fever before shivering. For quartan use twice two and as many cups.','juice|wool|womb|check bleeding|root|crush|three|cup|wine|water|four|drink|fever','At vv. 242–243 the preceding claims extend to lesser plantain with diminished strength. The four is expressed as twice two.','Require linked changes in root count, liquid amount and fever interval. A single frequent token meaning three cannot explain both fever regimens.')
book(25,'deviri','Plantago, vv. 244–261',(2724,2751),'succus, succum, succo, sperma','Ante duas horas quartanae … succum biberit … Eius potatum depellit sperma secundas','Two hours before a quartan fever chill drink juice. The seed taken in drink expels the afterbirth. Juice with raisin wine for bladder troubles.','juice|drink|two|hour|fever|seed|expel afterbirth|wine|bladder','The afterbirth belongs to seed, not the preceding juice. The action differs from checking blood with wool.','A proposed ingredient noun should alternate between juice and seed with different effects but a shared drinking construction.')
book(25,'green','Liber de sinthomatibus mulierum §§34–39, pp. 82–83',(3961,3972),'radix plantaginis, succus plantaginis','radix plantaginis … Iniciatur succus plantaginis … per pessarium … succus semperuiue … Succus etiam peritarie','For excess menses, root boiled with barley decoction. Plantain juice by pessary, houseleek juice drunk with white wine, pellitory juice with wine, then another juice applied to the belly.','root|barley|boil|juice|pessary|excessive menstruation','The repeated juice frame changes ingredients and routes. Green translates great plantain. Do not automatically extend it to ribwort.','Look for four nearby juice frames. The middle two should share wine and drinking. The first should share the plant name with a root phrase.')
book(25,'BIU','§498, p. 89, fol. 33d',(5477,5480),'jus de plantain, poldre de bistorte','Contra le decorrement de nature de feme … Prenez jus de plantain et metez enz la poldre de bis- … torte et metez par desoz','Against a woman’s discharge, put bistort powder into plantain juice and apply below. Rub the hematite stone in the juice.','juice|bistort|powder|apply|discharge','Generic plantain. The two ingredients also occur in §177 for dysentery in reversed order. Discharge is broader than menstruation.','The same two paired terms should survive reversal of their order. Compare §§176–177, where the liquid partner changes.')

caption(26,'auslasser-215r','Possible German wound-herb name.','Silene dioica comes from a modern filename. A doubtful descriptive label establishes no treatment.','For f8v compare any wound term with nos. 18 and 20 before proposing that it names campion.')
book(26,'hin-','Wild campions, pp. 159–160',(27820,28176),'white wilde Campion, purple wilde Campion, redde wilde Campions','The white wilde Campion … The floures be redde … the wilde Campions … hoate and cholerique humors','Wild white and red forms differ in height and root length. The seed at two drachms is said to purge hot choleric humours, the herb to counter scorpion stings.','white|red|flower|root|seed|two|drachm|purge|scorpion sting','Later comparison. OCR damaged. Compare the wild Lychnis treatment in Dioscorides III.105, probably shared tradition.','Look for paired colour terms followed by a seed dose and sting remedy rather than a generic wound application.')
book(26,'desp','IV.28, Okimoeides',(22397,22413),'Okimoeides, Ocimastrum','Kapseln wie das Bilsenkraut … Der Same, in … Wein getrunken … mit Myrrhe und … Pfeffer','Capsules like henbane with black seeds like black cumin. Seed drunk in wine for snake bites or with myrrh and pepper for sciatica.','','Berendes reports both Saponaria and Silene proposals. This single passage cannot separate the main contenders at f8v.','Test a seed term shared with f29v and two contrasting preparations. Even a match would not select campion over soapwort.')
book(26,'green','De curis mulierum §159, glossary cauliculus agrestis',(6274,6279),'cauliculum agrestem, glossary cauliculus agrestis','cauliculum agres- … tem … tercia pars sit uinum … tercia oleum … aqua marina uel aqua salsa','For a bladder-neck stone, one plant among eight in a fomentation. One third wine, one third oil, one quarter sea or salt water.','','Green translates wild cabbage. Glossary alternatives (green.txt L13330–13333) include bladder campion and Peucedanum ostruthium, not Astrantia. The fractions do not sum to one.','Preserve the two equal thirds then a fourth. Test liquid order against French §303 without attributing the remedy to Silene.')

assert set(r[0] for r in rows) == set(range(13,27))
assert len(rows) == len(set(tuple(r) for r in rows))
assert all(len(r) == len(headers) and not any('\t' in str(x) or '\n' in str(x) for x in r) for r in rows)
buf = io.StringIO()
writer = csv.writer(buf,delimiter='\t',lineterminator='\n')
writer.writerow(headers)
writer.writerows(rows)
out = here/'evidence.tsv'
if '--check' in sys.argv:
    assert out.read_text() == buf.getvalue(), 'Regenerate evidence.tsv'
else:
    out.write_text(buf.getvalue())
print(f'{len(rows)} rows, {len(hashes)} verified local files, {sum(bool(r[8]) for r in rows)} property rows.')
