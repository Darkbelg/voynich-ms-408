"""Look for text reaching past the alternative endings, current visual book once per mark."""
from pathlib import Path
import sys, csv
from collections import Counter, defaultdict
D=Path(__file__).resolve().parent
A=D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
def table(name,head,rows):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split())
        out.writerows(rows)
short=('G75',)
long=('G87','G63')
opening=('G87','G3','G296','G296')
focus=(149001019,149004018,149024026)
def pair(m):
    return ' '.join(map(str,m))
def flatten(x):
    return [m for w in x for m in w]
def gather(mode):
    rows={}
    for s,ll in book.items():
        for line in ll:
            if line[0].kind!='line': continue
            units=list(c.units([line],mode))
            for i,mm in enumerate(units):
                if not all(m.certain for m in mm):continue
                q=c.seq(mm,False)
                if q[:4]!=opening:continue
                r=words[mm[0].word]
                firm=mode=='index' and ('possible' not in (r['before'],r['after']))
                rows[mm[0].ink]=(s,q[4:],firm,mm,flatten(units[:i]),flatten(units[i+1:]))
    return rows
if __name__=='__main__':
    rows=gather('index')
    for f in focus:
        s,q,firm,mm,l,r=rows[f]
        print(f,[(m.ink,m.word,m.strict) for m in l[-10:]],q,[(m.ink,m.word,m.strict) for m in r[:10]])
    print('all',len(rows))
    for k,j in Counter(t[1] for t in rows.values()).most_common(10):
        print(k,j)
follow=('G2','G296','G296','G75')
def common(a,b,strict=False):
    n=0
    for m,w in zip(a,b):
        if not m.certain or not w.certain or (m.strict if strict else m.base)!=(w.strict if strict else w.base):break
        n+=1
    return n
def wholeadj(marks):
    if not marks:return []
    word=marks[0].word
    return [m for m in marks if m.word==word]
def same(left,right):
    return int(bool(left and right) and all(t.certain for t in (left+right)) and c.seq(left,False)==c.seq(right,False))
def out():
    rows=gather('index')
    results=[]; adj=[]
    for ink,(s,q,f,mm,l,r) in rows.items():
        prev=wholeadj(l[::-1])[::-1]; post=wholeadj(r)
        a=c.seq(prev,False)==follow and all(m.certain for m in prev)
        b=c.seq(post,False)==follow and all(m.certain for m in post)
        if a or b:
            stack=(prev if a else [])+mm+(post if b else [])
            adj.append((ink,c.addr(stack),c.boxes(stack),pair(q),int(a),int(b),int(all('possible' not in (words[m.word]['before'],words[m.word]['after']) for m in stack)),pair(c.seq(stack))))
        for fid in focus:
            if ink==fid:continue
            _,fq,ff,fmm,fl,fr=rows[fid]
            npre=common(l[::-1],fl[::-1]);npost=common(r,fr)
            results.append((fid,ink,c.boxes(mm),pair(q),int(f),mm[1].strict,npre,npost,same(prev,wholeadj(fl[::-1])[::-1]),same(post,wholeadj(fr)),common(l[::-1],fl[::-1],True),common(r,fr,True)))
    table('flanks','focus comparison box ending firm tip preceding following previous_run next_run strict_preceding strict_following',results)
    table('neighbours','ink span box ending previous next firm_all details',adj)
    table('coverage','ending count tip_unassigned scans',[ (pair(q),n,sum(mm[1].strict=='G3' for s,other,f,mm,l,r in rows.values() if q==other),len(set(s for s,other,f,mm,l,r in rows.values() if q==other))) for q,n in Counter(t[1] for t in rows.values()).most_common()])
    for fid in focus:
        print(fid)
        for group in ('change','same','all'):
            match=([x for x in results if x[0]==fid and x[1]//1000000!=149 and (group=='all' or x[3]==pair((short if rows[fid][1]==long else long) if group=='change' else rows[fid][1]))])
            print(group, len(match),sum(x[8] for x in match),sum(x[9] for x in match),sum(x[8]*x[9] for x in match))
            print(sorted(match,key=lambda x:x[6]+x[7],reverse=True)[:3])
if __name__=='__main__':out()
