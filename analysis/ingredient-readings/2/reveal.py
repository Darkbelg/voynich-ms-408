"""Re-create the choices independently of the held-out continuations. Run with --score only after saving predictions."""
from pathlib import Path
import sys, csv, collections, re
h=Path(__file__).resolve().parent
sys.path.insert(0,str(h.parents[1]/'translation'))
import corpus as c
def table(file,fields,rows,check=False):
    import io
    f=io.StringIO()
    t=csv.writer(f,delimiter='\t',lineterminator='\n')
    t.writerow(fields.split())
    t.writerows(rows)
    if check:assert (h/file).read_text()==f.getvalue()
    else:(h/file).write_text(f.getvalue())
def key(s):return tuple(tuple(u.split()) for u in s.split(' / '))
def sig(g):return tuple(m.strict if m.base=='G13' else m.base for m in g)
def rep(t):return ' '.join(t) if t else '-'
held={int(r['ink']) for r in c.rows(c.VIS/'held.tsv')}
def clear(g):return all(m.certain and m.ink not in held for m in g)
def sheet(s):
    # All held-out scans. Include both partners as well as both faces.
    for block in ({65,66,79,80},{187,188,201,202},{183,184,205,206},{141,142,147,148}):
        if s in block:return min(block)
    raise ValueError(s)
tests={x['test']:x for x in c.rows(h/'exclusions.tsv')}
eligible=[r for r in c.rows(h/'visible.tsv') if r['excluded']=='0']
queries={int(r['inks'].split()[0]) for r in eligible}
alt={t:next((u for u in tests if t!=u and tests[u]['visible']==v['visible']),None) for t,v in tests.items()}
short={}
for t,v in tests.items():
    k,={e['short'] for e in c.rows(h/'exchanges.tsv') if e['alternative']==v['visible'] and t in e['applicable_as'].split()}
    short[t]=tuple(k.split())
def mode(options):
    counts=collections.Counter(options)
    if not counts:return '-'
    return ' | '.join(sorted(rep(k) for k,n in counts.items() if n==max(counts.values())))
book=c.pages()
pred=[];targets=[]
for div in ['index','trial']:
    pairs=collections.defaultdict(list)
    cases={}
    for s,ls in book.items():
        for l in ls:
            if not l or l[0].kind!='line': continue
            groups=list(c.units([l],div))
            for i,g in enumerate(groups):
                if g[0].ink in queries:cases[g[0].ink]=(groups,i)
                if i and groups[i-1][0].ink in queries:continue # Never train on a query's answer.
                if i+1<len(groups) and groups[i+1][0].ink in queries:continue
                if i+1<len(groups) and g[-1].seg==groups[i+1][0].seg and clear(g) and clear(groups[i+1]):
                    pairs[sig(g)].append((s,g[0].ink,sig(groups[i+1])))
    for r in eligible:
        if r['division']!=div:continue
        s=int(r['scan']); n=int(r['inks'].split()[0]); u,i=cases[n]
        t=r['test']; source=tests[t]; other=alt[t]
        def outside(v):
            return [y for j,x,y in pairs[v] if j not in blocks[sheet(s)]]
        blocks={65:{65,66,79,80},187:{187,188,201,202},183:{183,184,205,206},141:{141,142,147,148}}
        last=sig(u[i+1])
        prior=[y for scan,x,y in pairs[last] if scan==s and x<n]
        after=outside(last)
        kept=outside(short[t])
        choices=[source['prediction'],tests[other]['prediction'] if other else '-',mode(after),rep(prior[-1]) if prior else '-',mode(kept)]
        pred.append([t,div,r['folio'],sheet(s),n,*choices,len(after),len(kept)])
        targets.append((u,i))
fields='test division folio sheet_min_scan start rule competing_ending usual_after_second local_repeat unchanged_first usual_n unchanged_n'
score='--score' in sys.argv
table('predictions.tsv',fields,pred,score)
if score:
    res=[]
    def verdict(option):
        if not readable:return 'no trial'
        if option=='-':return 'unavailable'
        if ' | ' in option:return 'tie'
        return 'match' if option==actual else 'miss'
    words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
    for row,(u,i) in zip(pred,targets):
        g=u[i+2] if i+2<len(u) and u[i+2][0].seg==u[i][0].seg else []
        readable=g and clear(g)
        actual=rep(sig(g))
        res.append(row[:5]+[c.addr(g),c.boxes(g) if g else '-',rep(c.seq(g)),words[g[0].word]['before'] if g else 'end',actual,*map(verdict,row[5:10])])
    table('scores.tsv','test division folio sheet_min_scan start actual_ink box tagged before observed rule competing_ending usual_after_second local_repeat unchanged_first',res)
