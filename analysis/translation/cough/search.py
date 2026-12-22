"""Measure the shared botanical expressions fixed in prediction.md."""
import sys, csv, json, math, hashlib
from pathlib import Path
from collections import Counter, defaultdict
from dataclasses import replace
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parent))
import corpus as c
ROOT = c.ROOT
SOURCES=('H053','H059')
TARGETS=('H089','H010','H121')
CONTROLS=('H094','H108','H029','H055')
EXTRA='f101r'
MODES=('strict','whole runs','trial runs','expanded','base','known with tentative','one variable')
def save(file,headers,rows):
    with (OUT/file).open('w',newline='') as f:
        writer=csv.writer(f, delimiter='\t',lineterminator='\n')
        writer.writerow(headers.split())
        for data in rows: 
            assert len(data)==len(headers.split())
            writer.writerow(data)

def corpus():
    records=c.plants()
    pp=c.pages()
    h=c.herbal(pp,records)
    scans=set()
    pages={}
    for k,ll in sorted(h.items()):
        s=int(records[k]['scan'])
        if s in scans or not sum(map(len,ll)): continue
        pages[k]=ll
        scans.add(s)
    for k in SOURCES+TARGETS+CONTROLS: assert k in pages
    assert not [m for l in pp[178] for m in l if m.kind=='label' and m.box[0]>=3000]
    pages[EXTRA]=[l for l in pp[178] if 10<=l[0].line<=19]
    records[EXTRA]=dict(records['F153'],name='pooled prose',plant='',id=EXTRA)
    return pp,pages,records

def expand(ll):
    lines=[]
    for line in ll:
        new=[]
        for m in line:
            if not m.components: new.append(m)
            for code,var,part,t,box,trial in m.components:
                new.append(replace(m,base=code,strict=var or code,part=part,box=box,
                                   tentative=t,trial=trial,before=m.before and part==1,
                                   after=m.after and part==len(m.components),components=[]))
        lines.append(new)
    return lines

def expressions(lines,mode):
    if mode=='expanded': lines=expand(lines)
    units={'whole runs':'index','trial runs':'trial'}.get(mode,'line')
    for line in c.units(lines,units):
        forms=c.seq(line,strict=mode!='base')
        if units!='line':
            if len(line)>=3 and all(m.certain for m in line): yield forms,line,0,len(line)
            continue
        bad=[n for n,m in enumerate(line) if not m.certain and (mode!='known with tentative' or m.base=='?')]
        for i in range(len(line)-3):
            off=next((a for a in bad if a>=i),len(line))
            if mode=='one variable':
                # Exactly one masked slot. Unknown or tentative entries are admissible there only.
                off=next((a for a in bad if a>off),len(line))
            for j in range(i+(5 if mode=='one variable' else 4), min(i+12,off)+1):
                key=forms[i:j]
                if mode=='one variable':
                    uncertain=[p for p in bad if i<=p<j]
                    for a in uncertain or range(i,j):
                        yield key[:a-i]+('*',)+key[a-i+1:],line,i,j
                else: yield key,line,i,j

def collect(ll,mode,keep=None):
    results=defaultdict(list)
    for seq,line,i,j in expressions(ll,mode):
        if keep is None or seq in keep:
            results[seq].append((line,i,j))
    return dict(results)

def adjacent(occ,earlier,later):
    return any(ll is ll2 and 0<=b-end<=8 for ll,a,end in occ[earlier] for ll2,b,d in occ[later])

def summarize(pages,records):
    signs={k:Counter(m.base for l in ll for m in l if m.certain) for k,ll in pages.items()}
    lengths={k:sum(map(len,ll)) for k,ll in pages.items()}
    def distance(k,t):
        a,b=signs[k],signs[t]
        sa,sb=sum(a.values()),sum(b.values())
        return abs(math.log(lengths[k]/lengths[t]))+sum(abs(a[x]/sa-b[x]/sb) for x in sorted(a.keys() | b.keys()))
    tests=[]; summaries=[]; combos=[]; breakdown=[]; occs=[]; candidates=[]
    for mode in MODES:
        a,b=SOURCES
        hits={k:collect(pages[k],mode) for k in SOURCES}
        both=set(hits[a]) & set(hits[b])
        for k in pages:
            if k not in SOURCES:
                hits[k]=collect(pages[k],mode,both) if both else {}
        cand={k:both & set(hits[k]) for k in hits}
        freq=Counter(q for k,qs in cand.items() if k!=EXTRA for q in qs)
        sort=lambda q:(freq[q],-len(q),q)
        ids={q:f'{MODES.index(mode)+1}.{n:03}' for n,q in enumerate(sorted(both,key=sort),1)}
        for q in ids:
            candidates.append((ids[q],mode,' '.join(q),len(q),freq[q],*[len(hits[k].get(q,[])) for k in SOURCES+TARGETS+(EXTRA,)+CONTROLS]))
            if mode=='strict':
                for k,qq in hits.items():
                    for ll,i,j in qq.get(q,[]):
                        mm=ll[i:j]
                        occs.append((ids[q],k,mm))
        # Same-line, disjoint and ordered. Run-level modes do not retain line offsets.
        if mode not in ('whole runs','trial runs','one variable'):
            for q in ids:
                for r in ids:
                    if q!=r and all(adjacent(hits[k],q,r) for k in SOURCES):
                        combos.append((mode,ids[q],ids[r],sum(q in cand[k] for k in TARGETS),sum(r in cand[k] for k in TARGETS)))
        for k in pages:
            if k in SOURCES: continue
            best=min(cand[k],key=sort,default=None)
            breakdown.append((mode,k,records[k]['folio'],records[k].get('name',''),lengths[k],len(cand[k]),ids.get(best,''),freq.get(best,''),len(best or '')))
        for t in TARGETS:
            target=min(cand[t],key=sort,default=None)
            score=lambda k:min((sort(q)[:2] for q in cand[k]),default=(math.inf,0))
            pool=sorted(set(pages)-set(SOURCES+TARGETS+(EXTRA,)),key=lambda k:(distance(k,t),k))
            for n,k in enumerate(pool):
                if mode=='strict':
                    tests.append((t,n+1,k,records[k]['folio'],records[k].get('name',''),lengths[k],round(distance(k,t),6),int(score(k)<=score(t))))
            all_n,matched=sum(score(k)<=score(t) for k in pool),sum(score(k)<=score(t) for k in pool[:24])
            summaries.append((mode,t,len(both),len(cand[t]),ids.get(target,''),freq.get(target,''),all_n+1,len(pool)+1,round((all_n+1)/(len(pool)+1),5),matched+1,25,round((matched+1)/25,5)))
        if mode=='strict':
            primary=ids
    save('candidates.tsv','id mode G length documents '+' '.join(SOURCES+TARGETS+(EXTRA,)+CONTROLS),candidates)
    save('tests.tsv','mode target candidates matched strongest frequency at_least_all total_all rank_all at_least_matched total_matched rank_matched',summaries)
    save('pages.tsv','mode record folio assignment length matched strongest frequency size',breakdown)
    save('controls.tsv','target rank control folio assignment length distance as_good',tests)
    save('order.tsv','mode earlier later earlier_poppy_pages later_poppy_pages',combos)
    return primary,occs

def metadata(parts):
    return [dict(ink=m.ink,part=m.part,aliases=m.aliases,tentative=m.tentative,strict=m.strict,
            start=m.before,end=m.after,trial=m.trial,word=m.word,box=m.box,components=m.components)
            for m in parts]

def main():
    for item in (OUT/'prediction.sha256').read_text().splitlines():
        digest,file=item.split()
        assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==digest
    pp,pages,records=corpus()
    primary,occs=summarize(pages,records)
    images={int(r['order']):r for r in c.rows(ROOT/'index.csv')}
    all_hits=defaultdict(list)
    for scan,ll in pp.items():
        for q,l,i,j in expressions(ll,'strict'):
            if q in primary: all_hits[primary[q]].append(l[i:j])
    data=[]
    lookup={(ref,tuple((m.ink,m.part) for m in mm)):k for ref,k,mm in occs}
    for ref,examples in sorted(all_hits.items()):
        for mm in examples:
            k=lookup.get((ref,tuple((m.ink,m.part) for m in mm)),'')
            m=mm[0]; pic=images[m.scan]
            data.append([ref,k,m.scan,records[k]['folio'] if k else pic['yale_label'],m.line,m.kind,
                        c.addr(mm),c.boxes(mm),len(set(x.word for x in mm)),int(m.before and mm[-1].after),
                        ' '.join(x.strict for x in mm),pic['file'],pic['yale_original_url'],
                        json.dumps(metadata(mm),separators=(',',':'))])
    save('occurrences.tsv','id record scan folio line kind ink box runs aligned G local url locations',data)
    assert len(lookup)==sum(bool(row[1]) for row in data)
    print(len(pages)-1,'eligible scans,',len(primary),'primary candidates,',len(data),'overlapping occurrences')

if __name__=='__main__': main()
