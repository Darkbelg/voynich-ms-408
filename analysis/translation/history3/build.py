"""Rebuild comparison rows from the local source files. No MS 408 text is read."""
import csv
import hashlib
import html
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
BASE = OUT.parents[2]
S = 'analysis/claim-review/sources/'
A = S + 'SOURCES-a-02.tsv'
M = S + 'SOURCES-commonness-a-02.tsv'
I = 'analysis/recipe-parallels/targeted/sources.tsv'
O = 'analysis/reproductive-tests/05-recipes/sources.csv'
sources = {
    'c': (A, 'loperasalernita00camugoog_djvu.txt', 'Tractatus herbarum and French herbal excerpts, ed. Giulio Camus (1886)'),
    'f': (A, 'BIUSante_pharma_032591_djvu.txt', 'Le livre des simples medecines, Paris Ste-Geneviève MS 3113, ed. P. Dorveaux (1913)'),
    'd': (A, 'despedaniosdios00pedagoog_djvu.txt', 'Dioscorides, Arzneimittellehre, German tr. J. Berendes (1902)'),
    'l': (A, 'hin-wel-all-00000417-001_djvu.txt', 'Dodoens, A niewe herball, English tr. Henry Lyte (1578)'),
    'm': (M, 'deviribusherbaru00mace_djvu.txt', 'Macer Floridus, De viribus herbarum, ed. L. Choulant (1832)'),
    'i': (I, 'G600005.html', 'Tadhg Ó Cuinn, An Irish Materia Medica, ed. and tr. M. P. S. Ó Conchubhair, CELT G600005'),
    'o': (O, 'leechdomswortcun01cock_djvu.txt', 'Old English Herbarium, Leechdoms I, English tr. T. O. Cockayne (1864)'),
}

def tables(file):
    with (BASE / file).open(encoding='utf-8-sig',newline='') as fp:
        return list(csv.DictReader(fp, delimiter=',' if file.endswith('.csv') else '\t'))

def emit(file, header, rows):
    with (OUT / file).open('w', encoding='utf-8',newline='') as fp:
        w = csv.writer(fp, delimiter='\t', lineterminator='\n')
        w.writerow(header.split())
        for row in rows:
            assert len(row) == len(header.split()), row
            w.writerow(row)

records = []
texts = {}
for key, (reg,file,book) in sources.items():
    (line,r), = [(n,r) for n,r in enumerate(tables(reg),2) if Path(r.get('path') or r['local_path']).name == file]
    path = Path(r['local_path']) if 'local_path' in r else Path(reg).parent / r['path']
    data = (BASE/path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == r['sha256']
    url = r.get('url') or r['original_url']
    s = data.decode('utf-8' if key!='i' else 'latin1')
    lines = s.split('\n')
    if key=='i':
        lines = [html.unescape(re.sub(r'<[^>]+>', '', x)) for x in lines]
    texts[key] = book,str(path),url,lines
    records.append([book,str(path),url,r.get('retrieved') or r.get('retrieved_utc') or r.get('date_retrieved'),r.get('version') or r.get('version_or_location') or 'archive.org OCR',r['sha256'],f'{reg}#L{line}'])

rows = []
rivals = []
def add(p,s,loc,ran,name,quote,gloss,props,qual,test,*,rival=False):
    book,path,url,lines = texts[s]
    text = []
    for span in ran.split(','):
        ends = list(map(int,span.split('-')))
        assert 1 <= ends[0] <= ends[-1] <= len(lines)
        text.extend(lines[ends[0]-1:ends[-1]])
    raw = ' '.join(' '.join(text).split())
    if not all(chunk in raw for chunk in quote.split(' … ')):
        raise ValueError(f'{p} {s} {ran}: {quote} missing from {raw[:400]}')
    assert all(x==x.lower()==x.strip() for x in props.split('|'))
    (rivals if rival else rows).append([p,book,f'{loc}, L{ran}',path,url,name,quote,gloss,props,qual,test])

add(27,'d','IV.106 (108)','25034-25040','Petasites','fein gestossen … gegen bösartige und krebsige Geschwüre',
    'A thick shoot bears a spreading leaf likened to a mushroom. The finely pounded leaf is applied as a poultice against malignant or cancerous ulcers.',
    'leaf|pound|apply|ulcers','German translation of an older source. The large coltsfoot name overlaps the rival.','A leaf poultice for ulcers fits this account. Inhaling smoke for a cough fits the separate coltsfoot entry.')
add(27,'d','III.116 (126)','20063-20096','Huflattich, Tusilago, Pharpharia (rival)','die Wurzel … getrunken den todten',
    'A yellow spring bloom soon disappears. The leaves go with honey on inflammations. Smoke from the dried plant or root is taken for cough. The root boiled in honey water and drunk expels a dead fetus.',
    'leaf|honey|apply|root|smoke|cough|boil|drink|expel dead fetus','Rival coltsfoot only. Do not assign these actions to Petasites.','The sequence smoke then root drink would favour coltsfoot over the IV.106 leaf poultice.',rival=True)
add(28,'f','§§634–639, incl. f.41b','6460-6485','Lupins, lupins amers','Contra les vers. Prenez la farine des lupins amers … o le jus de l’aluisne',
    'Bitter lupins are used medicinally. Soaking makes others sweet. Against worms give the flour with honey or apply powder with wormwood juice and a little aloe to the belly. A later flour preparation uses leek juice for the ears.',
    'bitter|water|flour|worms|honey|powder|wormwood|juice|apply|ear','French Circa instans tradition. Bitter and sweet need not mean different species.','Test the powder and juice alternative for a wormwood form from plant 52. The honey version should lack it.')
add(28,'o','CXII, p.227','19899-19914','lupinus montanus, lupinus','drink in vinegar, one full draught … lupinus, and wormwood',
    'For tapeworms about the navel give pounded lupin in vinegar. For a child, pound lupin with wormwood and apply to the navel.',
    'worms|pound|drink|vinegar|child|wormwood|apply','The editor questions the pictures. Shares inherited materia medica with other herbals.','Compare the external wormwood combination across witnesses, as distinct from the varying flour and vinegar options.')
add(28,'d','II.132–133','12348-12372','Lupinus, Brechu','mit Myrrhe und Honig im Zäpfchen … und den Fötus aus',
    'A decoction with myrrh and honey in a pessary brings on menses and expels the fetus. Later the root boiled with water and drunk promotes urination. The smaller wild type is assigned the same action.',
    'honey|myrrh|pessary|bring on menstruation|expel fetus|root|boil|water|drink|urination','No claim that the fetus is dead. Earlier in the same chapter honey also goes with flour against worms.','A menstrual reading should track the pessary or myrrh clause separately from honey and flour.')
add(29,'d','IV.188 (191)','27735-27755','Herba Mercurialis, Parthenion','wie Hoden … nach der Menstruation … die Erzeugung eines Knaben',
    'The text calls clustered fruit female and paired round bodies like testicles male. Both purge. The author suggests that drinking pounded leaves or inserting them after menstruation favours conceiving a girl with the female plant and a boy with the male.',
    'fruit|male|female|purge|leaf|pound|drink|menstruation|conception|girl|boy','Historical sex names only. The timing most clearly modifies insertion. The text marks the claim as uncertain.','A sex-selection account predicts a paired description and a second pair of outcomes in the same order. A bowel remedy alone lacks that pattern.')
add(29,'i','§191, Irish and translation','2147,6910-6913','Mercurialis, mercurial','Sugh na luibhe so da tobairt omh maille re siucra … When it is boiled, it loses the laxative virtue.',
    'Raw juice with sugar purges. Boiling is said to remove the laxative effect. Next come a fat-based chest salve, meat and soup before a purgative, and later a water decoction with lard, honey and salt given as a clyster.',
    'juice|raw|sugar|purge|boil|ointment|cough|water|honey|salt|clyster','Annual mercury is the translator’s identification. Different preparations have different actions.','Expect a reversal near raw and boiled forms. A single positive claim for boiled juice as an oral purge would disagree.')
add(29,'f','§606 and editorial nn.3–4','6269-6274,6300-6307','Lynothis, Linochis, mercure (editor citing French parallels)','Feites clystere del jus de ceste herbe ovec huile et ovec miel.',
    'Use with meat to loosen. Make a clyster of the juice with oil and honey.',
    'juice|oil|honey|clyster','Corrupt name in the edited witness. Attribution rests on Dorveaux’s note. Shared Salernitan tradition with Ó Cuinn.','Compare clyster plus honey across §191 and §606, with oil varying against lard.')
add(30,'f','§§1057–1058','9962-9974','Semperviva, jusbarbe','Ele est froide el quart degré, et seche el segont. … le jus de ceste herbe et aissil et verjus',
    'Always green, cold in the fourth degree and dry in the second. Use green. For heat of the spleen mix juice with vinegar and verjuice, soak a cloth and lay it on.',
    'green|cold|dry|four|two|juice|vinegar|mix|cloth|apply|spleen','Fourth and second recur in Irish §55 but §157 gives third and second.','Prefer paired grades followed by juice and an application over equating the two numbers to doses.')
add(30,'i','§55','1378-1382,6198-6200','Barba Iouis, semperuiua, teneagal','foiridh sugh na luibhe so imurcaid na fola mista … put in the vagina on wool',
    'Cold in the fourth and dry in the second. Pottage with plantain juice, cow’s milk and wheat flour for flux of the abdomen precedes juice on wool for excessive menstruation.',
    'cold|dry|four|two|juice|plantain|milk|flour|wool|excessive menstruation','Two indications and two routes. Do not extend the milk and flour to the wool preparation.','Compare a plantain term from plant 25 in the pottage, and a distinct bleeding expression in the final clause.')
add(30,'i','§157','1952,6721','Iouis barba, teineagul','Sug na luibhe so da cur bog sa cluais … half a quart of the juice of houseleek',
    'Cold in the third and dry in the second. Warm juice in the ear for deafness. Then equal half-quarts of houseleek juice, sorrel juice and vinegar, with powders. Boil away a quarter, clarify with honey and egg white, keep in tin.',
    'cold|dry|three|two|juice|ear|half|equal parts|sorrel|vinegar|powder|boil|honey|store','A second heading in one work reverses the order of Barba Iouis. The second juice quantity is anaphoric.','Look for two half measures with a same-amount reference between. A sorrel form from plant 55 should occur in the mixture.')
add(31,'o','CXI.1–3, p.225','19788-19803','carduus silvaticus, wood or wild thistle','sweetened vinegar … when first the sun upgoeth … when the moon is in Capricorn',
    'A wayside or meadow plant. Give the tender green upper head in sweetened vinegar for stomach pain. The next instruction is to gather at sunrise with the Moon in Capricorn and carry against evil.',
    'head|green|vinegar|stomach|pain|morning|sun|moon|capricorn|collection','The timing belongs to carrying the plant. No reproductive indication in this instruction. Species uncertain.','Test a proposed lunar sign with gathering and sunrise after a distinct stomach remedy. Moon alone does not distinguish collection from conception.')
add(32,'c','§437, f.CXXIX','6419-6422','Serpentaria, colubraria, dracuntea, Serpentine, colubrine, draguntee','Serpentaria … colubraria et dracuntea, idem est. … couleur de couleuvre',
    'Three names equated. The French account explains one by a stem the colour of a snake.',
    'stalk|colour','Words within one Latin and French comparison. The snake association need not refer to an antidote.','A name list with a stalk description fits a naming passage. Require preparation and administration before inferring snakebite.')
add(32,'o','XV.2–3, p.109','13163-13171','dracontium','dracontium, with wine, and warm it … pound them with lard … which is called July',
    'Warm roots in wine and give to drink against snake poison. For broken bones pound roots with lard as a poultice. The month for digging is July.',
    'root|wine|warm|drink|poison|pound|lard|poultice|month|july|collection','The two root remedies have different routes. Collection month is explicit.','Predict a recurring root term with wine then lard. July would distinguish this instruction from the thistle’s lunar sign.')
add(32,'m','vv.1728–1730, 1732–1737','6232-6235,6265-6270','Dragonteam, Colubrina','Colubrina vocatur … Morsibus illarum cum vino sumpta medetur.',
    'Speckled like a snake. Smearing with crushed root is said to ward off serpents. Taken with wine it treats their bites. Next, seed juice with oil in the ears for pain.',
    'root|pound|apply|wine|snakebite|seed|juice|oil|ear|pain','Dragonteam is an inflected form. Wine is shared with the Old English account.','If the second part is earache it should share ear and juice with other ear remedies, while the first has wine.')
add(32,'m','vv.1745–1752','6278-6285','Dragontea','granis ter denis seminis … Pulvis radicis eius cum melle iugatus … Tussim compescit sumptus',
    'Thirty seeds in sour drink for sight. Smelling the fading flower in pregnancy or inserting crushed root is said to cause expulsion. The next prescription uses powdered root and honey for cough, catarrh and spitting blood.',
    'thirty|seed|eye|flower|smell|pregnancy|root|pound|powder|honey|cough|bleeding','Abortum is ambiguous about the condition of the fetus. The powder and honey are for cough.','The powder and honey phrase predicts a match with plant 39. The cough expression alone may also match poppy v.1059.')
add(33,'d','III.21 (24)','16160-16209','Mannstreu, Erynge, Eryneris','auch blau gefunden werden … aussen schwarz, innen weiss … den Harn und die Menstruation',
    'Sharp spines surround small heads, sometimes said to be blue. The fragrant root is black outside and white inside. A drink promotes urination and menstruation. Wine accompanies a remedy for bites or poison. Carrot seed and a drachm follow.',
    'head|blue|root|black|white|smell|drink|urination|bring on menstruation|wine|poison|seed|one|drachm','The translator considers several Eryngium species. The description includes colours other than blue.','Expect opposed colours attached to one root before medical uses, unlike a dew or wetness description for sundew.')
add(33,'i','§287, first preparation','2638,7375-7378','Yringi, socacul, cuilinn traga, diaeringe','Premh na luibhe so da bearbadh ar uisce … a mbrisidh co min a moirtel … diaeringe',
    'Boil root in water. Shape into small discs, pound in a mortar, boil in skimmed honey until thick and add spice powders including ginger, cinnamon, dill seed and anise. The electuary takes its name from eryngo.',
    'root|boil|water|pound|honey|powder|seed|electuary','Irish sea holly need not be the same species as a field eryngo. This first preparation precedes a drink.','A derived medicine name may repeat part of an opening herb name after the spices. A drink-only account would not predict this.')
add(33,'i','§287, second preparation, ff.105a3–105b1','2638,2642,7378','Yringi, socacul, cuilinn traga. egrime is an additional ingredient','prema feinel & persille & egrime … pudur sil feineil & persilli & egrime … ullmaigid chum na geneamhna',
    'A handful of sea holly roots, then roots of fennel, parsley, burnet and more. Boil equal amounts in wort or eight parts water to one honey. Add powdered seeds of fennel, parsley, burnet and more. Boil away a quarter, strain, clarify and add liquorice and yeast. Morning and bedtime drink for kidneys, conception, womb, liver, spleen, desire and digestion.',
    'root|handful|equal parts|boil|water|honey|eight|one|powder|seed|strain|liquorice|drink|morning|kidney|conception|womb|sexual desire',
    'A compound. The effects apply to the drink. Ó Conchubhair renders egrime as burnet. This form is distinct from the final foreign burnet.','A parallel-list hypothesis predicts a changed part term before three names in stable order with small spelling changes, then different continuations.')
add(34,'o','LII, pp.25, 155–157','8223-8234,15860-15876,15939-15945','hymele. Hair moss and hop trefoil are editorial alternatives','Now believed hair moss … another name hymele … nine pepper corns and nine grains of coriander seed … the bath',
    'Old house sites and damp places, bristly shoots. For internal pain pound leaves with nine peppercorns and nine grains of coriander, to drink in wine when going to the bath. Hair growth is a separate claim.',
    'leaf|pain|pound|nine|seed|wine|drink|bath|hair','Highly uncertain. The editor’s note favours hair moss in the description but also gives a trefoil identification from pictures. No secure species-level link.','Test repeated equal counts before two spices with wine and a bath. The source does not describe bathing in this drink.')
add(34,'l','Mosses, third kind, pp.410–415','70676-70693,70973-70979,71078','Goldylockes, Polytrichon, Polytrichon doré','Goldylockes, Polytrichon … other little bare ſtẽ mes … Polytrichon doré',
    'The third kind has small slender growth and sends up small bare stems with bodies at the top. Lyte’s text questions its identification with the Apuleian plant and says it is unused medicinally.',
    'stalk','Late OCR. Excludes the adjacent tree moss wash and lungwort powder from this comparison. Secure medieval moss remedy still missing.','A term for a bare stalk or small tip is preferable to importing a medicinal wash from the first kind.')
add(35,'c','§362, f.CXIV, nn.5–7','5553-5559,5576-5582','Persicaria, sanguinariam, Persicaire, currago, currage, curaige, curraige, sanguinaire','similatur folia persicci … Alii vocant eam sanguinariam.',
    'Peach-like leaves, wet habitat and a blood name. The object of the rubbing effect is missing in French and supplied by the editor.',
    'leaf|wet habitat','Camus proposes water pepper, Polygonum Hydropiper. Name does not establish a spotted species or an action on bleeding.','Look for a comparison with peach leaves. A blood-related name cannot predict whether bleeding is brought on or stopped.')
add(35,'l','Arsesmart, following Water Pepper','108530-108559,108622-108639','Perſicaria','with blackiſh {pottes inthe middle … in Latine Perſicaria',
    'Dark spots in the middle of the leaves and little perceptible taste distinguish it from water pepper. Pounded herb or juice on fresh wounds.',
    'leaf|black|pound|juice|apply|wounds','Late English translation, damaged OCR. The preceding water pepper has a different taste and preparation.','A positive dark leaf mark with bland taste separates this account from the peppery alternative. Hawkweed predicts long hairs instead.')
add(35,'c','§368 f.CXV, n.2','5659-5666,5691','Pilosella, Pilloselle, pelluete (rival)','habet pilos longos … extenditur super terram',
    'Leaves about a finger long carry long hairs. The plant spreads along the ground.',
    'leaf|hair','Hawkweed, assigned by Camus to Hieracium.','Length and long hairs support this rival, a single middle spot supports the later Persicaria distinction.',rival=True)
add(35,'f','§52','1557-1564','culrage, persicaire','Aus effanz … jus d’aluisne et de persicaire … empiastre sor le nombril',
    'Against worms, a child unable to take the previous remedy gets an external navel plaster with ammoniacum, wormwood and persicaria juices and vinegar.',
    'worms|child|juice|wormwood|vinegar|apply','Persicaire may be water pepper. This is a counterexample to identifying lupin from wormwood and navel alone.','A shared child and navel formula could vary the ingredient between this and lupin CXII. Check for additional vinegar or juice language here.',rival=True)
add(36,'c','§369 f.CXIV n.3, §450 f.CXXXIII nn.4–5','5668-5672,5693-5695,6593-6595,6609-6611,6617-6619','Pimpinella, Pimpenelle, pipernelle, pinpernelle, pipinella. Compared with Sorbastrella, sorbastella','pipinella pilos, sorbastella est sine pilis',
    'Both at mountain feet. A verse contrasts hairy pipinella with hairless sorbastella. French specifies hairs against the stalk.',
    'hair|stalk','Camus sees burnet in the miniatures but questions the prose identification in §369, proposing Trinia or burnet saxifrage.','A paired description predicts a repeated hair expression with a negative member. Two positive medicinal actions would support a different analysis.')
add(36,'c','Glossary appended to Tractatus herbarum, entry Pimpinella','7300-7306,7453-7454','Pimpinella, sanguisorbula, sorbastella','Pimpinella i. sanguisorbula vel sorbastella.',
    'The glossary equates three names, including two distinguished by the verse in §450.',
    '','The glossary and main text are related evidence and conflict. Pavia 0183 also has three related labels in the register.','Compare an explanatory or alternative-name frame with dragontea §437, which also has three names.')
add(36,'i','§224, f.95a3, compare §65','1421,2319,5186-5190,6233,7074','Pibinella, eigrim. Separate Burneta, lus creidhe','A bearbadh cona premhaibh & cona sil ar fin & coiscid loscad an fuail.',
    'Hot and dry in the third degree. Boil the herb with its roots and seed in wine for burning urination. Then finely pound roots with cream for a plaster on swollen glands.',
    'hot|dry|three|root|seed|boil|wine|urination|pound|apply|swelling','The translator identifies Pibinella as burnet, Burneta as burnet saxifrage. The plant behind Pibinella remains uncertain.','A root expression should recur after a root and seed pair, followed by a cream plaster. Compare root in wine with burdock §56.')
add(36,'i','§§77 and 90, ingredient forms only','1516,1580,6322-6325,6382','sil eigrime, premha egrime','sil eigrime … barr mercuirial … premha egrime & chuilinn dumac',
    'In §77 burnet seed with gromwell and tutsan leaves is pounded with lard for the kidneys. In §90 mercury tops precede burnet and sea holly roots in a longer equal-parts drink with honey and yeast.',
    'seed|leaf|pound|lard|kidney|root|equal parts|boil|honey|drink','Compound recipes, distinct from §224. §90 has ox-eye daisy. Do not equate that with the Bellis proposal by name alone.','Test a proposed part term in both seed and root frames. The root drink predicts a repeated neighbour from plant 33, the seed plaster does not.')
add(36,'l','Burnet, Names and Vertues','23881-23882,23997-24008,24065-24091','Pimpinella maior, Pimpinella minor, Bipennula, Pampinula, Pimpinell, Burnet','Pimpinella maior. Pimpinella minor. … made into pouder, and dronke with wine or water … to ſtanche bleeding',
    'Wild great and garden small kinds. A drink of the decoction or powder with wine or water for bloody fluxes including women’s flow. Also external wound applications.',
    'wild|garden|powder|wine|water|drink|bleeding|wounds|apply','Later account and noisy OCR. Opposes Ó Cuinn’s emphasis on urinary difficulty.','A shared name with changing size or habitat is possible. Bleeding vocabulary, more than wine alone, would favour the later account.')
add(37,'l','Water Creſſes, ch.LX, pp.624–626','107364-107384,107401-107402,107581-107582','Sifymbriumalterum cardamine (OCR), lesser watercress','Sifymbriumalterum cardamine … in the euening … in the morning',
    'The smaller watercress first has round leaves, then leaves compared to rocket, pale flowers and little pods. Applied in the evening and removed in the morning for facial spots or freckles.',
    'leaf|flower|face|apply|evening|morning','Only a later comparator. No secure medieval prescription for this Cardamine identification found. Auslasser 199r has a modern taxon in the local register but no transcribed label.','A time pair with external application and removal is more specific than the rocket-like leaves. Reserve the morning term for a separate timed treatment.')
add(38,'c','§60, f.XXVIII','1960-1969','Bardana, lapa inversa, lappa maior, bardane, grant lape, gleteron','Habens magna folia et florem purpureum … semence noire et longue.',
    'Ditches, large leaves, purple flower in Latin or red in French, long black seed.',
    'leaf|flower|purple|red|seed|black','Colour words differ in the two versions. The smaller lappa is listed separately.','A greater or lesser name alone is ambiguous. A positive coloured flower contrasts with §263.')
add(38,'c','§263, f.LXXXVI, n.1','4365-4374,4390-4396','Lappacioli, lappa minor, Lapaceola (rival)','non producit florem, sed habet lapa ad modum bardane',
    'The smaller lappa has coltsfoot-like leaves and burrs like bardana, but the account denies it flowers.',
    'leaf','Cocklebur is the editor’s proposal.','The negative flower claim and comparison to bardana distinguish the rival even if both share a lappa form.',rival=True)
add(38,'i','§56, f.62b2','1384,6202-6205','Bardana, lapa, meacan tua','A prema so da bearbadh ar fin & foiridh disinteria. Premha na luibhe so da bearbadh ar fin & foirigh na cloca fuail.',
    'Root and juice for poison, teeth and spitting blood. Two consecutive root-in-wine remedies change from dysentery to urinary stones. Then pound base and top with lard for boils.',
    'root|juice|poison|bleeding|boil|wine|dysentery|urinary stones|pound|lard|boils','The English translation repeats the full conditional. The Irish varies the start and the help verb as well as the indication.','Look for repeated interior preparation with changing targets, then a different fat preparation. Compare root in wine with Pibinella §224.')
add(38,'o','CXXXIV.1–3','21229-21245','actium','seed like a thistle … smaller, and red in colour … four penny weight … old wounds',
    'Large gourd-like leaves and red thistle-like seed. For blood and pus pound four pennyweight of seed with pine kernels to swallow. Poultice for joints and old wounds.',
    'leaf|seed|red|four|pound|poultice|wounds','Burdock is an editorial attribution already noted by the local burdock study. Seed in this account and red flower in Camus are different descriptions.','A number with seed and swallowing separates this description from the two root drinks in §56.')
add(39,'m','vv.1489–1500','5630-5641','Enula, Elnam, Eleniumque','menstrua purgat … movet urinam, depellit abortum … Eius radicum pulvis cum melle voratus … Tussim compescit',
    'The decoction clears menses, moves urine and expels an abortus. Leaves cooked with wine are wrapped around the kidneys. Swallowed root powder with honey checks cough and helps difficult breathing.',
    'boil|menstruation|urination|leaf|wine|kidney|root|powder|honey|cough|breathing difficulties','Abortum does not establish whether death precedes expulsion. The Irish edition quotes related Latin verses at lines 4204–4209.','Compare the powder, root, honey and cough sequence with plant 32. The order of root and powder is reversed in Latin.')
add(39,'f','§§443–447, incl. f.30a','4995-5024','Enula, enula champestre','de cortil et champestres … la poldre de ceste racine, et faites bolir en vin',
    'The field kind is stronger than the garden kind. Collect root in early summer, sun-dry and keep two or three years. For a cold cough boil cinnamon powder and root powder in wine. A separate leaf preparation uses equal wine and oil.',
    'root|summer|dry|store|two|three|powder|cinnamon|boil|wine|cough|leaf|equal parts|oil','French Circa instans. The cough liquid differs from Macer and Ó Cuinn.','A cough expression could recur with wine replacing honey. A duration candidate should allow two or three years here.')
add(39,'i','§115, f.75b2','1729,4198-4210,6521-6524','Elena campana, eillin','Premha na luibhi cetna da tirmugadh a tosach an tsamraigh … drink a spoonful fasting in the morning and also before going to bed',
    'Boiling in wine or ale is linked to menstruation, abortion and urine. For cough boil root powder in honey until thick and give a spoonful morning and bedtime. Early summer dried roots retain power for a year.',
    'boil|wine|bring on menstruation|abortion|urination|root|powder|honey|cough|spoonful|morning|summer|dry|one|year','English editor’s rendering of abortion. The edition compares both Circa instans and Macer. This is not an independent vote for either.','A morning and bedtime frame predicts a counterpart in §287 but a spoonful differs from the longer compound drink.')
add(40,'c','§91, f.XLVIII','2314-2323','Calendula, soussicle, kalendule','mulieres ponunt in ortis ad faciendum coronam … omni mense gerit florem.',
    'Women put it in gardens for wreaths. Yellow to reddish blooms and flowering each month explain its name.',
    'woman|garden|flower|yellow|red|month','The proposed blue rays are a real colour mismatch. Women and month describe garlands and flowering here.','A month expression next to flowers need not be menstrual. Test recurrence with other seasonal plant descriptions before assigning reproductive meaning.')
add(40,'i','§249','2452,7205-7208','Sol secium, sbonsa solis, ?eliotropia, sicorea, ingcuba, uerucaria, rudus','the flower of this herb be drunk in water for nine days',
    'Fresh herb against poisons. A plaster for a mad dog bite, drink in wine or ale for liver and spleen, plaster for warts, flower drunk in water for nine days for jaundice.',
    'poison|apply|wine|drink|liver|spleen|warts|flower|water|nine|day|jaundice','Marigold is the translator’s identification. The long sun-name list need not denote Calendula consistently.','A nine-day flower drink predicts a distinct duration from the monthly blooming of Calendula §91. Compare jaundice with §112.')
add(41,'i','§112','1715,6510','Edera terrestris, eigheann talman','clamhan lin oiread da gach ni … fin finn … scailid mola matrisis … togairmig an fuil mista & scailid mola matrisis',
    'Hot and dry. Equal parts ground ivy and flax dodder boiled in white wine for a woman to drink to release a womb mass. A plaster with wine tartar over the womb brings on menstruation and releases the same mass. Then a lard plaster for joints and hazelnut shell fomentation for jaundice.',
    'hot|dry|equal parts|boil|wine|drink|woman|womb|apply|bring on menstruation|lard|jaundice','The Latin diagnostic term mola matricis does not establish pregnancy. The second release phrase is identical in Irish.','Two unlike preparations predict the same closing result. A third plaster shares the route but shifts to joints, separating route from result.')


add(31,'o','XXVI.1–3','14002-14018','wolfs comb (teasel alternative)','equally much by weight … five spoonsfull … three spoons (full) … children one',
    'Juice in wine for liver trouble or warm water for fever. For water sickness four herbs in equal weights are pounded and given in wine. Young men get five spoonfuls, younger people, the sick and women three, little children one.',
    'juice|wine|water|fever|equal parts|powder|urination|five|three|one|spoonful|woman|child','Teasel is editorial, also a working proposal at plant 45. The final dose omits the unit.','A declining five, three, one pattern with an optional unit would favour this recipe over the thistle’s stomach and collection pair.',rival=True)
add(31,'d','III.11 (13)','15861-15879','Karde, Chameileon, Bad der Venus, Venusdistel (teasel alternative)','um die Knoten bilden die Blätter Höhlungen … Seine Wurzel mit Wein gekocht und gestossen',
    'Two leaves per joint make hollows to collect dew and rain. Root boiled in wine and pounded to ointment consistency for fissures and fistulas is kept in a metal box. Worms from the head tied on in a pouch for quartan fever.',
    'leaf|two|water|head|root|wine|boil|pound|ointment|store|worms|fever','A bath is in the name, water in the leaf hollows. Neither establishes a medicinal bath.','A storage instruction after the root preparation and a pouch for fever distinguish the teasel account.',rival=True)
add(37,'m','vv.1016–1025 and 1030–1036','4567-4579,4612-4621','Erucam, Euzomonque (rocket alternative)','Emundare cutem maculis cum melle iugatam … lentigine reddere vultus … Euzomonque … Erucam',
    'Honey with the herb for marks on the skin and freckles on the face. Boiled crushed root for broken bones and pounded seed in wine for poisonous bites. The discussion of desire is followed by lettuce.',
    'honey|face|root|boil|pound|seed|wine|poison|sexual desire','Inflected forms. Faces and freckles also appear in Lyte’s later small watercress account.','A claim for freckles cannot distinguish the two. Compare timed removal with honey and the next root treatment.',rival=True)
add(37,'i','§123','1762,6551','Eruca, cearrmacan (alternative name control)','greater water-parsnip … roots of the greater water-parsnip be boiled in honey, it will help with the cough',
    'For cough boil roots in honey. Boiling juice in honey goes with a different indication. A wine plaster for wounds to the head draws out broken bones.',
    'root|boil|honey|cough|juice|wine|head|wounds','Editor gives water-parsnip for Eruca here. Macer and the Irish reference to Macer are dependent.','A root plus honey plus cough cluster can extend beyond dragon arum and elecampane. Powder is absent here.',rival=True)
add(38,'d','IV.105 (107)','25021-25032','Arkeion, Prosopion, Lappa, Klette','innen weiss, aussen schwarz … bei Blutspeien … auf alte Wunden',
    'Large rough gourd-like leaves. White inside and black outside, the root is given as one drachm with pine kernels for spitting blood. Crushed root for joint pain. Leaves go on old wounds.',
    'leaf|root|black|white|one|drachm|bleeding|pound|pain|apply|wounds','Compare Herbarium CXXXIV. Their sequences are closely related but one uses root and the other seed with pine kernels. This colour contrast also occurs in III.21.', 'The pine kernel combination does not uniquely predict seed. A root candidate must survive the part change and the different dose.')
add(41,'i','§111','1710,6504-6508','Edera arborea, eiginn na crann, funis paperum (Irish text), funis pauperum (translation)','eiginn na crann … funis paperum … juice be put in the ear',
    'Ivy on trees. Apply juice for removing hair, drink for liver and spleen, put into the ear for pain and lesions.',
    'juice|apply|hair|drink|liver|spleen|ear|pain','Ordinary ivy, compare plant 62. The shared Latin heading does not imply the same effects as ground ivy.','A shared ivy element with a different modifier should separate ear or hair actions from two womb treatments in §112.',rival=True)
rows.sort(key=lambda r:r[0])
rivals.sort(key=lambda r:r[0])

header = 'plant witness locator local url name passage gloss properties qualification prediction'
assert {p[0] for p in rows} == set(range(27,42))
emit('evidence.tsv', header, rows)
emit('rivals.tsv', header, rivals)
emit('sources.tsv', 'witness local url retrieved version sha256 register', records)

# Keep all PLANTS.md comparison links for these entries, including alternative names.
# No reading is made from the photographs. Labels and caveats are inherited verbatim.
index = {x['id']:x for x in tables('analysis/herbal-index/plants.tsv')}
alternates = {'marciana-0431','auslasser-180r','cotton-068-01','auslasser-119r',
              'marciana-0421','m652-0091','nap-0049','nap-0014','auslasser-197r'}
comparators = []
for line in (BASE/'PLANTS.md').read_text(encoding='utf-8').splitlines():
    m = re.match(r'(2[789]|3[0-9]|4[01])\. |\* \*\*Burnet\*\*',line)
    if m:
        for ident in re.findall(r'#compare/H\d+/(.*?)\)',line):
            comparators.append((int(m[1] or 36),ident,'alternative' if ident in alternates else 'comparison'))
comparators += [(p,k,'additional name lead') for p,k in [
    (32,'florence-0165-01'),(34,'marciana-0571'),(36,'pavia-0183-01'),
    (38,'m873-038-01'),(39,'m873-077-02'),(40,'m873-063-04')]]
pictures = []
regcache = {}
for p,k,kind in sorted(comparators):
    r = index[k]
    image = r['original'].split('#')[0]
    reg,n = r['register'].split('#L')
    if reg not in regcache:
        regcache[reg] = tables(reg)
    info = regcache[reg][int(n)-2]
    retrieved = next((v for a,v in info.items() if a.startswith('retrieved')), '')
    if reg.endswith('purdue.csv'):
        retrieved = '2026-12-18 (monkshood/README.md L27)'
    sha = hashlib.sha256((BASE/image).read_bytes()).hexdigest()
    assert info['sha256']==sha,(k,sha,info['sha256'])
    assert retrieved and r['url'].startswith('http')
    pictures.append([p,kind,k,r['title'],r['date'],r['location'],r['label'],r['common'],r['taxon'],
                     r['note'],image,r['url'],retrieved,sha,r['register'],r['input']])
emit('comparisons.tsv','plant role id witness date locator label common taxon qualification local url retrieved sha256 register reading_source',pictures)

# These paired source fragments are historical calibration cases, not reconstructed signs.
# Each datum is a contiguous substring after joining runs of whitespace.
frames=[]
def frame(key, plant, src, start, end, quote, sense):
    book,path,url,lines=texts[src]
    segment=' '.join(' '.join(lines[start-1:end]).split())
    assert quote in segment,(key,start,quote)
    frames.append([key,plant,book,f'L{start}-{end}',quote,sense,path,url])
frame('cough',32,'m',6283,6284,'Pulvis radicis eius cum melle iugatus Tussim compescit sumptus','powder of its root with honey checks cough')
frame('cough',39,'m',5640,5641,'Eius radicum pulvis cum melle voratus 1500 Tussim compescit','powder of its roots swallowed with honey checks cough, verse number preserved')
frame('cough',8,'m',4676,4678,'Somnum dat bibitum, tussim compescit iniquam','poppy, a seed and wine context with sleep and cough')
frame('cough','', 'm',3683,3695,'Tussim compescit cum vino sumpta tepenti','pennyroyal with warm wine, further control')
frame('cough','', 'm',4552,4564,'Tussim compescit semen cum melle voratum','seed and honey in the nasturtia passage, OCR noise immediately before Tussim')
frame('part',33,'i',2638,2638,'prema feinel & persille & egrime','roots of fennel, parsley and burnet in the sea holly drink')
frame('part',33,'i',2638,2638,'pudur sil feineil & persilli & egrime','powder of seeds, same three names with small spelling changes')
frame('part',36,'i',1580,1580,'premha egrime & chuilinn dumac','burnet and sea holly roots in another recipe')
frame('part',36,'i',1516,1516,'sil eigrime','burnet seed in another recipe')
frame('boil',38,'i',1384,1384,'A prema so da bearbadh ar fin & foiridh disinteria','roots in wine, dysentery')
frame('boil',38,'i',1384,1384,'Premha na luibhe so da bearbadh ar fin & foirigh na cloca fuail','roots in wine, urinary stones')
frame('boil',36,'i',2319,2319,'A bearbadh cona premhaibh & cona sil ar fin','boil with its roots and seed in wine, intervening part terms')
frame('outcome',41,'i',1715,1715,'tobairt mar dig do mnai & scailid mola matrisis','give to the woman as a drink, release the uterine mass')
frame('outcome',41,'i',1715,1715,'togairmig an fuil mista & scailid mola matrisis','bring on menstruation and release the uterine mass after a plaster')
emit('frames.tsv','test plant witness locator passage gloss local url',frames)
