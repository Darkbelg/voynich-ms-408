"""Crosswalk the earlier photographed association boxes to the book's current positions."""
from base import *
from collections import defaultdict, Counter

# Broad outline classes by F number, from the context plates and description/details.
# A visible leaf with even a small root tuft is mixed. A bare cut stem can remain on a root.
rootforms={2,3,4,50,51,52,53,210,212,213,*range(68,93),95,96,97,*range(99,113)}
leaves={177,185,194,214,215,218,219,220,222,225,226}
unclear={28,32,56,72,73,113,139,148,162,169,180,186,193,206,221,223,227,234,235}
def part(i):
    if i in unclear:return 'unclear'
    if i in rootforms:return 'root'
    if i in leaves:return 'leaf'
    return 'mixed'
def name(i):return figs[i]['id']
def identity(words):
    # A stable key based on the runs, never a spelling.
    return 'L'+'-'.join(words) if words else ''
def metadata(words):
    marks=[l for w in words for l in locs[w]]
    assert len({l['scan'] for l in marks})<=1
    assert all(l['status'] in {'form','open'} for l in marks)
    return dict(label_box=join(bounds(marks)) if marks else '',label_id=identity(words),
                words=join(words),ink=join(l['ink'] for l in marks),codes=join(l['code'] or '?' for l in marks),
                tentative=join(l['ink'] for l in marks if int(l['tentative'])),
                open=join(l['ink'] for l in marks if l['status']=='open'))
def info(s):
    return dict(file='../../../'+photos[s]['file'],yale=photos[s]['yale_original_url'])
def get(i):
    # The upper row cuts through the readers' generous windows at two points.
    ws=[w['word'] for w in candidates(i) if w['word'] not in {'16203406','17500406'}]
    if i==176:ws=['17995401'] # the upper trace is separately recorded
    if i==204:ws=[] # writing on the other surface
    return ws
def status(i):
    if i==204:return 'other leaf'
    if i in [198,199,200,202,203,205,207,208,210]:return 'running text'
    if i==45:return 'shared'
    if i in [37,114,226]:return 'possible continuation'
    if i in [176,180,233]:return 'fragment'
    if i in [60]:return 'traces'
    return {'none':'missing'}.get(old[i]['confidence'],old[i]['confidence'])
assoc={
    37:'Separate lower row, immediately under the last long line. The higher run 16203406 belongs to that line.',
    45:'No distinct candidate. The writing below the leaf of F044 could precede the scalloped green shapes of F045.',
    60:'Lower traces left of F060 and beneath the smaller blade of F059. No resolved position.',
    84:'The short group fits below the continuous writing. The higher run 17500406 belongs with that writing.',
    114:'The last short line beneath the green curl could continue the paragraph wrapping around the stalk.',
    176:'Only the lower level at the fold is retained here. The upper trace is in alternatives.',
    180:'Two positions at the fold. The crease and the drawing on its left make the extent uncertain.',
    204:'The apparent label at the bottom belongs to the underlying surface. See the separate exclusion record.',
    226:'Beneath the large lobes, separated from the rest of the line by a sloping stem. The book puts it in row 1. Could be prose.',
    233:'Only an isolated crescent before the stain. A separate dot below does not establish a label.'
}
# Potential competitors independent of a single best placement. No editorial transcriptions used.
alternatives=[]
def add(ids,ws,role,note):
    if isinstance(ws,int):ws=get(ws)
    else:ws=ws.split()
    assert ws and len(set(figs[i]['scan'] for i in ids))==1
    s=figs[ids[0]]['scan']
    assert all(wk[w]['scan']==s for w in ws)
    alternatives.append(dict(drawings=join(name(i) for i in ids),scan=s,folio=figs[ids[0]]['folio'],role=role,note=note,**metadata(ws),**info(s)))
for i in [1,2,3,4,8,13,14,17,18,20,21,24,25,27,28,30,31,33,40,41,42,43,44,46,47,48,50,59,60,65,88,89,90,91,92,107,111,112,123,124,128,129,175,188,194,218,219,229,230,235,236,237,239,240]:
    add([i+1],i,'neighbour',f'Run placed by {name(i)} could precede or touch the next drawing.')
for i in [7,54,59,60,61,99,127,130,215,216]:
    add([i-1],i,'neighbour',f'Run placed by {name(i)} also close to the preceding drawing.')
for i,k in [(78,73),(78,79),(79,75),(134,139),(194,190),(241,240)]:
    add([k],i,'neighbour',f'Compare the alternative attachment beside {name(i)}.')
for i,words,kind,note in [
    ([7,8],'16111001','shared','Between the hanging blade and the arch.'),
    ([37],'16203501','possible continuation','By green blade beneath the paragraph, also near vessel.'),
    ([59,60],'16311601','traces','Upper row in stain, no assigned position.'),
    ([85,86],'17512201','shared','Between the last two stems on a row with eight groups for seven roots.'),
    ([87,88],'17512601','shared','By the last loop of F087 or before the red head of F088.'),
    ([110,111],'17602501 17602502','shared','Two clusters between two upright stems.'),
    ([126,127],'17711601','shared','On the baseline of the lower group beside F126.'),
    ([126],'17711501 17711601','compound','Could be a two-run label beside F126.'),
    ([176],'17995301','traces','Higher faint marks above the fold run, possibly part of the drawing.'),
    ([180],'17995502','traces','Faint crossing strokes on ridge, separate from the lower rays.'),
    ([204],'18011501 18011502','excluded','Strokes on the other surface under the turned edge.'),
    ([216,218],'18110401','adjacent object','Directly over the blue square between two blades, perhaps for the square itself.'),
    ([240,241],'18210701 18210702 18210801','compound','Two groups could continue on one baseline.'),
]:
    add(i,words,kind,note)
for i,w in [(1,'16110101'),(6,'16110701'),(10,'16111501'),(13,'16210101'),(17,'16210601'),(20,'16211301'),
            (23,'16220101'),(27,'16220601'),(30,'16221101'),(33,'16230101'),(40,'16230701'),(46,'16231301'),(46,'16231401'),
            (50,'16310101'),(55,'16310701'),(58,'16311101'),(62,'16410101'),(65,'16410501 16410502')]:
    add([i],w,'vessel or first drawing','Separate group beside vessel at start of tier. A left-of-stem assignment is possible.')
allfig=[]
for i,r in figs.items():
    s=r['scan']
    ws=get(i)
    assert bool(ws)==(old[i]['box']!='-' and i!=204),i
    assert r['sha256']==photos[s]['sha256']
    allfig.append(dict(id=name(i),scan=s,folio=r['folio'],box=join(box(r['box'])),features=r['features'],part=part(i),status=status(i),
                       note=assoc.get(i,old[i]['note']),**metadata(ws),**info(s),reader=old[i]['ref'],reader_box=old[i]['box'],
                       reader_confidence=old[i]['confidence'],alternatives=join(dict.fromkeys(a['label_id'] for a in alternatives if name(i) in a['drawings'].split() and a['role']!='excluded'))))
if __name__=='__main__':
    save('register.tsv',allfig)
    save('alternatives.tsv',alternatives)
    allws=set(w for a in allfig+alternatives for w in a['words'].split())
    save('positions.tsv',[l for w in sorted(allws) for l in locs[w]])
    print('coverage',Counter(r['status'] for r in allfig))
    print('unassigned 100-399',[(w['word'],w['box']) for w in wk.values() if 100<=int(w['segment'])<400 and w['word'] not in allws])
    print('class by scan',[(s,Counter(r['part'] for r in allfig if r['scan']==s and r['status']=='clear' and not r['open'])) for s in scans])
