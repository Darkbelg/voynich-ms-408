"""Apply the second visual assessment to the named locations only."""
from details import *
edits=[]
notes={}
names={d['code']:d['group'] for d in read('../../../parallel/groups.tsv')}
symbols={d['code']:d['symbol'] for d in read('../../../parallel/groups.tsv')}
def hold(i,note):
    assert i not in notes
    notes[i]=('open',note)
def propose(i,reason,*changes):
    d=assessed[i-1]
    assert d['result']=='challenge' and i not in notes
    notes[i]=('revised',reason)
    for offset,other,parts in changes:
        def entry(off):return rows[int(d['position'])+off]
        m=entry(offset)
        b=entry(other) if other is not None else None
        assert not b or (m['run']==b['run'] and abs(other-offset)==1)
        edits.append(dict(scan=m['scan'],ink=m['ink'],also=b['ink'] if b else '',
            prior='|'.join(names[p['code']] for p in ([m,b] if b else [m])),
            parts=json.dumps([[names[code],False,*box] for code,*box in parts],separators=(',',':')),note=reason))
def split(i,offset,x,reason,outer=None):
    m=rows[int(assessed[i-1]['position'])+offset]
    l,t,r,b=outer or [m[k] for k in ('left','top','right','bottom')]
    propose(i,reason,(offset,None,[('G296',l,t,x+1,b),('G296',x-1,t,r,b)]))
def merge(i,first,also,code,reason,box=None):
    v=[rows[int(assessed[i-1]['position'])+off] for off in (first,also)]
    if not box:box=[fn(m[k] for m in v) for fn,k in [(min,'left'),(min,'top'),(max,'right'),(max,'bottom')]]
    propose(i,reason,(first,also,[(code,*box)]))
hold(1,'A short interruption separates the broad left top from the smaller foot. I cannot tell a worn bar from two approaching tips.')
hold(2,'The faint diagonal above the first two turns is interrupted by pale parchment near x2003. A shared top is plausible.')
hold(3,'The left rim almost reaches the right across a thin trace at x2188. I cannot establish a break between them.')
merge(4,0,1,'G2','The thin horizontal over the two feet continues into the dark right tip. I favour G2, with a much paler middle than the ends.')
hold(5,'The top is thin and a possible additional cup extends past the interval on the right. The count before the descending bowl remains unclear.')
split(6,0,1371,'The dark upper lip of the first cup tapers to a point. A light interval separates the next rising tip. Each has a curved foot.')
merge(7,-1,0,'G7','A broad return runs uninterrupted through the shaft into the left curl. There is no separate cup top. The curl remains visible as part of this unusual G7.')
split(8,0,1383,'Two free tips after the raised G5 pair. They touch low before the upright. The old single guide covered both.')
propose(9,'Two small cups meet at their feet. The narrow break above them and the lower lobe of G64 leave no third free cup.',
        (0,None,[('G296',1501,464,1523,491)]),(1,None,[('G296',1520,464,1537,491)]))
propose(10,'Two upper tips are free. The first low return meets the second foot, which stops before the separate lower loop of G64.',
        (0,None,[('G296',676,998,698,1021)]),(1,None,[('G296',695,998,714,1021)]))
merge(11,1,0,'G57','The open pocket continues into the short heavy oblique. Its left rim was also counted as a separate cup.')
split(12,0,1034,'Three free upper ends after G54. The first stops before a short thick bend. The third touches the following shape low down.')
split(13,0,1515,'Two upper tips and two low returns between the shaft and G64. The fine stroke meeting the second tip comes from the line above.',(1495,1194,1530,1215))
split(14,0,1794,'After the raised G5 pair two further cups touch low. Their upper ends remain separate before the uprights.',(1776,1240,1810,1264))
split(15,0,1407,'Two curves with free tops before the enclosed descending pocket. The low contact does not join their tops.',(1390,1490,1421,1512))
merge(16,-1,0,'G4','The pale bar continues across both shafts into the right cup. This is the right foot of G4. A gap precedes G75.')
merge(17,1,0,'G75','Beyond the tall foot the pale bowl closes against the long falling side. There is only one hollow before the fold.')
merge(18,1,2,'G296','After G2 a single open cup touches the next lower lobe. The thin line approaching its tip descends from above.',(1790,2706,1818,2731))
merge(19,2,1,'G4','The low cup begins the bar crossing both tall shafts. It is the left foot of G4, separate from the preceding G2.')
split(20,1,1111,'The first pair shares a bar. Two more tips rise separately beyond it. The last narrow foot ends before the double loop.',(1094,1046,1127,1069))
split(21,0,421,'The tips stand clear above two feet in low contact. A diagonal from the line above crosses the smaller cup near the descending pocket.')
hold(58,'Three feet are clear. A fine trace at x1025–1028 y2145 may bridge the last two or come from touching tips. Both new readers tentatively favour ● ◆. Keep ● ● ● open.')
def compile_results():
    book=Path('../../../parallel/guided-cups.tsv')
    assert len({str(d['ink']) for d in edits})==len(edits)
    save(book,sorted(edits,key=lambda d:int(d['ink'])))
    out=[]
    for i,d in enumerate(assessed,1):
        if d['result']=='challenge':assert i in notes
        status,note=notes.get(i,('supported','') if d['result']=='same' else ('open',''))
        out.append(dict(no=i,scan=d['scan'],ink=d['ink'],ids=d['ids'],kind=d['kind'],previous=d['pattern'],
                  readers=d['result'],action=status,current=d['a_reading'] if status=='revised' else d['pattern'],note=note))
    save('results/verdicts.tsv',out)
    print(collections.Counter((d['kind'],d['action']) for d in out))
    print(len(edits),'primary ids',sum(bool(e['also']) for e in edits),'aliases')
    print('net guides',sum(len(json.loads(d['parts']))-1-bool(d['also']) for d in edits))
if __name__=='__main__':compile_results()
