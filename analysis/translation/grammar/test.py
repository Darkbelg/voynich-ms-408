"""Look up captions by physical placement. Search the book’s published /parts rows."""
import csv, json, statistics, itertools, collections
from pathlib import Path
from dataclasses import dataclass

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
CUR = A/'dictionary/10-review/visual/symbols/current'
P = A/'plant-label-index'
G1, G87 = ('G1',), ('G87',)

def table(file):
    with file.open() as f:
        yield from csv.DictReader(f, delimiter=',' if file.suffix=='.csv' else '\t')
def save(file, fields, data):
    with (HERE/file).open('w') as f:
        w=csv.writer(f, delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(data)
def span(boxes):
    return [fn(side) for fn,side in zip((min,min,max,max),zip(*boxes))]
def s(seq): return ' '.join(map(str,seq))
def place(m):
    return str(m[0])+('.'+str(m[3]) if m[3] else '')+('+'+'+'.join(map(str,m[6])) if len(m)>6 else '')
def strict(ms): return tuple(m[2] or m[1] for m in ms)
def status(ms):
    return ','.join(str(i+1) for i,m in enumerate(ms) if m[4])

@dataclass
class Row:
    scan:int
    n:int
    kind:str
    marks:list
    seq:tuple
    index:list
    trial:list
    interrupted:list

    def chunks(self,which):
        cuts=getattr(self,which)
        return [(i,j,self.seq[i:j]) for i,j in zip(cuts,cuts[1:])]

    def ref(self,i,j):
        ms=self.marks[i:j]
        return [self.scan,scans[self.scan]['yale_label'],self.kind,self.n,s(place(m) for m in ms),s(span([m[5] for m in ms])),s(strict(ms)),status(ms),
                s(k-i for k in self.index if i<=k<=j),s(k-i for k in self.trial if i<=k<=j),s(k-i for k in self.interrupted if i<k<j)]

def load():
    global scans, book, loc, catalog
    scans={int(t['order']):t for t in table(A.parent/'index.csv')}
    book=json.loads((A/'reading-book/readings.js').read_text().removeprefix('const manuscript=').rstrip(';\n'))
    catalog = {int(w['word']): w['ink'].split() for w in table(CUR/'words.tsv')}
    loc=collections.defaultdict(list)
    for r in table(CUR/'locations.tsv'):
        if r['status'] in ['open','form']:
            loc[int(r['scan']),int(r['ink'])].append((r['code'],r['slants'],r['panels'],r['variant'],r['return_variant']))
    keys={r['code'] for r in table(CUR/'key.tsv')}
    held={(int(r['scan']),int(r['ink'])) for r in table(CUR/'held.tsv')}
    rows=[]
    for page in book['pages']:
        scan=page['scan']
        k=0
        for n,kind,runs in page['lines']:
            marks=[]; index=[0]; trial=[0]; interrupted=[]
            if kind=='line' and n in page.get('detachedRows',[]): kind='detached'
            for word,segment,before,after,join,ms in runs:
                if join: interrupted.append(len(marks))
                for m in ms:
                    assert str(m[0]) in catalog[word] and (scan,m[0]) in loc
                    if m[1]=='?': assert (scan,m[0]) in held
                    else: assert m[1] in keys
                    marks.append(m)
                    if page['evidence'][k][0]!='none': trial.append(len(marks))
                    k+=1
                index.append(len(marks))
            if trial[-1]!=len(marks):trial.append(len(marks))
            rows.append(Row(scan,n,kind,marks,tuple(m[1] for m in marks),index,trial,interrupted))
        assert k==len(page['evidence'])
    return rows

def select(rows):
    byscan=collections.defaultdict(list)
    for r in rows:
        if r.kind=='label': byscan[r.scan].append(r)
    frags={int(r['id']):r for r in table(P/'fragment.csv')}
    tags={int(r['id']):r for f in sorted(P.glob('ink_?.tsv')) for r in table(f)}
    assert len(frags)==len(tags)==238
    labels={}; register=[]
    for d,tag in sorted(tags.items()):
        scan=int(frags[d]['scan']); reg=[d,scan,frags[d]['folio'],tag['confidence'],tag['box']]
        candidates=[]
        if tag['box']!='-' and d!=204:
            l,t,u,b=map(int,tag['box'].split(','))
            for row in byscan[scan]:
                inside=sum(2*l<=x+z<=2*u and 2*t<=y+w<=2*b for x,y,z,w in (m[5] for m in row.marks))
                if inside>len(row.seq)/2: candidates.append(row)
        if len(candidates)!=1:
            register.append(reg+['excluded' if d==204 else 'no unique label']+['']*7)
            continue
        r=candidates[0]
        ok='short' if len(r.seq)<3 else 'open' if '?' in r.seq else 'eligible'
        if ok=='eligible': labels[d]=(r,tag['confidence'])
        register.append(reg+[ok,r.n]+r.ref(0,len(r.seq))[4:10])
    save('placements.tsv','drawing scan folio placement reader_box status label ink box variants tentative index_cuts trial_cuts',register)
    assert len({(r.scan,r.n) for r,conf in labels.values()})==len(labels)
    return labels

def search(rows,labels):
    refs='scan folio kind row ink box variants tentative index_cuts trial_cuts interruptions'
    hits=[]; by=collections.defaultdict(list)
    queries=collections.defaultdict(list)
    for d,(r,c) in labels.items():
        for mode,q in [('bare',r.seq),('triangle',G1+r.seq),('triangle-ring',G1+G87+r.seq)]:
            queries[q].append((d,mode))
    lens=sorted(set(map(len,queries)))
    for r in rows:
        for i in range(len(r.seq)):
            for n in lens:
                j=i+n
                if j>len(r.seq):break
                query=r.seq[i:j]
                for d,mode in queries.get(query,[]):
                    caption=labels[d][0]
                    source=caption is r
                    indexed=i in r.index and j in r.index and not any(i<x<j for x in r.index)
                    trial=i in r.trial and j in r.trial and not any(i<x<j for x in r.trial)
                    precise=strict(r.marks[j-len(caption.seq):j])==strict(caption.marks)
                    hits.append([d,mode,int(source),int(indexed),int(trial),int(precise)]+r.ref(i,j))
                    if r.kind=='line':
                        for div,ok in (('index',indexed),('trial',trial),('row',True)):
                            if ok:by[d,mode,div].append((r,i,j))
    save('matches.tsv','drawing query source one_index one_trial same_variants '+refs,hits)
    results=[]
    for split,confidence,opening in itertools.product(['development','reserve'],['clear','uncertain'],['ring','other','all']):
        ds=[d for d,(r,c) in labels.items() if (r.scan>=175)==(split=='reserve') and c==confidence and
            (opening=='all' or (r.seq[0]=='G87')==(opening=='ring'))]
        dest=[labels[d][0].scan for d in ds]
        for mode,div in itertools.product(['bare','triangle','triangle-ring'],['index','trial','row']):
            picks=[{r.scan for r,i,j in by[d,mode,div]} for d in ds]
            observed=[d for d,a,b in zip(ds,dest,picks) if a in b]
            shifts=[sum(a in b for a,b in zip(dest[k:]+dest[:k],picks)) for k in range(1,len(ds))]
            results.append([split,confidence,opening,mode,div,len(ds),sum(map(bool,picks)),len(observed),
                            len({labels[d][0].scan for d in observed}), s(observed),
                            len(shifts),round(statistics.mean(shifts),3) if shifts else '',sum(i>=len(observed) for i in shifts)])
    save('scores.tsv','set placement first query division labels anywhere_prose own_scan distinct_scans drawings shifts mean_shifted tied_or_better',results)
    for r in results:
        if r[1]=='clear' and r[2]!='other' and (r[4]=='index' or r[3]=='triangle'):
            print(*r)
    return by

def pairs(rows,labels):
    """Scan all rows for ordered names and parallel frames."""
    slots={int(r['drawing']):(int(r['canister']),int(r['slot'])) for r in table(A/'recipe-parallels/formulas/slots.tsv') if r['drawing']}
    out=[]
    for div in ['index','trial']:
        names=collections.defaultdict(list)
        for d,(c,certainty) in labels.items():
            names[c.seq].append(d)
        for r in rows:
            if r.kind!='line': continue
            chunks=r.chunks(div)
            for x,(i,j,q) in enumerate(chunks):
                if not x or q[:1]!=G1 or q[1:] not in names:continue
                h=chunks[x-1][2]
                for y,(a,b,v) in enumerate(chunks[:x]):
                    mode=None
                    if y==x-1 and v in names:mode='and'
                    if y and v[:1]==G1 and v[1:] in names and chunks[y-1][2]==h and '?' not in h:mode='of'
                    if not mode:continue
                    for d,e in itertools.product(names[v if mode=='and' else v[1:]],names[q[1:]]):
                        if labels[d][0].seq==labels[e][0].seq:continue
                        local=labels[d][0].scan==r.scan==labels[e][0].scan
                        order=d in slots and e in slots and slots[d][0]==slots[e][0] and slots[d][1]<slots[e][1]
                        out.append([div,mode,d,e,labels[d][1],labels[e][1],int(local),int(order)]+r.ref(a if mode=='and' else chunks[y-1][0],j))
    save('pairs.tsv','division test first second first_attachment second_attachment both_local vessel_order scan folio kind row ink box variants tentative index_cuts trial_cuts interruptions',out)
    print('pairs',len(out),'both local',sum(h[6] for h in out))
    starts=[]
    for div in ['index','trial']:
        for subset in ['ingredient prose','other prose','isolated ingredient labels','other labels']:
            if subset=='isolated ingredient labels':seqs=[r.seq for d,(r,c) in labels.items() if c=='clear']
            else:seqs=[seq for r in rows if (r.kind=='line' and subset==('ingredient prose' if r.scan in ingredient else 'other prose')) or
                      (subset=='other labels' and r.kind=='label' and r.scan not in ingredient) for i,j,seq in r.chunks(div) if '?' not in seq and len(seq)>=3]
            starts.append([div,subset,len(seqs),sum(q[:1]==G1 for q in seqs),sum(q[:2]==G1+G87 for q in seqs),
                           sum(q[:1]==G87 for q in seqs)])
    save('openings.tsv','division class groups triangle triangle_then_ring ring',starts)
    print(*starts,sep='\n')

ingredient={161,162,163,164,*range(175,183)}
if __name__=='__main__':
    rows=load()
    labels=select(rows)
    by=search(rows,labels)
    pairs(rows,labels)
