"""Enumerate display matches without skipping inconvenient characters or gaps."""
from pathlib import Path
import collections as co, csv, subprocess, re, sys, itertools
HERE=Path(__file__).resolve().parent
A,B="▲■✦▼▼▷","▲■◆▲◈"
AB=A+B
def rows(file,delim='\t'):
    with open(HERE/file) as f: yield from csv.DictReader(f,delimiter=delim)
def save(file,items):
    with open(HERE/file,'w') as f:
        out=csv.DictWriter(f,fieldnames=items[0],delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(items)
def make():
    meta={(int(r['scan']),int(r['word'])):r for r in rows('../../dictionary/10-review/visual/symbols/words.tsv')}
    raw=subprocess.check_output(['node',str(HERE/'../display.cjs'),*map(str,range(1,214))],text=True)
    by=co.defaultdict(list)
    for l in raw.splitlines():
        p=l.split('\t')
        by[int(p[0]),int(p[1])].append(p)
    print('scans, runs, components, missing rows',len(set(i for i,j in by)),len(by),sum(map(len,by.values())),len(by.keys()-meta.keys()),len(meta.keys()-by.keys()))
    out=[]
    for n,w in sorted(by):
        pp=by[n,w]
        t=''.join(m[5] for m in pp)
        r=meta.get((n,w),{})
        flags=' '.join(k for k in ['features','span'] if r.get(k)) or ('unindexed' if not r else '')
        if r and int(r['segment'])>=900: flags+=' extra'
        if any(m[11]=='1' for m in pp):flags+=' detail'
        out.append(dict(scan=n,run=w,segment=r.get('segment',w//100%1000),signs=t,codes=' '.join(m[4] or m[3] for m in pp),tentative=''.join(m[6] for m in pp),flags=flags.strip(),
          box=r.get('box',''),angle=r.get('rotation',''),before=r.get('before',''),after=r.get('after',''),inks=' '.join(m[2] for m in pp)))
    save('inventory.tsv',out)
def hits():
    data=list(rows('inventory.tsv'))
    streams=co.defaultdict(list)
    for r in data:streams[r['scan']].append(r)
    byrun={r['run']:r for r in data}
    wheels=co.defaultdict(list)
    for r in rows('../centres/rings.tsv'):wheels[r['folio'],r['band']].append(byrun[r['run']])
    for (f,b),rs in wheels.items():streams[f+'-'+b]=rs+rs[:10]
    # One insertion, deletion or substitution for the whole candidate.
    choices=[AB[:k]+'.'+AB[k+1:] for k in range(len(AB))]
    choices+=[AB[:k]+'.'+AB[k:] for k in range(1,len(AB))]
    choices+=[AB[:k]+AB[k+1:] for k in range(len(AB))]
    reg=re.compile('(?=('+'|'.join(choices)+'))')
    allhits={}
    for stream,rs in streams.items():
        raw=''.join(r['signs'] for r in rs)
        coords=[(i,k) for i,r in enumerate(rs) for k in range(len(r['signs']))]
        def record(p,t,key):
            q=p+len(t)-1
            x,xi=coords[p]; y,yi=coords[q]
            sub=rs[x:y+1]
            ns=[r['run'] for r in sub]
            n=sub[0]['scan']
            ident=(n,ns[0],xi,ns[-1],yi,key)
            if ident in allhits:return
            joined=len(set(r['segment'] for r in sub))>1
            bound=xi==0 and yi==len(sub[-1]['signs'])-1
            words=[r['signs'] for r in sub]
            whole=(bound and ((key in ('A','B') and len(sub)==1) or (key in ('AB','BA') and words==([A,B] if key=='AB' else [B,A]))))
            flag=' '.join(sorted(set(r['flags'] for r in sub if r['flags'])))
            tentative='1' in ''.join(r['tentative'] for r in sub)[xi:xi+len(t)]
            gap=' '.join(r['before'] for r in sub)+' '+sub[-1]['after']
            allhits[ident]=dict(key=key,scan=n,run=ns[0],end=ns[-1],offset=xi,text=t,groups=' '.join(words),whole=int(whole),bounds=int(bound),across=int(joined),flag=flag,tentative=int(tentative),gaps=gap,ink=sub[0]['inks'].split()[xi],last=sub[-1]['inks'].split()[yi],boxes=' / '.join(r['box'] for r in sub),angle=sub[0]['angle'],stream=stream)
        for key,t in zip(['A','B','AB','BA'],[A,B,AB,B+A]):
            for m in re.finditer('(?=('+t+'))',raw):record(m.start(),t,key)
        for m in reg.finditer(raw):
            p,t=m.start(),m.group(1)
            if AB in raw[max(0,p-1):p+len(t)+1]: continue
            record(p,t,'near')
        for p in (i for i in range(len(raw)-10) if '?' in raw[i:i+11]):
            t=raw[p:p+11]
            if t.count('?')<=3 and all(a==b or a=='?' for a,b in zip(t,AB)):record(p,t,'unresolved')
    keep=list(allhits.values())
    save('hits.tsv',keep)
    for key in ['A','B','AB','BA','near','unresolved']:
        h=[r for r in keep if r['key']==key]
        print(key,len(h),co.Counter((r['whole'],r['across'],r['tentative'],r['flag']) for r in h))
        if key in ['A','B']: continue
        for r in h: print(r['run'],r['end'],r['groups'],r['text'],r['ink'],r['gaps'],r['angle'])
if __name__=='__main__':
    if '--reuse' not in sys.argv:make()
    hits()
