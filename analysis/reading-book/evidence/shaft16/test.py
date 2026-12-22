"""Numerical leads only. Reproduce from analysis/reading-book with python3 -B -m evidence.shaft16.test."""
from ..slot16.base import edition, BAN, rows, HERE, ROOT, gap, full, table, write
from collections import Counter, defaultdict
from statistics import median
from itertools import groupby
import csv, re, random
from itertools import combinations
OUT=HERE/'shaft16'
VIS=ROOT/'analysis/dictionary/10-review/visual'
TARGET=18021012
def record(a):
    if a is None:return ''
    return full(a)+('?' if not a.codes and full(a)!='?' else '')
def box(a):
    return ' '.join(map(str,a.box)) if a else ''
def get_votes():
    votes=defaultdict(list)
    for project in ('cupend','cupnumber','distances','flanks','hidden','pivot','pockets','progression','slot16','succession'):
        for i,t in enumerate(table(HERE/project/'observations.tsv'),2):
            keys='gap' if 'gap1' in t else 'vote'
            votes[int(t['ink'])].append(dict(study=project,line=i,
                vote1=t[keys+'1'],vote2=t[keys+'2'],px1=t['px1'],px2=t['px2'],
                read1=t.get('reading1',t.get('first','')),read2=t.get('reading2',t.get('second','')),
                use1=t.get('use1',''),use2=t.get('use2','')))
    return votes
def main():
    loc=defaultdict(list)
    for t in table(VIS/'symbols/current/locations.tsv'):
        if t['code'] in ('G7','G6','G75','G2') or t['status']!='form':loc[int(t['ink'])].append(t)
    review={int(t['ink']):t for t in table(VIS/'g7/catalogue.tsv')}
    possible={int(t['ink']):t for t in table(ROOT/'analysis/parallel/review/shortlist.tsv') if re.search(r'\bG[67]\b',str(t))}
    votes=get_votes()
    out=[]; audit=[]; checked=[]; candidates=[]
    ps=edition()
    for s,rr in rows(ps).items():
        p=ps[s-1]
        for r in rr:
            ok=(s not in BAN and 3<=s<=206 and r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[]))
            for _,seg in groupby(r.sites,key=lambda a:a.seg):
                u=list(seg)
                for i,x in enumerate(u):
                    ms=[m for m in x.ms if m[1] in ('G7','G6')]
                    if not ms and x.ink not in possible: continue
                    a=u[i-1] if i>0 else None
                    b=u[i+1] if i+1<len(u) else None
                    c=u[i+2] if i+2<len(u) else None
                    q=review.get(x.ink,{})
                    t=possible.get(x.ink,{})
                    pre=loc[x.ink]
                    if ms: assert all(any(z['code']==m[1] and z['variant']==m[2] for z in pre) for m in ms), x.ink
                    row=dict(scan=s,folio=p['label'],row=r.n,kind=r.kind,eligible=int(ok),ink=x.ink,
                             before=record(a),site=record(x),after=record(b),second=record(c),box=box(x),
                             word=' '.join(sorted(set(z['word'] for z in pre))),aliases=' '.join(z['aliases'] for z in pre).strip(),
                             reviewA=q.get('a',''),reviewB=q.get('b',''),review=q.get('review',''),
                             held1=t.get('reader1',''),held2=t.get('reader2',''),reason=t.get('reason_held',''),
                             note=' '.join(z['note'] for z in pre).strip(),local=str(ROOT/p['source']),yale=p['yale'])
                    audit.append(row)
                    if not(ok and a and b and x.codes in ((7,),(6,))):continue
                    k=i+1+int(x.codes==(7,) and b.codes==(2,))
                    def flank(n):
                        v=u[i-n:i]+u[k:k+n]
                        return ' '.join(map(full,v[:n]))+' / '+' '.join(map(full,v[n:])) if len(v)==2*n and all(t.codes for t in v) else ''
                    def decision(a):return ' '.join(p['evidence'][a.idx][:2])
                    left=gap(a,x); right=gap(x,b)
                    row=dict(scan=s,folio=p['label'],row=r.n,ink=x.ink,site=record(x),prior=a.ink,before=record(a),next=b.ink,after=record(b),second=record(c),
                             context=' '.join(record(t) for t in u[max(0,i-3):i+5]),
                             left=left,right=right,between_neighbours=gap(a,b),scaled=round(gap(a,b)/(a.box[2]-a.box[0]),3),
                             prior_box=box(a),box=box(x),next_box=box(b),trial_left=decision(a),trial_right=decision(x),
                             frame1=flank(1),frame2=flank(2),frame3=flank(3),local=row['local'],yale=row['yale'])
                    out.append(row)
                    for study in {z['study'] for z in votes[x.ink]} & {z['study'] for z in votes[a.ink]} & {z['study'] for z in votes[b.ink]}:
                        for l in votes[a.ink]:
                            for h in votes[x.ink]:
                                if l['study']==h['study']==study and l['line']+1==h['line'] and any(z['study']==study and z['line']==h['line']+1 for z in votes[b.ink]):
                                    checked.append(dict(**row,**{'L_'+k:v for k,v in l.items()},**{'R_'+k:v for k,v in h.items()}))
    write(OUT/'inventory.tsv',audit)
    write(OUT/'flanks.tsv',out)
    write(OUT/'reviewed.tsv',sorted(checked,key=lambda t:(t['scan'],t['ink'],t['L_study'])))
    exact=[t for t in out if t['before']=='G75' and t['site'].startswith('G7') and t['after']=='G2']
    write(OUT/'adjacent.tsv',sorted(exact,key=lambda t:-t['scaled']))
    for w in ('frame1','frame2','frame3'):
        g6=[t for t in out if t['site']=='G6' and t[w]]
        for x in exact:
            if x[w]:
                for y in g6:
                    if y[w]==x[w]:candidates.append(dict(frame=w,context=x[w],ink7=x['ink'],variant=x['site'],ink6=y['ink'],same_scan=int(x['scan']==y['scan'])))
    write(OUT/'alternation.tsv',candidates)
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        write(OUT/'sources.tsv',[dict(t,local=str(ROOT/t['file'])) for t in csv.DictReader(f) if int(t['order']) in {x['scan'] for x in audit}])
    # Same-frame G6 : G7a+G2 pairs. If they were interchangeable, labels could swap within scans.
    null=[]
    rng=random.Random(408)
    for k in ('frame1','frame2','frame3'):
        d=[t for t in out if t['before']=='G75' and (t['site']=='G6' or (t['site']=='G7a' and t['after']=='G2')) and t[k]]
        groups=defaultdict(list)
        for i,t in enumerate(d): groups[t[k]].append(i)
        pairs=[(i,j) for g in groups.values() for i,j in combinations(g,2)]
        lab=[t['site']=='G6' for t in d]
        stat=lambda:sum(lab[i]!=lab[j] for i,j in pairs)
        for by in ('all','scan'):
            idx=defaultdict(list)
            for i,t in enumerate(d):idx[t.get(by,0)].append(i)
            vals=[]
            lab=[t['site']=='G6' for t in d]
            obs=stat()
            sets=[ii for ii in idx.values() if len(set(lab[i] for i in ii))>1]
            for _ in range(5000):
                for ii in sets:
                    v=[lab[i] for i in ii]
                    rng.shuffle(v)
                    for i,b in zip(ii,v):lab[i]=b
                vals.append(stat())
            vals.sort()
            null.append(dict(frame=k,shuffle=by,G6=sum(lab),G7a_G2=len(lab)-sum(lab),mixed_groups=len(sets),permutable_sites=sum(map(len,sets)),pairs=len(pairs),cross=obs,
                             mean=round(sum(vals)/len(vals),2),q025=vals[125],q975=vals[4874],le_obs=sum(z<=obs for z in vals),ge_obs=sum(z>=obs for z in vals),draws=len(vals)))
    write(OUT/'shuffle.tsv',null)
    assert Counter(t['ink'] for t in audit if t['site']!='?')==Counter(i for i,v in loc.items() for t in v if t['code'] in ('G6','G7'))
    write(OUT/'target_frame.tsv',[t for t in out if t['before']=='G75' and (t['site']=='G6' and t['after']=='G75' or t['site']=='G7a' and t['after']=='G2' and t['second']=='G75')])
    print('audit' ,Counter(t['site'] for t in audit))
    print('both flanks',Counter(t['site'] for t in out),'reviewed',Counter(t['site'] for t in checked))
    print('after G75',Counter(t['site'] for t in out if t['before']=='G75'))
    print('two overlaps',Counter(t['site'] for t in exact if t['left']<0 and t['right']<0))
    print('exact',Counter((t['site'],t['second']) for t in exact))
    print('competing',Counter((t['frame'],t['same_scan']) for t in candidates))
    print('reviewed overlap',[(t['ink'],t['L_vote1'],t['L_vote2'],t['R_vote1'],t['R_vote2']) for t in checked if t['before']=='G75' and t['site'].startswith('G7')])
if __name__=='__main__':main()
