"""Saved Pseudo-Apuleius, balsam series and related plates."""
from pathlib import Path
import csv
import hashlib
from collections import Counter
import re
import sys
sys.dont_write_bytecode = True
import mackinney
from PIL import Image

HERE = Path('analysis/herbal-index/inputs/others')
BASE = Path('analysis/recipe-parallels')
FIELDS = 'id book title date location status label common taxon image box original url register note'.split()
BOOKS = {
    'plut7316': ('Florence, Biblioteca Medicea Laurenziana, Plut. 73.16', '1201–1300'),
    'ars2888': ('Paris, Bibliothèque de l’Arsenal, MS 2888', '15th century'),
    'baselkii11': ('Basel, Universitätsbibliothek, K II 11', 'c. 1450'),
    'egerton747': ('British Library, Egerton MS 747', 'early to mid-14th century'),
    'sloane4016': ('British Library, Sloane MS 4016', 'c. 1440'),
    'bnf12322': ('Paris, BnF, Français 12322', 'first half of 16th century'),
    'latin6823': ('Paris, BnF, Latin 6823', '14th century'),
}
SERIES = {0:('ars2888','25v'),1:('baselkii11','5r'),2:('egerton747','12r'),
          4:('sloane4016','10v'),5:('sloane4016','108v'),6:('bnf12322','187v'),
          7:('latin6823','25v'),8:('latin6823','167v')}
sources = {}
for d in [BASE/'women', BASE/'simples', Path('analysis/north-italy/zodiac')]:
    register = d/'sources.tsv'
    with register.open(encoding='utf-8') as f:
        for i, row in enumerate(csv.reader(f, delimiter='\t'), 1):
            if i == 1: continue
            path, url, institution, retrieved, version, checksum = row
            sources[d/path] = (url, f'{register}#L{i}', version, checksum)
rows = []
serial = Counter()

def add(book, folio, path, position, box, label, common, note, status=None):
    url,register,version,digest = sources[path]
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    with Image.open(path) as im:
        x,y,X,Y = box
        assert 0 <= x < X <= im.width and 0 <= y < Y <= im.height, (path,box)
    title,date = BOOKS[book]
    serial[book,folio] += 1
    key = f'{book}-{folio.zfill(4)}-{serial[book,folio]:02}'
    assert re.fullmatch('[a-z0-9-]+',key)
    rows.append(dict(id=key,book=book,title=title,date=date,
        location=f'f. {folio} · {position}', status=status or ('named' if label or common else 'unnamed'),
        label=label,common=common,taxon='',image=str(path),box=','.join(map(str,box)),
        original=str(path),url=url,register=register,note=note))

def florence(n, *info):
    path = BASE/'women'/f'originals/florence/{n:03}.jpg'
    add('plut7316',sources[path][2].split('Carta: ')[1],path,*info)

def balsam(n, *info):
    add(*SERIES[n], BASE/'simples'/f'originals/b{n:02}.jpg', *info)

florence(59,'main plant',(490,64,1560,1550),'plantago','plantain','Four dark spikes over a broad ribbed rosette. Red heading.')
florence(61,'right edge',(1490,824,1656,1150),'','','Part of a hanging bunch with round tips in a hand. Entry continues plantago from f. 27v, but the fold conceals most of the bunch.','uncertain')
florence(64,'right of standing figure',(896,1020,1154,1495),'plantaginis','plantain?','Bunch hanging from one hand. The prose above names plantain repeatedly. The bunch has no separate label.')
florence(70,'main plant',(128,260,1095,2150),'columbaris','','Red heading. Three spikes on the central stem and a spike on each side stem.')
florence(75,'main plant',(450,430,1635,1995),'symfoniaca','','Two orange flowers over dark cups and a branched orange root. Red heading.')
florence(110,'beneath bed',(650,1695,1360,2100),'aristolochia','birthwort?','Leafy shoot beneath the bed. The remedy above names aristolochia. The drawing has no separate caption.')
florence(114,'above heading',(50,325,1360,812),'ieribulbū','lily?','Red bulb and long leaves. Reading of the rubric tentative. Lily follows MacKinney, pp. 39–40, figs. 30–31, via women/README.md.')
florence(114,'beside goat',(1120,1390,1348,1912),'','','Small forked plant facing the goat. No distinct label. See women/folios.tsv, 55r.')
florence(115,'right figure’s hand',(1430,890,1640,1230),'','','Smooth green object could be a tool or a piece of a plant. See women/folios.tsv, 55v.','uncertain')
florence(116,'main plant',(145,62,1197,1190),'apolinaris','','Red heading. Four knobbed spikes and a red root curved to the right.')
florence(117,'main plant',(690,45,1455,1500),'chamemelū','chamomile','Red heading. Yellow centres with light petals and fine branching leaves.')
florence(119,'main plant',(667,57,1606,1473),'camedris','','Red heading. Dark rounded tips on red branches.')
florence(121,'main plant',(430,45,1728,1532),'camelleam|camellea','pine thistle?','Three spiny heads. Red heading tentative. MacKinney, p. 45, fig. 40, reads the next page’s II as camellea, pine thistle.')
florence(226,'main plant',(52,40,1355,2115),'rubus|mora siluatica','bramble','Thorny winding cane. Both names continue on f. 111v, top right. See women/folios.tsv, 111r.')
florence(227,'above seated patient',(756,773,1130,1240),'','','The sprig could represent the entry plant or myrtle shoots. See women/folios.tsv, 111v.')
florence(230,'main plant',(175,51,1135,1248),'mille folium','','Red heading. Five circular heads and four narrower ones around a large disc.')
florence(234,'main plant',(354,65,1230,1330),'m̄tastri|mentastri','mint?','Red heading abbreviated. The prose on f. 115v gives the longer spelling. Root bends to the right.')
florence(236,'main plant',(100,37,1370,1600),'ebulus','','Red heading with abbreviated ending expanded. Red dots above the top branches.')
florence(238,'main plant',(277,45,1145,1330),'puleū|puleum','pennyroyal?','Red heading abbreviated. Compare the first remedy on f. 117v. Three upright heads above paired leaves.')

balsam(0,'upper right',(605,121,950,588),'','balsam','Tree with exposed roots beside a man with a flask. Entry identified in simples/folios.tsv, Arsenal 25v.')
balsam(1,'upper left',(251,375,944,1167),'','','Asymmetric branches, short bare strokes on the left. Opening below uncertain.')
balsam(1,'middle left',(159,1270,918,1857),'Altea','','Heading below. Serrated leaves on three tiers of branches.')
balsam(1,'lower left, first',(205,2122,426,2430),'','','Small pointed leaves under a dark patch. Marginal words unresolved.')
balsam(1,'lower left, second',(385,2128,582,2437),'','','Narrow upright shoot between the other two. Marginal words unresolved.')
balsam(1,'lower left, third',(490,1950,910,2480),'','','Three large leaves and finer sprays. The association with the nearby heading at right is unclear.')
balsam(1,'upper right',(985,374,1608,997),'Balsamus','balsam','Tree with small hanging vessels. Name after Wagner, fig. 3.91, PDF p. 119.')
balsam(1,'middle right',(1000,1396,1675,2111),'Balaustia?','','Red-tipped plant over the right column’s second entry. Heading reading tentative.')
balsam(2,'upper left',(147,116,481,295),'Alleluia','','Trifoliate patch under a single heading context. The first line below supplies the name.')
balsam(2,'upper right',(418,159,930,670),'Albatra','','Red fruit clusters. Name tentatively read from the line across the crown.')
balsam(2,'middle left',(87,396,511,805),'Acetosa siu[e] acedula','sorrel?','Leaves with basal points arise from one crown. Heading below.')
balsam(2,'lower right',(387,708,967,1264),'De balsamo|Balsamus','balsam','Tree in an enclosure with a collector. De balsamo opens the index. Wagner, fig. 3.88, PDF p. 118, gives Balsamus.')
balsam(4,'inside walls',(305,428,872,952),'Balsamus','balsam','Heading above. Tree with suspended vessels. The saved b03.jpg detail shows the same subject.')
balsam(5,'upper left',(137,60,648,535),'Vua …|Uva viridis','grapevine','Three dark grape bunches and lobed leaves. Second word unclear in the scan. Reading after Wagner, p. 220, right column.')
balsam(5,'upper right',(508,283,1037,700),'Xilobalsamum','balsam wood','Tree among seven well-like structures. Heading after Wagner, p. 220, right column. Initial letters difficult in the scan.')
balsam(5,'middle left',(133,388,412,996),'Usnen','','Tall serrated plant with fine roots. Name after Wagner, p. 220, right column. Writing across the stem is partly obscured.')
balsam(5,'lower river scene',(382,754,1067,1154),'Xiloaloes','aloeswood?','Pale marks inside the net may be pieces of wood. The text names Xiloaloes and a river. See Wagner, p. 220, right column.','uncertain')
balsam(6,'central tree',(477,221,1448,2086),'','balsam','The collector holds a vessel at the trunk. Saved balsam series. Later comparison, dated by Wagner, PDF p. 54.')
balsam(7,'upper left',(124,182,544,500),'De balsamo|opobalsamo','balsam','Walled tree and containers. Rubric below and simples/folios.tsv, Latin 6823, 25v.')
balsam(7,'facing recto at far right',(950,773,1024,1268),'','','Only a narrow strip of leaves and red colour from the adjoining page is visible.','uncertain')
balsam(8,'upper left',(82,65,597,600),'De xillobalsamo','balsam wood','The first index entry at lower left and the X heading suggest wood of balsam.')

def write(path, fields, records):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer=csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        for row in records:
            assert all('\n' not in str(v) and '\r' not in str(v) for v in row.values())
            writer.writerow(row)

def publish():
    seen=set()
    coverage=[]
    for d,pattern in [(BASE/'women/originals/florence','*.jpg'),(BASE/'simples/originals','*.jpg'),
                      (Path('analysis/north-italy/zodiac/originals/vat4087'),'*.jpg')]:
        for path in sorted(d.glob(pattern)):
            ids=[r['id'] for r in rows if r['original']==str(path)]
            if ids: decision = 'comparison only, post-1500' if path.stem=='b06' else 'indexed'
            elif d.name=='florence':
                n = int(path.stem)
                if n in [58,60,65,67,71,233]: decision='text, possible show-through'
                elif n in [62,69,111,120,229,237]: decision='animals or encounter with snake'
                else: decision='treatment scene, no distinct plant located'
            elif d.name=='vat4087':
                decision='thumbnail screen, no distinct plant located'
                if path.stem in ('0152','0153','0154','0155'):
                    decision='herbs in text, no plant portrait located'
            else: decision={'b03':'detail of b04','b09':'Rome MS 459 f. 33v indexed with Rome',
                            'historia':'Rome catalogue composite','w14':'Wellcome 626 already covered',
                            'w22':'Wellcome 626 already covered'}[path.stem]
            coverage.append(dict(path=str(path),register=sources[path][1],decision=decision,ids='|'.join(ids)))
            seen.update(ids)
    later = {'bnf12322','london197'}
    mackinney.append(rows,sources[mackinney.source])
    for n in mackinney.pages:
        path=f'{mackinney.source}#page={n}'
        ids=[r['id'] for r in rows if r['original']==path]
        decision='comparison only, post-1500' if n==222 else 'indexed'
        coverage.append(dict(path=path,register=sources[mackinney.source][1],decision=decision,ids='|'.join(ids)))
        seen.update(ids)
    assert len(seen)==len(rows)
    write(HERE/'coverage.tsv',['path','register','decision','ids'],coverage)
    index=[r for r in rows if r['book'] not in later]
    write(HERE/'later.tsv', FIELDS, [r for r in rows if r['book'] in later])
    write(HERE.with_suffix('.tsv'),FIELDS,index)
    print(len(index),Counter(r['book'] for r in index),Counter(r['status'] for r in index))

if __name__ == '__main__':
    publish()
