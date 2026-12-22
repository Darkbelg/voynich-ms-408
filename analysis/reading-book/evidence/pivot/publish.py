"""Reproduce the reviewed interruptions in the seventh edition, preserving saved addresses."""
from .check import paired,OUT
from ..model import book,HERE,table,rows,write
from collections import Counter,defaultdict
import hashlib

# Only these four decisions add or withdraw a space within a straight fragment.
intervals={
125003004: ('low','none','Both readers hesitate over the interval before the arch. The space after the whole returning bowl is much wider.'),
139050006: ('folio','space','The lower shaft is clear of the cups on the right, despite a 23 px overlap in the indexed boxes. The sweep over the preceding cups leaves their attachment uncertain.'),
145013025: ('water','none','Both readers hesitate over the 21 px between this descent and the paired shafts. The high left loop reaches over the space.'),
189013035: ('star','space','The bodies separate before the hooked foot, which sits close to the next low mark. Compare the different separation after the hook on f103v and f108v.'),
}

keep={
39005010:'The wide gap precedes a cup and a high return. At writing height both readers place the cup 39005012 left of shaft 39005011. Its thin roof stops just short of the shaft. Check the possibility of a crossing before relying on the indexed order.',
82002019:'Both readers see a gap before a possible crossing. The next two indexed cups may be part of the same form as 82002020. A gap does not decide the number of signs.',
125003005:'The group finishes with a returning bowl. Both readers find a clear gap, but neither can securely identify the tall form that follows.',
139008001:'Small isolated inscription. Both readers see space before the oval but estimate 12 and 19 px. Both question whether the first form is a hook. Keep the division open.',
189013031:'Both readers see about 56–57 px to the tall shaft, well beyond its upper sweep. Similar openings follow marginal stars elsewhere. The preceding and following groups give no secure sentence end here.',
191005017:'Both readers see about 55 px before a low oval. A long parallel on f112r starts one position later, at the shafts. Compare the gap after the descending pocket in both passages.',
191005018:'Both readers see only 4 px between oval and paired shafts. The sequence starting with the shafts recurs at two entry openings. Here start the search one sign earlier as well.',
}

opened={
82001005:'Isolated short group above a much longer line under the foliage. It could be a heading or the first line. No secure division or join.',
136058005:'The short group sits by a head above the blue curve. The next writing starts below that curve. One reader separates them and one leaves continuation open. Check whether the upper group belongs with the writing above.',
139009001:'Both readers see about 14 px after this large initial at body height. Its long right arm extends over the following forms. The arm and shaft leave two plausible divisions.',
145001001:'First long line below the figures. Both readers see about 18–22 px after the shaft at body height. The long right arm spans several low forms. A separate initial and a larger opening group both remain possible.',
139046028:'An isolated inscription by the falling water intervenes in the index. The main text appears to resume at line 46 to its right. Leave this interval unresolved.',
}

def read_units():
    tags=defaultdict(set)
    counts=Counter()
    for rec,u,v in zip(*(table(OUT/name) for name in ('units.tsv','units1.tsv','units2.tsv')),strict=True):
        s,n=int(rec['scan']),int(rec['row'])
        for t in (u,v):assert all(rec[k]==t[k] for k in ('scan','row','last')) and t['evidence']
        counts[u['link'],v['link']]+=1
        if u['link']==v['link']=='separate':
            for key,number in [('role',n),('next_role',n+1)]:
                if u[key]==v[key]=='label':tags[s].add(number)
    assert sum(counts.values())==52 and sum(map(len,tags.values()))==22
    print(counts)
    return {s:sorted(rr) for s,rr in tags.items()}

def detached(pages):
    for s,rr in read_units().items():
        p=pages[s-1]
        assert s==p['scan'] and set(rr)<={n for n,kind,_ in p['lines'] if kind=='line'}
        p['detachedRows']=rr

def main():
    ps=book()
    rs=rows(ps)
    byink={a.ink:(r,a) for rr in rs.values() for r in rr for a in r.sites}
    detached(ps)
    notes=dict(opened)
    for p in ps:
        s=p['scan']
        for n in p.get('detachedRows',[]):
            r=next(r for r in rs[s] if r.kind=='line' and r.n==n)
            why={139:'The group sits by a figure or outlet',145:'The group sits among the figures above the main text',158:'The group sits beside a point of the central ornament'}[s]
            notes[r.sites[-1].ink]=why+'. Both readers separate these inscriptions. Index order alone gives no word space or sentence end.'
    corrections=[]
    archive=[]
    tests=[]
    converted=[[],[]]
    original=HERE/'carry/before/seventh.tsv'
    fresh=not original.exists()
    if fresh:
        assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='2f2716cb43b5a3d6474dd8089a3135eb8837e769813d652152f319995ca610b0'
    previous={} if fresh else {int(t['ink']):t for t in table(original)}
    for ink in sorted([*intervals,*notes,*keep]):
        row,a=byink[ink]
        s=row.s
        p=ps[s-1]
        site=dict(scan=s,row=row.n,ink=ink,part=a.part)
        if fresh:
            d,g,t=p['evidence'][a.idx]
            assert str(a.idx) not in p.get('priorTrial',{})
            archive.append(dict(site,idx=a.idx,decision=d,grade=g,details=t))
        else:
            rec=previous.pop(ink)
            assert int(rec['idx'])==a.idx
            d,g=rec['decision'],rec['grade']
        if ink in intervals:
            batch,after,basis=intervals[ink]
            strength='open' if after=='none' else 'tentative'
            b=row.sites[row.sites.index(a)+1]
            loc,u,v=paired(batch)[ink]
            x,y=a.box,b.box
            assert list(x)==list(map(int,loc['box'].split())) and loc['file']==p['source']
            assert (after=='space')==(u['gap']==v['gap']=='clear')
            ref=dict(scan=s,row=row.n,left=ink,right=b.ink)
            tests.append(dict(ref,x=(x[2]+y[0])//2,y=(x[1]+x[3]+y[1]+y[3])//4,left_center=(x[0]+x[2])//2,right_center=(y[0]+y[2])//2))
            for arr,r in zip(converted,(u,v)):
                arr.append(dict(ref,gap={'clear':'wide','close':'close','doubtful':'unsure'}[r['gap']],px=r['px'],evidence=r['observation']))
        elif ink in notes:
            after,strength,basis='none','open',notes[ink]
            assert g in ('tentative','open','joined')
        else:
            after,strength,basis=d,g,keep[ink]
        corrections.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    prior=list(table(HERE/'review.tsv'))
    if fresh:
        assert not {int(t['ink']) for t in prior}&{x['ink'] for x in corrections}
        write(original,archive)
        write(HERE/'review.tsv',prior+corrections)
    else:
        assert not previous
        assert all({k:str(v) for k,v in t.items()} in prior for t in corrections)
    for suffix,data in zip(('','a','b'),(tests,*converted)):
        write(OUT/f'pivot{suffix}.tsv',data)
    print(Counter((z['grade'],z['strength']) for z in corrections))
if __name__=='__main__':main()

