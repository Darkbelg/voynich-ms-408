"""Reproduce the ordinary colour details and validate the locations against the current book."""
from pathlib import Path
import hashlib,csv,subprocess,tempfile,json
here=Path(__file__).resolve().parent
a=here.parents[1]
def read(p,sep='\t'):
    with open(p) as f: yield from csv.DictReader(f,delimiter=sep)
def save(p,fields,rows):
    with (here/p).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)

sources={int(r['order']):r for r in read(a/'dictionary/10-review/corpus/sources.csv',',')}
items={
 '79v-upper':(144002008,144002013),'79v-lower':(144033025,144033031),
 '79r-upper':(143012006,143012011),'79r-lower':(143026012,143026017),
 '80v':(146026001,146026007),'82v-upper':(150012021,150012026),
 '82v-lower':(150029011,150029016),'83r':(151034016,151034021),'84v':(154038001,154038006),
 '75v-long':(136052001,136052013),'80v-long':(146031017,146031029),
 '72v':(131061001,131061005),'76r':(137046028,137046032),
 '80r':(145031026,145031030),'96v':(174011006,174011010),
 '99r-upper':(175011011,175011015),'99r-lower':(175012011,175012019),
 '84r-a':(153012037,153012043),'84r-b':(153013006,153013012),
 '84r-c':(153019040,153019047),'84r-d':(153024033,153024040),
 '58r-a':(115005030,115005034),'58r-b':(115009021,115009025),
 'middle9':(130202001,130202003),'middle10':(130203001,130203007),
 'outer11':(130170001,130170005),'outer12':(130158001,130158006)}
scans=sorted({x//1000000 for x,y in items.values()})
book=a/'parallel'
d=a/'dictionary/10-review/visual/symbols/current'
held={int(r['ink']) for r in read(d/'held.tsv') if int(r['scan']) in scans}
key={r['code'] for r in read(d/'key.tsv')}
outside={int(r['ink']) for r in read(book/'outside.csv',',')}
locations={int(r['ink']):r for r in read(d/'locations.tsv') if int(r['scan']) in scans}
words={int(r['word']):r for r in read(d/'words.tsv') if int(r['scan']) in scans}
with subprocess.Popen(['node',book/'inventory.cjs',*map(str,scans)],stdout=subprocess.PIPE) as p:
    marks=[json.loads(line) for line in p.stdout]
    assert p.wait()==0

paths={}
records=[]
for n in scans:
    r=sources[n]
    f=a.parent/r['file']
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    paths[n]=f
    records.append([n,r['yale_label'],'../../../'+r['file'],r['yale_original_url'],r['institution'],
                    r['image_id'],r['retrieved'],'2026-12-24' if n not in (115,130,131,153,154,175) else '',r['sha256']])
save('sources.tsv','scan folio file original institution yale_id original_retrieval restored sha256',records)

def v(*args):subprocess.run(['vips', *map(str,args)],check=True)
out=here/'ink'
out.mkdir(exist_ok=True)
rows=[]
for tag,(i,j) in items.items():
    ms=[m for m in marks if i<=m['id']<=j]
    assert [m['id'] for m in ms]==list(range(i,j+1))
    for m in ms:
        assert not outside.intersection([m['id'],*m['aliases']])
        loc=locations[m['id']]
        assert m['code'] in key and m['code']==loc['code'] and m['id'] not in held
        assert int(loc['word'])==m['word'] and loc['variant']==(m['variant'] or '')
    n=ms[0]['scan']
    l,t,r,b=zip(*(m['box'] for m in ms))
    refs=list(dict.fromkeys(m['word'] for m in ms))
    rows.append([tag,n,ms[0]['line'],i,j,min(l),min(t),max(r),max(b),
       ' '.join(map(str,refs)),' '.join(words[w]['before'] for w in refs),words[refs[-1]]['after'],
       ' '.join(words[w]['status'] for w in refs)])
    v('crop',paths[n],out/(tag+'.png'),min(l)-122,min(t)-106,max(r)-min(l)+244,max(b)-min(t)+212)
save('sites.tsv','detail scan row first last x1 y1 x2 y2 book_runs before_each after_last status',rows)
v('crop',paths[130],out/'cancer.png',5900,240,1250,1430)
with tempfile.TemporaryDirectory() as tmp:
    temp=Path(tmp)
    def pair(name,w,h,top,bottom,scale):
        for slot,(num,x,y) in enumerate((top,bottom)):
            v('crop',paths[num],temp/f'{slot}.v',x,y,w,h)
        v('arrayjoin',f'{temp}/0.v {temp}/1.v',temp/'both.v','--across',1,'--shim',6,'--background','255 255 255')
        v('resize',temp/'both.v',here/(name+'.png'),scale)
    pair('79v',306,124,(144,1795,2379),(144,1308,389),2.5)
    v('crop',paths[175],temp/'99.v',806,2259,604,208)
    v('resize',temp/'99.v',here/'99r.png',1.8)
    v('crop',paths[175],out/'99r.png',419,2040,1380,590)
    pair('84r',362,124,(153,1380,2527),(153,1662,1427),2)
    pair('58r',224,103,(115,1670,598),(115,1505,819),2.5)
    pair('repeat',650,125,(136,459,2454),(146,1562,2291),1.6)
