"""Re-examine the F103/105/108 caption ending and the contexts hypothesised for V24."""
from pairs import *
tail=g('G63 G57 G63 G75')
rows=[];ends=[];summ=[]
for k,r in fig.items():
    if r['status']!='clear' or r['open'] or r['tentative'] or not r['codes']:continue
    a=g(r['codes'])
    ends.append(dict(drawing=k,part=r['part'],scan=r['scan'],folio=r['folio'],box=r['label_box'],ink=r['ink'],codes=r['codes'],match=int(a[-4:]==tail),
                     before=join(a[:-4]) if a[-4:]==tail else ''))
save('ending.tsv',ends)
for ex in [True,False]:
    print('exclude 176?',ex,Counter((r['part'],r['match']) for r in ends if not(ex and r['scan']=='176')))
queries2=[r for r in fig.values() if r['scan']=='176' and r['status'] in {'clear','uncertain'} and not r['open'] and not r['tentative'] and r['codes']]
for sc,lo,hi in [(79,8,11),(188,5,7),(176,5,8)]:
    groupid=f'{sc} rows {lo}-{hi}'
    for key in queries2+[
        dict(id='F103_remainder',status='explore',codes='G87 G296 G296 G296'),
        dict(id='F108_remainder',status='explore',codes='G87')]:
        t=g(key['codes'])
        idx=key['id']
        source=key.get('words','')
        whole=window=0
        for line in layout[sc]:
            if line[0].kind!='line' or not lo<=line[0].line<=hi: continue
            for i in range(len(line)-len(t)+1):
                mm=line[i:i+len(t)]
                if any(not m.certain or m.word in suppressed for m in mm):continue
                if book.seq(mm,False)!=t:continue
                if not all(q.seg==mm[0].seg for q in mm):continue
                window+=1
                w=mm[0].before and mm[-1].after
                whole+=w
                rows.append(dict(scan=sc,rows=groupid,drawing=idx,role=key['status'],own=int(idx[:4] in [f'F{d}' for d in range(103,109)]),
                     codes=key['codes'],whole=int(w),line=mm[0].line,ink=book.addr(mm),box=book.boxes(mm),words=join(dict.fromkeys(m.word for m in mm))))
        summ.append(dict(scan=sc,rows=groupid,drawing=idx,role=key['status'],codes=key['codes'],window=window,whole=whole))
save('v24-contexts.tsv',rows)
save('v24-test.tsv',summ)
targets=defaultdict(set)
for d in book.rows(HERE/'hits.tsv'):targets[d['mode'],d['label']].add(d['target'])
for a in book.rows(HERE/'pairs.tsv'):
    if a['mode']=='strict' and a['attachment']=='clear' and a['rarity']=='scarce' and all(targets[a['mode'],a[k]] for k in ('query1','query2')):
        print(a['left'],sorted(targets['strict',a['query1']]),a['right'],sorted(targets['strict',a['query2']]))
# How often does the last oval of the three-place F106 fall across a gap?
f106=[]
for sc,ll in layout.items():
    for line in ll:
        for i in range(len(line)-2):
            seq=line[i:i+3]
            if book.seq(seq,False)!=g(fig['F106']['codes']) or any(m.seg!=seq[0].seg or not m.certain for m in seq):continue
            a,b,c=seq
            if b.strict!='G13.2':continue
            f106.append(dict(scan=sc,row=a.line,kind=a.kind,ink=book.addr(seq),box=book.boxes(seq),words=join(m.word for m in seq),
                             after_first=int(a.after),after_second=int(b.after),before_first=int(a.before),after_third=int(c.after),
                             box_distance=c.box[0]-b.box[2],whole=int(a.before and c.after and not a.after and not b.after)))
save('f106.tsv',f106)
print('F106 boundaries',Counter((d['kind'],d['after_second'],d['whole']) for d in f106))
