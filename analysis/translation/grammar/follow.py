"""Exploratory variants for the label and paired-row leads. Run after test.py."""
import itertools, collections, csv, gzip, io, html
import test as t
from test import G1,G87,save,s,strict,HERE,table

def parts(r,whole):
    if not whole: return r.seq, list(range(len(r.seq)+1))
    seq=[]; idx=[]
    for i,m in enumerate(r.marks):
        code,slants,*_=t.loc[r.scan,m[0]][0]
        if code=='G13':
            if m[3]>1:continue
            seq.append('G13.'+slants)
        else: seq.append(m[1])
        idx.append(i)
    return tuple(seq),idx+[len(r.seq)]

def patterns(labels,whole):
    seq=lambda d:parts(labels[d][0],whole)[0]
    groups={str(d):seq(d) for d in (19,70,87,133,177,234)}
    for d in (87,133):
        groups['19+1+'+str(d)]=seq(19)+G1+seq(d)
        groups[str(d)+'+1+19']=seq(d)+G1+seq(19)
    groups['19+1+87ring']=seq(19)+G1+G87
    bowl=seq(19)[2:]
    groups['13+1+133']=bowl+G1+seq(133)
    groups['13+1+87']=bowl+G1+seq(87)
    groups['1+87+133']=G1+seq(87)+seq(133)
    groups['1+133+87']=G1+seq(133)+seq(87)
    groups['1+87+133+70']=G1+seq(87)+seq(133)+seq(70)
    groups['87+1+133']=seq(87)+G1+seq(133)
    groups['133+1+87']=seq(133)+G1+seq(87)
    groups['234stem']=seq(234)[1:]
    groups['133stem']=seq(133)[1:]
    groups['234tail']=('G54',)+seq(234)[1:]
    groups['133cross']=('G87','G6','G87','G63')
    groups['133marked']=('G87','G7','G5','G87','G63')
    groups['234collapsed']=('G87','G3','G87','G64','G75')
    groups['234doubled']=G1+seq(234)+G1+seq(234)
    f=('G5','G296','G64','G75')
    groups['77rframe']=f+G1+seq(177)+f+G1+seq(19)
    groups['77rreverse']=f+G1+seq(19)+f+G1+seq(177)
    groups['77rshort']=f+G1+G87
    for name,q in groups.items():
        modes=['bare','triangle'] if name.isdigit() or name in ('234tail','133cross','133marked','234collapsed') else ['as_given']
        for mode in modes:
            z=G1+q if mode=='triangle' else q
            yield name,mode,'exact',z
            if name in ['133','234','177','70','87','19','19+1+87','19+1+133','77rframe']:
                for k in range(len(z)+1):
                    yield name,mode,'extra'+str(k+1),z[:k]+('*',)+z[k:]
                    if k<len(z):
                        yield name,mode,'wild'+str(k+1),z[:k]+('*',)+z[k+1:]
                        yield name,mode,'missing'+str(k+1),z[:k]+z[k+1:]
                for k in range(1,len(z)):
                    yield name,mode,'swap'+str(k),z[k:]+z[:k]

def detail(rows,labels):
    refs='scan folio kind row ink box variants tentative index_cuts trial_cuts interruptions'
    counts=[];focus=[]; head='id g13 focus query change codes all indexed trial prose_f27r prose_f100v_or_f101r prose_f102v1'
    with (HERE/'variants.tsv.gz').open('wb') as file, gzip.GzipFile(fileobj=file,mode='wb',mtime=0) as raw, io.TextIOWrapper(raw) as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(('id one_index one_trial '+refs+' previous_4 following_4').split())
        for whole in (False,True):
            forms=[parts(r,whole) for r in rows]
            commands=list(patterns(labels,whole))
            available=set(g for seq,idx in forms for g in seq)
            expanded=collections.defaultdict(list)
            for name,mode,change,z in commands:
                identifier=len(counts)+1
                counts.append([identifier,'whole' if whole else 'parts',name,mode,change,s(z),0,0,0,0,0,0])
                if '*' in z:
                    p=z.index('*')
                    for g in available:expanded[z[:p]+(g,)+z[p+1:]].append(identifier)
                else: expanded[z].append(identifier)
            lens=sorted(set(map(len,expanded)))
            for r,(seq,idx) in zip(rows,forms):
                for i in range(len(seq)):
                    for n in lens:
                        if i+n>len(seq):break
                        q=seq[i:i+n]
                        if q not in expanded: continue
                        a=idx[i]; b=idx[i+n]
                        ia,ib=[int(a in cuts and b in cuts and not any(a<x<b for x in cuts)) for cuts in (r.index,r.trial)]
                        data=[ia,ib]+r.ref(a,b)+[s(strict(r.marks[max(0,a-4):a])),s(strict(r.marks[b:b+4]))]
                        for id in expanded[q]:
                            c=counts[id-1]
                            for k,num in enumerate([1,ia,ib]+[int(r.scan==x and r.kind=='line') for x in (53,178,182)]):
                                c[k+6]+=num
                            w.writerow([id]+data)
                            if not whole and c[4]=='exact' and c[2] in ('13+1+133','13+1+87','1+87+133','1+87+133+70','19+1+87ring','19+1+87','19+1+133','77rshort','77rframe','234doubled'):
                                focus.append([c[2]]+data)
    save('queries.tsv',head,counts)
    save('contexts.tsv','focus one_index one_trial '+refs+' previous_4 following_4',focus)
    for c in counts:
        if c[1]=='parts' and c[4]=='exact':print(*c[:5],*c[6:])

def constraints(rows,labels):
    # Compare article-like and label-free alternatives using exactly the same fixed centre.
    out=[]; inside=[]
    for div in ('index','trial'):
        for r in rows:
            if r.kind!='line': continue
            chunks=r.chunks(div)
            for n,(i,j,q) in enumerate(chunks):
                if not n:continue
                a,b,p=chunks[n-1]
                for d in (19,70,87,133,177,234):
                    if q not in (labels[d][0].seq,G1+labels[d][0].seq):continue
                    tri=q[:1]==G1
                    inside.append([div,d,'triangle' if tri else 'bare',s(p),p[-1],s(chunks[n+1][2]) if n+1<len(chunks) else '',r.marks[i][5][0]-r.marks[a if b==a else b-1][5][2]]+r.ref(i,j))
        for d in (19,70,87,133,177,234):
            for form in ('bare','triangle'):
                group=[v for v in inside if v[:3]==[div,d,form]]
                out.append([div,d,form,len(group),sum(v[4]=='G75' for v in group),sum(v[4]=='G9' for v in group),sum(v[4]=='G63' for v in group),sum(v[4]=='G54' for v in group)])
    save('preceding.tsv','division drawing query prev last next box_gap scan folio kind row ink box variants tentative index_cuts trial_cuts interruptions',inside)
    save('endings.tsv','division drawing query inside_row G75 G9 G63 G54',out)

if __name__=='__main__':
    rows=t.load();labels=t.select(rows)
    detail(rows,labels)
    constraints(rows,labels)
