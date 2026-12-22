"""Rebuild from the repository root. Images and metadata stay local."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
from collections import Counter
from PIL import Image

HERE = Path("analysis/herbal-index/inputs/plates")
PLANTS = Path("analysis/reproductive-tests/01-plants")
CAL = Path("analysis/medieval-plant-calibration")
HIST = Path("analysis/historical")
GARDA = Path("analysis/garda-followup")
HEADER = 'id book title date location status label common taxon image box original url register note'.split()
rows, audit = [], []
checked = set()


def read(path):
    with path.open(encoding='utf8', newline='') as f:
        yield from csv.DictReader(f)


def save(path, columns, entries):
    with path.open('w', encoding='utf8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=columns, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(entries)


def source_index(register, key):
    idx = {}
    with register.open(encoding='utf8', newline='') as f:
        reader = csv.DictReader(f)
        number = 2
        for item in reader:
            idx[item[key]] = (item, f'{register}#L{number}')
            number = reader.line_num + 1
    return idx


def verify(file, record):
    if file not in checked:
        assert hashlib.sha256(file.read_bytes()).hexdigest() == record['sha256'], file
        checked.add(file)


sources = source_index(PLANTS / 'sources.csv', 'id')
keys = {r['subject']: r for r in read(CAL / 'key.csv')}
decisions = {line[:3]: line[4:].split(' ', 1) for line in (CAL / 'decisions.txt').read_text().splitlines()}


def emit(book, key, title, date, location, source, label='', common='', taxon='', box='', note='', status=None, page=None):
    item, register = source
    if page is None:
        file = PLANTS / item['path']
        image = file
        anchor = ''
    else:
        file = (GARDA / item['file']).resolve().relative_to(Path.cwd())
        anchor = f'#page={page}'
        image = HERE / f'{file.stem}-{page:02}.jpg'
        if status=='missing':
            image = ''
        elif not image.exists():
            subprocess.run(['pdftoppm', '-f',str(page),'-l',str(page),'-singlefile','-scale-to','1500',
                            '-jpeg','-jpegopt','quality=95',str(file),str(image.with_suffix(''))], check=True)
    verify(file, item)
    if box:
        x,y,X,Y = map(int,box.split(','))
        with Image.open(image) as im:
            assert 0<=x<X<=im.width and 0<=y<Y<=im.height, (book,key,box,im.size)
    status = status or ('named' if label or common or taxon else 'unnamed')
    id_ = f'{book}-{key}'
    entry = dict(zip(HEADER, (id_,book,title,date,location,status,label,common,taxon,str(image),box,
                              str(file)+anchor,item['url']+anchor,register,note)))
    assert not any('\n' in value or '\t' in value for value in entry.values())
    rows.append(entry)


# Selected dark-ink forms reported for these subjects in votes/names.md and
# votes/names2.md. Question marks and alternatives are meaningful.
labels = {
'103':'Arcania?|Arania?|Accania?', '110':'Sigillu(m) b(ea)te v(ir)g(in)is|weyswurcz|Elebor(us) albus?',
'117':'Aquiley|Egilops. Ackeley', '119':'Liliu(m) co(n)ualiu(m)|Tal liligen',
'121':'Illirica|yris|Gladiol(us) ortens(is)|liliu(m) celeste|Swertel|Swertling',
'122':'Gladiolus|Acorus|Gelb lilign … mos lilign?', '124':'Bethonica|Hāmsel pluem?',
'127':'Hermodactilus|Zeyttlozz?|Laus pluom?', '130':'Umblic(us) veneris|Ainpeer chrawt',
'141':'Graciola?|Scariola?|Ader menig?', '142':'Millefoliu(m)|Garb?',
'152':'Alchmilla|Synaw?', '167':'Lac b(ea)te v(ir)g(in)is|Unser fraw(e)n gespun?',
'170':'Serpentina|Colubrina|Basilica|Drag…tea|Nater wurcz|Serpentin',
'172':'Malua|Molochia|Melachia', '175':'Celidonia|Schwalb(en) wurcz',
'180':'Urtica maior|Acalipha|Groß nessel|urtica magna', '185':'Trifoliu(m) fust(u)m?|prawner chlee|Epithim(um)?',
'190':'alleluia|Ampffer', '197':'wilder veyall?|wider weyall?',
'202':'P(r)imula veris|Hymel schlussel|Ständel wurcz?',
'206':'Barba Iouis maior|Iouis barba|Semperuiua|Haus wurcz|Dach wurcz',
'210':'Peonia|Inguinalis|Peoni wurcz','232':'plab chorn plu(e)m', '234':'Papauer agreste',
'240':'Simphitu(m)|Consolida maior|Swarcz wurcz', '258':'Mentastru(m)|Menta rubea|Calamentu(m)|Roß mincz|Rot myncz|Pach myncz',
'259':'Menta crispis?|Balsamita', '264':'Nenfar|Nymphea|nenifar|wasser plu(e)m', '274':'Fragula|Erper chrawt?',
'282':'Kalendula', '283':'Twalm wurcz?|I[n/m]al[n/in] wurcz?',
'E11a':'Camomilla|anthimis|camilla', 'E11b':'Canpise?|Campise?|Campuser?', 'E12a':'Borago',
'E12b':'Borax?', 'E13':'Brionia|ampelos leuce|uitis alba|abutilon',
'E14a':'Calcantum?|Calcantim…?|… monacheta siue capu…tiaria uocāt?',
'E14b':'Calendula','E14c':'Camecisos?|Camecifos?', 'E15a':'Alnus', 'E15b':'Aloen|çibara?',
}
assert labels.keys() == keys.keys()

# Additional selective readings from the full BSB pages. Ranges give the
# approximate y band for each legend at the original 2496-pixel width.
extra = {
'97':('Affodilla?|Gold wurcz?',868,1416),
'111':('Scolopendria herba|lingua ceruina',1523,2444),
'114':('Polipodiu(m)|Buech wurcz?',1665,2285),
'116':('Corona regia|fuga demonum|Herba S. Iohan…',1275,2250),
'123':('Bethonica|Feracila?',691,1452),
'126':('Consolida regalis',2621,3152),
'129':('Verbena|Agrimonia|Peristereon|Ysenchrawt?',124,1063),
'132':('Centawrea?',1665,2108),
'133':('Valeriana|Potentilla?',2320,2975),
'136':('Columbaria|Verbena|herba Veneris',1789,2550),
'137':('Plantago maior|herba siluana|Arnoglossa',124,602),
'139':('Schaffripp?',2302,2727),
'143':('Yosquiamus?|Pilsen chra…',89,1027),
'145':('Chunigs chrawt?',1948,2373),
'146':('Cicorea|Sponsa solis|Ambrosiana',2125,2869),
'153':('B(e)n(e)dicta rubea?|Filla?',1824,2373),
'154':('Ligna passerina?|Corrigiola',2195,2886),
'163':('Pentafilon?',761,1151),
'165':('Consolida|Breunella?',1452,1948),
'166':('Vngula|Huff …?',2338,2816),
'171':('Tragontea?|Drachen wurcz?',35,513),
'173':('Althea|Ibiscus?|Bismalua|wild papel',1700,2673),
'191':('Acidula|Acetosa|Ampffer',124,584),
'198':('Viola in prat…?|Wysen veyal?',2072,2603),
'200':('Aller monneyt …?',2284,2709),
'211':('Genciana|Enzian?',1930,2514),
'214':('Chamandrea?|Amarola|tro(s)t all weld?',2249,3045),
'215':('Wund chrawt?',1292,1700),
'222':('Mellisophilos?|Porachu(m)?|Parachu(m)?',1912,2709),
'223':('Tanacetu(m)|Matricaria?|Rayfan?',2108,2515),
'231':('Zyzania?',1612,2019),
'239':('Herba Mercurialis|Guet hainreich?',2356,2975),
'241':('Tanchei?|Peratella?',2072,2710),
'266':('daz gelb … chrawt?',2285,2639),
'275':('Saxifraga|Stainprech?',1912,2620),
'291':('Serpillu(m)|Pulegius?|Tymolea?',142,726),
}
assert not extra.keys() & labels.keys()
labels.update({n: line[0] for n,line in extra.items()})


def reading(subject):
    k = keys[subject]
    genus, reason = decisions[k['card']]
    state = 'Open' if genus=='-' else 'Working genus ' + genus
    return f"Calibration {k['strip']} / {k['card']}. {state} ({reason})."


parts = {
 '127': [('left, flowering', '205,1825,863,2910'), ('right, leafy', '665,490,1410,2985')],
 '198': [('first from left','414,1640,808,2720'),('second from left','794,1430,1121,2720'),
         ('third from left','1150,1565,1532,2645'),('fourth from left','1450,1610,1960,2740')],
 '264': [('left, open flower','225,231,1055,2767'), ('right, partly closed flower','1194,461,2010,2720')]
}
aus = json.loads((HIST/'auslasser.json').read_text())
for n in sorted(aus,key=int):
    taxon, copy, via, url = aus[n]
    item = sources[n][0]
    assert item['url']==url and item['via']==via and (HIST/'plates'/copy).is_file()
    note = 'Modern taxon from the Commons filename in auslasser.json.'
    if n in keys:
        note += ' ' + reading(n)
    if n in extra:
        _, start, end = extra[n]
        note += f' Tentative dark-ink reading on the BSB image, y {start}–{end}.'
    if n in parts:
        note += ' The identification applies to the whole plate. Separate views share the entry.'
    if n == '293':
        note += ' The two stems connect at the base.'
    for i,(piece,box) in enumerate(parts.get(n,[('','')]),1):
        key = n.zfill(3)+'r'+(f'-{i:02}' if piece else '')
        location = f'f{n}r' + (', '+piece if piece else '') + ' · '+item['locator']
        emit('auslasser',key,'Munich, BSB Clm 5905','1479',location,sources[n],labels.get(n,''),
             taxon=taxon,box=box,note=note)
    audit.append(dict(source=str(HIST/'plates'/copy),disposition=f'f{n}r · reduced copy of {PLANTS/item["path"]}'))

sloane = {
'E15a':('upper left tree','Alder',''), 'E15b':('lower left','Aloe',''),
'E15c':('middle right leaf','','The Alumen passage mentions a herb. The leafy fan above it is distinct from the rooted aloe at left.'),
'E12a':('left','Borage',''), 'E12b':('upper right tree','','The nearby name may denote a substance.'),
'E13':('whole','Bryony',''), 'E14a':('left','',''), 'E14b':('upper right','Calendula',''),
'E14c':('lower right','',''), 'E11a':('left','Chamomile',''), 'E11b':('right','Hemp','')
}
for subject,(position,common,extra) in sloane.items():
    source = sources[subject[:3]]
    fol = source[0]['creator'].split(', ')[-1]
    if subject in keys:
        label, box, note = labels[subject], keys[subject]['crop_pixels'], reading(subject)
        if subject in {'E11b','E12a','E13','E14b','E15b'}:
            note += ' Common name from commons.csv.'
        else:
            note += ' ' + extra
    else:
        label, box, note = 'Alumen … herba …?', '338,502,951,937',extra
    emit('sloane4016',fol[1:-1].zfill(3)+fol[-1]+('-'+subject[-1] if subject!='E13' else ''),
         'British Library, Sloane MS 4016','c. 1440',fol+', '+position,source,label,common,box=box,note=note.strip())
emit('ma592','048r','Bergamo, Biblioteca Civica Angelo Mai MA 592','1441','f48r',sources['H19'],
     'Ciclamē?|malū terre?|panis porcinus','Cyclamen',
     note='Herbe Pincte. Abbreviated names read tentatively above the root. Folio and identification from Bravi, p. 5. The 1441 date comes from f44r.')


def finish():
    assert len({r['id'] for r in rows})==len(rows)
    save(HERE/'coverage.tsv',['source','disposition'],audit)
    for path,entries in [(HERE.with_suffix('.tsv'),rows[:medieval_end]),(HERE/'later.tsv',rows[medieval_end:])]:
        save(path,HEADER,entries)
        print(path,Counter(r['book'] for r in entries))

# Plates reproduced by Bravi, Noris, Riva and Lupo.
pdfs = {Path(file).stem:record for file,record in source_index(GARDA/'sources.csv','file').items()
        if Path(file).stem in {'creberg','bravi','farmacia','lupo'}}
ma = 'Bergamo, Biblioteca Civica Angelo Mai MA 592'
f = '1441'
for page,subjects in [
    (36,[('118v','Bursa pastoris'),('095v','Buglossa'),('065r','Urtica marina'),('046r','Cameleunta alba'),
         ('072r','Cretano marino'),('084v','Jusquiamus'),('046v','Luparia'),('117r','Lilium album')]),
    (37,[('087v','Valariana'),('083v','Brancha ursina'),('116v','Balsamus'),('044v',''),
         ('047r','Genestrela'),('053r','Trementilla'),('074r','Polio montano'),('048v','Pulmonaria')])]:
    for j,(folio,label) in enumerate(subjects):
        if not label:
            continue
        x = [89,417,839,1167][j%4]
        y,Y = (107,450) if j<4 else (541,890)
        common,taxon = {'047r':('Primula',''), '053r':('Tormentilla','Potentilla erecta'),
                        '074r':('Camedrio montano',''), '116v':('Albero del balsamo','')}.get(folio,('',''))
        note = 'Herbe Pincte. Name as printed below the picture in Oltre il tempo.'
        if common:
            note += ' Modern identification from Bravi, p. 5.'
        emit('ma592',folio,ma,f,'f'+folio.lstrip('0'),pdfs['creberg'],label,common,taxon,
             f'{x},{y},{x+243},{Y}',note,page=page)
for suffix,label,position,box in [('a','Policaria','upper','1190,107,1390,225'),
                                  ('b','Calamus aromaticus','lower','1167,228,1410,450')]:
    emit('ma592','044v-'+suffix,ma,f,'f44v, '+position,pdfs['creberg'],label,box=box,
         note='Herbe Pincte. Two drawings named separately below the image in Oltre il tempo.',page=37)
emit('ma592','057r',ma,f,'f57r, left plate on PDF p. 5',pdfs['creberg'],common='Bistorta',
     taxon='Polygonum persicaria',box='857,104,1115,520',page=5,
     note='Noris identifies the drawing in his text on the facing page. The second plate is a separate modern sketch.')
for key,position,box in [('a','centre, rooted','939,586,987,705'),('b','right, held','976,568,1012,639')]:
    emit('ma592','009v-'+key,ma,f,'f9v, '+position,pdfs['creberg'],label='marubio',box=box,
         note='Oltre il tempo, printed p. 67, names both instances in the scene.',page=35)
for key,position,box in [('a','centre, rooted','214,1111,329,1392'),('b','right, held','366,1099,478,1208')]:
    emit('ma592','010r-'+key,ma,f,'f10r, '+position,pdfs['bravi'],common='Ruta|Rue',box=box,
         note='Bravi, p. 2, identifies both plants in this scene. The full page also appears in Oltre il tempo, p. 67.',page=1)
emit('ma592','044r',ma,f,'f44r, held in portrait',pdfs['creberg'],box='1221,200,1270,282',page=35,
     note='The catalogue identifies the item in the right hand as a bundle of herbs. The small reproduction gives little detail.',status='group')
emit('ma592','107r',ma,f,'f107r',pdfs['bravi'],common='Dente di leone',taxon='Tarassicum officinale',
     box='105,923,520,1488',note='Bravi, p. 5, identifies the left image on p. 4. His spelling is retained.',page=4)
emit('ma592','054v',ma,f,'f54v',pdfs['bravi'],common='Giglio rosso|Giglio di san Giovanni',taxon='Lilium bulbiferum',
     box='100,849,505,1393',note='Bravi, pp. 5–6, identifies this plate as a lily. The adjacent cyclamen text concerns f48r.',page=5)
for key,common in [('093r','Rabarbaro'),('116r','Pepe nero')]:
    emit('ma592',key,ma,f,'f'+key.lstrip('0'),pdfs['bravi'],common=common,status='missing',
         note='Named by Bravi among the depicted plants. Plate absent from these reproductions.',page=5)

trento = 'Trento, Castello del Buonconsiglio MS 1591'
venice = 'Venice, Biblioteca Nazionale Marciana It. Z. 78 (=4758)'
late = 'late 15th century?'
books = {
    'rimini4':('Rimini, Biblioteca Gambalunghiana 4.A.I.8',''),
    'lucca196':('Lucca, Biblioteca Statale MS 196',''),
    'lat17844':('Paris, BnF Latin 17844',''),
    'lat17848':('Paris, BnF Latin 17848',''),
    'ashmole1431':('Oxford, Bodleian Library Ashmole 1431','1070–1100'),
    'burlington':('University of Vermont Library, Burlington 580.9 M31-45.715','c. 1500'),
    'redi165':('Florence, Biblioteca Medicea Laurenziana Redi 165',''),
    'trento1591':(trento,late), 'itz78':(venice,late),
}
lupo = [
    ('rimini4',1,'67r','','15,130,285,360'),
    ('lucca196',2,'16r','','303,133,574,425'),
    ('lat17844',3,'XXXIIIr','','600,142,829,436'),
    ('lat17848',4,'8r','','15,549,276,836'),
    ('lat17848',5,'17v','','297,549,574,780'),
    ('lat17848',6,'5r','','600,545,838,792'),
    ('ashmole1431',12,'27r','upper left','665,1031,736,1128'),
    ('ashmole1431',12,'27r','upper right','785,989,922,1086'),
    ('ashmole1431',12,'27r','middle left','663,1124,745,1232'),
    ('ashmole1431',12,'27r','middle right','787,1078,910,1216'),
    ('ashmole1431',12,'27r','bottom right','804,1207,914,1328'),
    ('burlington',13,'34r','upper','104,123,222,266'),
    ('burlington',13,'34r','lower centre','68,310,218,500'),
    ('burlington',13,'34r','lower right','228,341,298,449'),
    ('redi165',14,'43v','','305,127,585,416'),
    ('trento1591',15,'43v','','592,125,877,535'),
    ('itz78',16,'3v','','11,534,300,938'),
    ('trento1591',17,'41v','','302,535,584,937'),
    ('itz78',18,'10v','','593,537,878,943'),
    ('trento1591',19,'30r','','10,943,300,1354'),
    ('itz78',20,'6v','','303,941,586,1354')
]
lupo_names = {
    15:('Fiore dogni mexe|fior d’ogni mexe','','Calendula officinalis L.','Riva, pp. 147–148, supplies the second spelling and taxon and repeats the image.'),
    16:('salbia salvadega|salvia selvadega','','','Spellings differ on pp. 234 and 235.'),
    17:('pan porcino','Cyclamen','','Riva, p. 147, identifies this subject.'),
    18:('pan porcino','Cyclamen','','See also Plebani, pp. 123–124, in the local notes.'),
    19:('berbena','','Verbena officinalis L.','Taxon from Riva, p. 146.'),
    20:('berbena','','','The name is also on the list on p. 235.'),
}
subfig = Counter()
for book,n,folio,position,box in lupo:
    subfig[n]+=1
    key = f'lupo-{n:02}-{subfig[n]:02}'
    location = f'f{folio}' + (', '+position if position else '') + f' · fig. {n}'
    label,common,taxon,explanation=lupo_names.get(n,('','','',''))
    note = 'Lupo’s plate caption gives the manuscript and folio.'
    if n in lupo_names:
        note = 'Lupo, p. 234, supplies the historical name. '+explanation
    if n==13:
        note += ' The caption ends in 715, while the article on p. 230 ends in 716.'
    emit(book,key,*books[book],location,pdfs['lupo'],label,common,taxon,box,note,
         page=5 if n<=8 else (6 if n<=12 else 7))
for folio,label in [('008v','consolida maçor'),('012v','kallamento over nepitela'),('014v','gira solle'),
                    ('018v','canto gallo i.schiareya'),('020v','serpentaria'),('021v','aristologia'),
                    ('024v','cichorea'),('026v','pionia'),('029v','sempre viva'),('034v','capelis veneris')]:
    emit('itz78',folio,venice,late,'f'+folio.lstrip('0'),pdfs['lupo'],label,status='missing',
         note='Lupo lists the illustration on p. 235. Only three of the thirteen are reproduced.',page=9)
for key,position,box in [('a','upper right','318,202,513,476'),('b','lower right','330,498,514,746')]:
    emit('grec2179',key,'Paris, BnF Grec 2179','9th century','Riva, p. 140, left panel, '+position,
         pdfs['farmacia'],box=box,note='Dioscorides. Cropped at the right edge in Riva’s reproduction. Folio unstated.',page=8)
emit('arabicdioscorides','001','London, British Museum, Arabic Dioscorides','','Riva, p. 140, right panel',
     pdfs['farmacia'],box='574,356,968,621',note='Riva gives no shelfmark here. Two insects above the branched plant.',page=8)
for key,position,label,box in [('a','left','Aniolas lupanas?','98,161,519,761'),
                               ('b','right','Biancha retonda?','538,161,962,761')]:
    emit('trento1591','riva-15-'+key,trento,late,'Riva, p. 147, '+position,pdfs['farmacia'],label,box=box,
         note='Tentative reading from the reproduction. Folio unstated.',page=15)
emit('trento1591','040v',trento,late,'f40v',pdfs['farmacia'],'torogas|torgas',box='93,158,536,812',
     note='Faces in the leaves and roots. Riva gives the folio and both forms on p. 148, plate on p. 154.',page=22)
for page,items in [
    (14,[('002r','schollopendria','Scolopendrium officinarum L.'),('008r','ortiga maçor','Urtica dioica L.'),
         ('010v','zichorea','Cychorium inthibus L.'),('014r','uva chanina','Solanum nigrum L.'),
         ('015v','trifolio','Trifolium pratense L.'),('021r','fuga demoni','Hypericum perforatum L.'),
         ('021v','Erba lorença','Hieracium pilosella L.'),('030v','agremonia','Agrimonia eupatoria L.'),
         ('035r','lançuolla vel lingua canis','Plantago lanceolata L.')]),
    (15,[('006v','chavalaritas romana',''),('009v','chorboboris',''),('011v','mondragola femina',''),
         ('012r','mondragola mascholo',''),('023r','ditamo biancho','Dictamus sp.?'),('043r','chamamilla','')]),
    (16,[('023v','Erba luca',''),('038r','erba negra','euphorbia sp.?')])]:
    for folio,label,taxon in items:
        emit('trento1591',folio,trento,late,'f'+folio.lstrip('0'),pdfs['farmacia'],label,taxon=taxon,status='missing',
             note='Riva identifies this entry in the illustrated section but supplies no located plate. His spellings are retained.',page=page)
medieval_end = len(rows)
later = [
    (7,'f15v, centre','108,1000,220,1330'), (7,'f15v, right','209,964,294,1257'),
    (8,'f12r, upper right','447,959,579,1308'), (8,'f12r, lower right','403,1190,549,1351'),
    (9,'pp. 88–89, left upper','127,195,274,393'), (9,'pp. 88–89, left lower','243,390,362,517'),
    (9,'pp. 88–89, right','387,297,504,442'),
    (10,'pp. 90–91, left','381,686,653,898'), (10,'pp. 90–91, right upper','733,552,936,681'),
    (10,'pp. 90–91, right lower','664,775,835,947'),
    (11,'left upper','120,1005,281,1173'),(11,'left lower','125,1171,254,1315'),
    (11,'right','365,1113,509,1324'),
]
for n,position,box in later:
    subfig[n]+=1
    title = ('marucelliana168','Florence, Biblioteca Marucelliana 168/C','16th century') if n<9 else (
             'cairo3907','Cairo, Museum of Islamic Art MS 3907','1582')
    emit(title[0],f'lupo-{n:02}-{subfig[n]:02}',*title[1:],f'{position} · fig. {n}',pdfs['lupo'],
         box=box,page=5 if n<9 else 6,note='Lupo, p. 230, dates the manuscript. Later comparison only.')


def record(file,note):
    audit.append(dict(source=str(file),disposition=note))


for i in range(11,16):
    record(HIST/f'earlyhist1{i}.jpg', f'Reduced copy of {PLANTS}/originals/E{i}.jpg')
record(HIST/'cyclamen.jpg',f'Reduced copy of {PLANTS}/originals/H19.jpg')
for n in ('127','143','283'):
    item=sources[n][0]
    copy=PLANTS/'hazards/originals'/(item['locator']+'.jpg')
    verify(copy,item)
    record(copy,f'Identical SHA-256 to {PLANTS/item["path"]}')
for r in read(CAL/'sources.csv'):
    if r['id'] in aus or r['id'].startswith('E'):
        assert r['sha256']==sources[r['id']][0]['sha256']
        record(f'{CAL}/sources.csv · {r["id"]}', f'Identical SHA-256 to {PLANTS/sources[r["id"]][0]["path"]}')
for path,reason in [
    ('hortulus.pdf#page=1–22','Text in the 1834 edition. No herbal plates.'),
    ('vienna.pdf#page=1','Modern veterinary poster.'),
    ('rhs.html','Modern RHS photographs.')]:
    record(f'{PLANTS}/originals/{path}',reason)
for stem,notes in {
    'bravi':{'1–3':'Two plants in f10r scene, f44r portrait repeated on p. 2, text.', '4':'Right plate duplicates ma592-048r.',
             '5':'Includes references to two unpictured drawings.', '6–7':'Text.'},
    'creberg':{'1–4':'Title and introductory material.', '5':'Left of pair only. Right sketch is modern.',
               '6–31':'Text and twentieth-century drawings.', '32':'Detail of ma592-118v.',
               '33':'Text.', '34':'Repeats ma592-054v and ma592-048r.',
               '35':'Two plants on f9v and herbs in the portrait. F10r repeated from Bravi p. 1.',
               '36–37':'All 17 captioned drawings, including the two on f44v.', '38–43':'Modern works and closing material.'},
    'farmacia':{'1–6':'Front matter and introductory text.', '7':'Same picture as jac-0088.',
                '8':'Two left drawings and right plant with insects.', '9–11':'Text and scenes. Garden harvest on p. 10 repeats tacuinum-057.',
                '12':'Same pictures as carrara-018-01 and marciana-0777.',
                '13':'Same pictures as belluno-088-01, belluno-088-02 and ma592-048r.',
                '14–15':'Text, missing items and two Trento plates on p. 15.',
                '16':'Same picture as trento1591-lupo-15-01 beside modern photos. Also two unpictured entries.',
                '17–21':'Prose, portrait, title and text tables.', '22':'One Trento drawing.',
                '23–80':'Other articles and modern items.'},
    'lupo':{'1–4':'Front matter and dates.', '5':'Figs. 1–6. Figs. 7–8 in later.tsv (16th-century Florence).',
            '6':'Fig. 12, five drawings. Figs. 9–11 in later.tsv (Cairo, 1582).',
            '7':'Figs. 13–20.', '8':'Date and names.', '9':'13 Venice items, including ten without plates.', '10':'No plates.'}
}.items():
    file=(GARDA/pdfs[stem][0]['file']).resolve().relative_to(Path.cwd())
    for pages,comment in notes.items():
        record(f'{file} · PDF pp. {pages}',comment)

for original in sorted({r['original'] for r in rows}):
    ids=[r['id']+(' (missing)' if not r['image'] else '') for r in rows if r['original']==original]
    record(original,', '.join(ids))
finish()
