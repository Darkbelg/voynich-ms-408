"""Apply the visual pass after build.py and cluster.py. Keep raw proposals recoverable."""
from pathlib import Path
from collections import Counter, defaultdict
import json
here=Path(__file__).resolve().parent
def read(name):return json.loads((here/name).read_text())
def write(name,data): (here/name).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
data=read('atlas.json')
sets=read('sets.json')
rows={r[0]:r for r in data['rows']}
if 'reviewed' in data:
    for key,r in read('before-review.json').items():
        rows[int(key)][:]=r
labels={f[0]:f[3] for p in (here.parent/'pages').glob('*.json') for f in read(p)['forms']}
saved=read('../decisions.json')['decisions']
board=read('../board.json')
for k,d in saved.items():
    if k.startswith('ink-') and int(k[4:]) in labels and d['label']:labels[int(k[4:])]=d['label']
for i,k in board.items():
    if k in saved:labels[int(i)]=saved[k]['label']
before={}
notes={}
held='Held aside'
def revise(n,why,g=None,refs=None,delta=None):
    r=rows[n]
    before.setdefault(n,r[:])
    if g:r[3]=g
    if refs:r[4:8]=[labels[j] for j in refs]+refs
    if delta:r[2]=[x+y for x,y in zip(r[2],delta)]
    if why:notes[n]=why

# Only relabel individual locations actually examined. For groups of approximate
# neighbours, adjust the suggested comparisons without assigning a group.
for i,grp in enumerate(sets,1):
    refs=None
    if i in (1,2,105,108,109,135):refs=[893,87]
    if i in (16,17,18,89,90,91):refs=[601,303]
    if refs:
        for n in grp:revise(n,None,refs=refs)
for n in [61342,64048,67689,119901,67070,16039,96853,58741,106450,110545,55204,126884,124505,48874,113733,11979,12616,9742]:
    x,y,a,b=rows[n][2]
    revise(n,'Left triangular head with a descending shaft. The small oval on the right can be indexed separately.',
           'Group 1',[893,87],[-10,-7,0,max(0,68-(b-y))])
for n in [8351,32363,5308,85572,99662,126744,91883,38734,4972,66219,9921,8265,90294,65413,51163,88408,121740,71957]:
    revise(n,'The shorter right upright turns back toward the longer left shaft.','Group 7',[601,303],
           {5308:[-24,-10,0,20],32363:[-5,-14,0,5],8351:[-10,-9,0,8]}.get(n))
for n in [4060,125769,73137,11231]:
    revise(n,'An additional low bar runs across the long shaft beneath the return.','Crossed return',[303,601],
           [-1,-8,19,6] if n==4060 else None)
revise(53183,'Two shafts cross the low bar.','Group 4',[779,303])
for n,delta in {32601:[62,14,-1,27],3738:[-9,-10,0,0],4733:[0,-22,0,0],85233:[0,-12,0,4],98355:[-5,-12,3,4],51540:[-4,-14,0,0]}.items():
    revise(n,'Upper loop, lower hook to its left and a fine stroke below. The hook may include the preceding stroke.','Group 799',[799,813],delta)
for n,refs in {24421:[799,75],8876:[799,64],1605:[813,75],66803:[601,303],79152:[303,601],124835:[601,303],5319:[601,582]}.items():
    revise(n,'The boundary of this form is uncertain. Check the surrounding strokes on its own line.',held,refs,
           {66803:[0,-33,39,0],79152:[0,-9,0,4],124835:[-24,-11,0,0],8876:[0,-6,0,11],24421:[0,-11,0,0],1605:[-5,-12,0,0]}.get(n))
for n in [77093,81005,128477,46279]:
    revise(n,'Possible stain, edge, paint or marginal mark. Excluded from the sign groups.',held)
for n,r in rows.items():
    if r[1]==206:revise(n,'Short notes on the final leaf. Kept apart for comparison.',held)
# Link near-identical rectangles to pre-existing assignments, including withheld
# examples. Do not silently duplicate the reviewer's work in the review sets.
def overlap(a,b):
    def size(r):return max(0,r[2]-r[0])*max(0,r[3]-r[1])
    i=size([max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])])
    return i/(size(a)+size(b)-i)
by_scan=defaultdict(list)
for i,k in board.items():
    if k not in saved or not saved[k]['label']:continue
    e=saved[k]['evidence'][0]
    by_scan[int(e['scan'])].append((int(i),e['area']))
links={}
for n,r in rows.items():
    score,i=max(((overlap(r[2],area),i) for i,area in by_scan[r[1]]),default=(0,None))
    if score>=.5:
        links[n]=i
        revise(n,f'Overlaps earlier reference {i}. See the saved decision on the Board.',labels[i])
# The tall neighbouring strokes and raised marks are sometimes clipped by
# search boxes. Checked separately against Board crops, on the same scan.
extra={78036:3,95610:7,47837:9,47834:12,78983:15,97440:19,4155:26,3879:27,
       3823:29,3794:30,3806:30,3946:36,3948:35,3964:37,3975:37,4165:43,
       4167:44,4201:45,4270:48,4767:52,95842:66,47060:68}
for n,i in extra.items():
    record=saved[board[str(i)]]['evidence'][0]
    assert rows[n][1]==int(record['scan']) and overlap(rows[n][2],record['area'])>0,(n,i)
    links[n]=i
    revise(n,f'Part of earlier reference {i}. The Board preserves the original rectangle.',labels[i])
    if n in (95610,78983,4201,47060,95842,47834):
        rows[n][2]=record['area'][:]
# The two very broad saved forms have several small search hits underneath.
# Retain the component guides. Do not treat them as new whole-form questions.
for i,parts in [(70,[4563,4567]),(71,[4749,4770,4771,4780,4781])]:
    for n in parts:
        links[n]=i
        revise(n,f'Partial view. See the wide span at {i} on the Board.',held)
buckets=[[n for n in grp if rows[n][3]==held and n not in links and rows[n][1]!=206] for grp in sets]
used={n for grp in buckets for n in grp}
for n,r in rows.items():
    if r[3]!=held or n in used or n in links or r[1]==206:continue
    # Keep missed detections and ambiguous surfaces out of the cluster centres.
    winner=max(range(len(buckets)),key=lambda i: sum(rows[j][4:6]==r[4:6] for j in buckets[i][:20]))
    buckets[winner].append(n)
data.update(cases=read('cases.json'),sets=buckets,reviewed=notes,links=links)
write('before-review.json',before)
write('atlas.json',data)
print(len(links),links)
print('hand',Counter(labels[i] for i in range(72,1068)))
print('searched',Counter(r[3] for r in rows.values()))
print('clusters',len(buckets),sum(map(len,buckets)),min(map(len,buckets)))
print('final',sum(r[1]==206 for r in rows.values()))
print('references',[(i,labels[i]) for i in (893,87,601,303,779,797,799,813,75,64)])
