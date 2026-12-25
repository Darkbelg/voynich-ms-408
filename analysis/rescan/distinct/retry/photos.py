"""Prepare offline comparison of the source photographs. Use libvips for source windows."""
from pathlib import Path
import base64,csv,hashlib,html,io,subprocess,tempfile
h=Path(__file__).resolve().parent
a=h.parents[2]
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(file,rows):
    with (h/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def hashed(p):
    x=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024**2),b''):x.update(chunk)
    return x.hexdigest()
def b64(p):return base64.b64encode(p.read_bytes()).decode()
registry={int(r['scan']):r for r in read(a/'rescan/shared/sources.tsv')}
restore={13,18,51,54,55,165,170,172,179}
for study in ['names','trace']:
    for r in read(h.parent/study/'sources.tsv'):
        if r['retrieved']=='2026-12-25' and r['scan'].isdigit():restore.add(int(r['scan']))
files={}
sources=[]
for scan in [7,13,18,46,51,54,55,66,78,80,88,109,110,111,127,128,129,130,136,139,143,146,149,164,165,169,170,172,174,175,176,178,179,180,189]:
    r=registry[scan].copy()
    r['local']='../'+r['local']
    if scan in restore:r['retrieved']='2026-12-25'
    f=h/r['local']
    assert hashed(f)==r['sha256'],scan
    files[scan]=(f,r)
    sources.append(r)
for r in read(a/'herbal-index/sources.tsv'):
    if Path(r['original']).name not in ['m873.'+s+'.jpg' for s in ['061v','066r','069r','069v']]:continue
    path='../../../../'+r['original']
    if any(z['local']==path for z in sources):continue
    assert hashed(h/path)==r['sha256']
    sources.append(dict(scan=Path(path).stem,local=path,original=r['url'],sha256=r['sha256'],institution=r['institution_or_author'],retrieved='2026-12-25',version=r['version_or_location']))
assert len(sources)==len(files)+4
save('sources.tsv',sources)
# The rectangles use native TIFF coordinates. The one turned strip is a display crop in the rotated window.
d=tempfile.TemporaryDirectory()
out=Path(d.name)
def vip(*args):subprocess.run(['vips',*map(str,args)],check=True)
items=[]
def plate(n,title,where,scan,rect,note,lines=(),wide=False):
    x,y,w,l=rect
    f,r=files[scan]
    dst=out/(n+'.png')
    vip('crop',f,dst,x,y,w,l)
    detail=''
    if n=='bull':
        vip('rotate',dst,out/'turn.png',162)
        vip('crop',out/'turn.png',dst,134,175,262,142)
        w,l=262,142
        detail=' · rotated 162° clockwise'
    marks=''.join(f'<b class="{style}" style="left:{(x1-x)*100/w:.3f}%;width:{(x2-x1)*100/w:.3f}%;top:{(y1-y)*100/l:.3f}%" title="{legend[style]}"></b>' for style,x1,x2,y1 in lines)
    data=b64(dst)
    items.append(dict(plate=n,scan=scan,ink=where,original_window=' '.join(map(str,rect)),view='rotate 162 clockwise then 134 175 262 142' if detail else 'original',png_sha256=hashed(dst)))
    return f'''<figure class="{'wide' if wide else ''}" id="{n}"><figcaption>{title}</figcaption>
<button class="view" aria-label="Enlarge {title}"><img width="{w}" height="{l}" alt="{title}" src="data:image/png;base64,{data}">{marks}</button>
<p>{note}</p><small>{where}{detail}<br><a href="{r['local']}">Local TIFF</a> · <a href="{r['original']}">Yale</a> · x{x}–{x+rect[2]}, y{y}–{y+rect[3]}</small></figure>'''
legend={'name':'F069 · plant of f33v under the premise','four':'F073 · four positions','tail':'Three following positions','m':'Other comparison'}
def group(num,anchor,head,lead,*plates):
    return '<section id="'+anchor+'"><h2><span>'+num+'</span>'+head+'</h2><p class="lead">'+lead+'</p><div class="grid">'+''.join(plates)+'</div></section>'
body=group('01','pair','The same two groups in the same order',
'Take the red root’s caption as the name of the plant on f33v. Look four places to its right on each page. The second match is the short group next to the open tubes. The three intervening entries do not give a matching list.',
plate('shelf','f99r · upper row of small drawings','175103001–005 and 175108001–004',175,(600,74,1080,304),'Start at the red root. Pass the pale root, the ribbed one and the hooked one to reach the tubes. The intervening writing includes damaged signs and a caption in two parts.',[('name',691,834,213),('four',1453,1567,247)],True),
plate('row','f33v · row 8 of the large plant','66008001–005 and 66008019–022',66,(593,1193,1138,224),'The first group opens the row. The second comes after three other groups. Its tall left tip appears free. Compare the next row of images before assigning it a meaning.',[('name',646,794,1311),('four',1396,1531,1361)],True),
plate('far','f33v · the writing on both sides of the two stems','66008001–028, 66022001–006 and 66030001–009',66,(565,1101,2090,424),'Farther right, the group over the open tubes has a counterpart with one extra descending curl. The drawings interrupt the writing. It is unsafe to read these separate stretches as one continuous list.',[('name',646,794,1311),('four',1396,1531,1361),('four',2432,2561,1394),('m',2561,2586,1436)],True),
plate('outer','f99r · the first and last captions','175102001–005 and 175111001–005',175,(360,71,2015,343),'Both outer captions have the extra mark in the index. The last descent at the right is faint. The open tubes sit between the two outer captions.',[('four',430,548,212),('m',564,587,236),('name',691,834,213),('four',1453,1567,247),('four',2113,2254,274),('m',2255,2283,289)],True))
body+=group('02','stem','A longer repetition on f33v',
'Two lines above, the four positions beside the tubes occur on both sides of the green stem. Each time the same three positions follow. Between the two occurrences those last three also appear without the four in front.',
plate('both','f33v · across the green stem','66006011–024 and 66020001–007',66,(1095,1020,1100,304),'The first and last coloured stretches are the comparison. Look for an extra set of three in the middle. One more group follows that set before the stem.',[('four',1168,1306,1202),('tail',1323,1438,1239),('tail',1477,1598,1254),('four',1841,1971,1207),('tail',1991,2118,1259)],True),
plate('left','f33v · left of the stem','66006011–017',66,(1135,1093,343,170),'The first ring has a light break. The low arch beneath the tall arm may have a break too.',[('four',1168,1306,1202),('tail',1323,1438,1239)]),
plate('right','f33v · right of the stem','66020001–007',66,(1800,1100,356,178),'The horizontal connector over the two cups on the right is pale. The tall sign on the left has a free tip.',[('four',1841,1971,1207),('tail',1991,2118,1259)]),
plate('tubes','f99r · beside the open tubes','175108001–004',175,(1378,90,280,229),'The four shapes stand alone. The right stem touches the low arch, unlike the space visible on f33v.',[('four',1453,1567,247)]),
plate('leaf','f101v · near a split leaf','179104001–004',179,(770,792,320,213),'A rival opening, F177. A ring and crossed loop replace the arch and high hook. This is the opening to compare below.',[('m',866,977,972)]))
other=[('56r',111,'111006001–007',(1637,710,393,199)),('94r',169,'169011001–007',(660,902,321,167)),('95r2',170,'170039013–019',(6058,845,453,163)),('95v1',172,'172007023–029',(1511,835,433,143))]
body+=group('03','other','Where the same seven turn up',
'Four more large-plant panels contain the sequence in the working index. Only f33v has two copies. Compare the upper left tip of each tall sign and the space before the last three.',
*[plate('q'+p,'f'+p,ink,s,box,note) for (p,s,ink,box),note in zip(other,['The free left tip agrees with both f33v copies. A blue flower separates the group from other writing.','The tall sign has a left loop. The two indexed groups nearly touch in projection.','The first ring comes after an extra triangle. The tall sign appears to have a left loop.','A small left loop, a possible separate slant and a much wider gap distinguish this example.'])])
body+=group('04','wheels','The two parts turn up in different combinations',
'Compare how the first four and last three change partners. At the top, the last three resemble the ending on f33v. Below, the opening resembles the four near the tubes, with a different left tip. Neither wheel supplies a date for the plant.',
plate('ram','f71r · first inner figure beside the ram','129028001–007',129,(1053,1084,373,209),'A small triangular eye lies over the first ring. The gap before the two cups is about 13 pixels.',[('m',1120,1248,1233),('tail',1253,1351,1256)]),
plate('herb1','f55r · end of row 6','109006017–023',109,(1015,710,390,182),'Here the upper tip is free. The two cups to the right have a faint, possibly interrupted bar.',[('m',1081,1194,840),('tail',1227,1332,853)]),
plate('bull','f71v · third inner figure beside the bull','130029001–007',130,(1080,1650,400,384),'Read after turning. Two tall shafts, a low arch and high hook. The two cups to the right have an extra raised mark.'),
plate('herb2','f55r · last row','109013011–022',109,(855,1201,635,190),'The first four resemble the ram opening. The next seven resemble the bull inscription. Another low group follows closely.',[('m',900,1021,1334),('four',1047,1187,1334),('m',1215,1351,1334)]),
plate('pool1','f77r · row 10','139011018–028',139,(1199,584,511,192),'A triangle before the first ring and a wide gap after the crossed loop.',[('m',1396,1505,715),('tail',1546,1652,729)]),
plate('pool2','f80v · row 42','146042016–026',146,(1491,2923,540,200),'The same triangle and a gap in the same place. The bar to the right is patchy.',[('m',1708,1822,3059),('tail',1850,1970,3059)]),
plate('star','f106r · end of row 16','189016035–046',189,(1790,1114,646,183),'As on the last row of f55r, the opening near F177 comes before the one near F073. The first tip is free, the second has a small loop. The ending differs.',[('m',1895,2004,1254),('four',2041,2162,1245)],True))
body+=group('05','poppy','Where the poppy comparison breaks',
'At the end of f44v line 7, three ring and crossed-loop pairs precede a descending pocket. The proposed name starts at the second pair. Elsewhere the closest repeated stretch starts earlier and stops partway into the proposed name.',
plate('capsule','f44v · line 7','88007012–020',88,(1515,810,431,197),'The strongest gap falls before the last two pairs and the descending pocket.',[('m',1724,1883,955)]),
plate('fork','f99r · beside the fork','175117001–005',175,(709,1027,324,213),'The first oval is open. “Poppy” also depends on the separate identification of the capped heads on f44v.',[('m',790,927,1175)]),
plate('first','f101r · line 10','178010001–014',178,(3134,1722,620,207),'The middle gap cuts the proposed short name in two.',[('m',3440,3489,1888),('m',3526,3581,1888)]),
plate('second','f101r · line 11','178011041–045',178,(4701,1814,327,154),'The next two cups are closer to the second pair than the pairs are to each other.',[('m',4773,4829,1925),('m',4842,4903,1925)]),
plate('third','f101r · line 12','178012048–055',178,(5131,1887,402,187),'After the damaged loop the readers saw two possible cups. Neither could identify the required descending pocket.',[('m',5191,5242,2005),('m',5259,5317,2005)]),
plate('rival','f79r · rows 36–38','143036007–010, 143037002–007, 143038002–005',143,(412,2494,544,277),'All three lines divide between the two pairs. The fourth shape of the middle comparison has a long tail down-left.'))
save('photos.tsv',items)
(h/'index.html').write_text((h/'layout.html.in').read_text().replace('<!--evidence-->',body))
