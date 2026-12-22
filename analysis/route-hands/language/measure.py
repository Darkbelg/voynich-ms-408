"""From any cwd run python3 /path/to/measure.py. Python 3 standard library."""
from collections import Counter
import csv
from pathlib import Path
from statistics import median
from random import Random
import re
import unicodedata as ud

here = Path(__file__).resolve().parent
root = here.parents[2]
src = here.parent/'sources/michael'
M = ('90-2b','91-2a','91-2b','92a','92b','93a','93b')
V = ('103r','104v','105r','106v')
books = {'ZL':'ZL3b-n.txt','IT':'IT2a-n.txt'}
lengths = range(3,9)
rounds = 1000
rows = {}
def add(table, **record):
    rows.setdefault(table, []).append(record)

def michael(special=False,pages=M):
    data = {}
    for page in pages:
        html = (src/f'page_{page}.html').read_text(encoding='utf8')
        [p] = list(re.finditer('<p id="italian">(.*?)</p>',html,re.S))
        raw = p[1]
        assert raw.strip().startswith('+ Ihesus +')
        body = raw.replace('+ Ihesus +','')
        assert '<' not in body and '&' not in body
        body = re.sub(r'(?<=\w)-\s*\n\s*(?=\w)','',body)
        if page=='192b':
            assert body.rstrip().endswith('tramon-')
            body=body.rstrip()[:-len('tramon-')]
        assert '-' not in body
        data[page] = []
        for n,par in enumerate(re.split(r'\n\s*\n',body.strip()),1):
            t = ''.join(c for c in ud.normalize('NFD',par.lower()) if not ud.combining(c))
            if special:
                t = re.sub(r"\[[a-z]+\]|['’]",'',t)
            else:
                t = re.sub(r'\[([a-z]+)\]',r'\1',t)
            # Do not let a year or count create false adjacency.
            assert not re.search(r'[^\x00-\x7f“”’‘«»–…]',t),t
            runs = [re.findall('[a-z]+',part) for part in re.split('[0-9]+',t)]
            key = page+'#'+str(n)
            for run in runs:
                if run:
                    data[page].append((key,run))
            add('extraction',source='Michael',page=page,location=key,
                file_line=html.count('\n',0,p.start())+1,mode='apostrophe_join' if special else 'split',
                excluded='',original_or_reflowed=par,derived=' | '.join(' '.join(r) for r in runs if r))
    return data

def yale(book,join=False):
    data = {page:[] for page in V}
    file = root/'handoff/sources'/books[book]
    for i,line in enumerate(file.read_text(encoding='latin1').splitlines(),1):
        m = re.match(r'^<(f(\w+)\.\d+),.P.>\s+(.*)',line)
        if not m or m[2] not in data:
            continue
        key,page,raw = m.groups()
        t = re.sub(r'<%>|<\$>|<!.*?>|<@.*?>','',raw)
        t = t.replace('<->','|').replace('<~>','|')
        assert '<' not in t and not re.search(r'\[[^]]*[,.]',t),t
        t = t.replace(',','' if join else '.')
        rejected, runs = [], []
        for part in t.split('|'):
            run = []
            for token in part.split('.'):
                if re.fullmatch('[a-z]+',token):
                    run.append(token)
                else:
                    if token:
                        rejected.append(token)
                    if run:
                        runs.append(run)
                    run = []
            if run:
                runs.append(run)
        data[page].extend((key,r) for r in runs)
        add('extraction',source=book,page=page,location=key,file_line=i,
            mode='join' if join else 'split',excluded=' '.join(rejected),
            original_or_reflowed=line,derived=' | '.join(' '.join(r) for r in runs))
    assert all(data.values())
    return data

def tokenize(word,mode):
    if mode in ('linked','extended'):
        pattern = r'c[ktfp]h|ch|sh|ai+n|i+n|' + ('qo|ee|dy|' if mode=='extended' else '') + '.'
        return tuple(re.findall(pattern,word))
    units = list(word)
    if mode in ('allographs','finalonly'):
        if mode=='allographs':
            units[0] = '^'+units[0]
        units[-1] += '$'
    return tuple(units)

def stream(data,pages,mode='plain',pair=''):
    for page in pages:
        for _,run in data[page]:
            if pair:
                for a,b in zip(run[::2],run[1::2]):
                    yield (a,b) if pair=='keep' else tuple(a+b)
            else:
                for token in run:
                    yield tokenize(token,mode)

def selected(data,pages,mode='plain',paired=False):
    values = [t for t in stream(data,pages,mode,'lose' if paired else '') if len(t) in lengths]
    return list(dict.fromkeys(values)) if mode=='types' else values

def choose(words):
    return [Counter(x[edge] for x in words).most_common(1)[0][0] for edge in (0,-1)]

def positions(words):
    return Counter(y for x in words for y in x),Counter(x[0] for x in words),Counter(x[-1] for x in words)

def record(label,sample,block,words,units):
    allunits,initial,final = positions(words)
    for side,counts,u in zip(('first','last'),(initial,final),units):
        top = max(counts.values())
        for rank,(c,hits) in enumerate(counts.most_common(),1):
            add('positions',test=label,source=sample,block=block,groups=len(words),edge=side,
                unit=c,rank_in_block=rank,leader_or_near=int(hits>=.8*top),frozen=int(c==u),
                at_edge=hits,total=allunits[c],share=round(hits/allunits[c],5))

def qrange(values):
    a=sorted(x for x in values if x is not None)
    if not a:
        return ['','','']
    return [round(x,5) for x in (a[int(.025*len(a))],median(a),a[int(.975*len(a))-1])]

def compare(label, left, right, detail=False):
    # left and right = source name, discovery groups, holdout groups, optional per-page groups
    samples = [left,right]
    ids = [choose(s[1]) for s in samples]
    pools = []
    for (name,train,test,each),units in zip(samples,ids):
        record(label,name,'discovery',train,units)
        record(label,name,'held',test,units)
        if detail:
            for page,vals in each.items():
                record(label,name,page,vals,units)
        pools.append([[w for w in test if len(w)==n] for n in lengths])
    sizes = [min(len(a),len(b)) for a,b in zip(*pools)]
    rng = Random(408)
    trials = []
    for _ in range(rounds):
        both = []
        for pool,units in zip(pools,ids):
            chosen = [w for p,k in zip(pool,sizes) for w in rng.sample(p,k)]
            both.append([(sum(w[e]==u for w in chosen),sum(w.count(u) for w in chosen))
                         for e,u in zip((0,-1),units)])
        trials.append(both)
    edges = ('first','last')
    for i in range(2):
        for j in range(2):
            x,y,d,eligible = [],[],[],[]
            for a,b in trials:
                v,m = a[i],b[j]
                if v[1] and m[1]:
                    x.append(v[0]/v[1])
                    y.append(m[0]/m[1])
                    d.append(x[-1]-y[-1])
                    if min(v[1],m[1])>=20:
                        eligible.append(d[-1])
            plus=sum(z>.20+1e-12 for z in eligible)
            minus=sum(z<-.20-1e-12 for z in eligible)
            lo,mid,hi=qrange(d)
            add('matched',test=label,direction='same' if i==j else 'reverse',
                left=left[0],left_edge=edges[i],left_unit=ids[0][i],
                right=right[0],right_edge=edges[j],right_unit=ids[1][j],
                n_each=sum(sizes),n3_to_n8=' '.join(map(str,sizes)),
                left_median=qrange(x)[1],right_median=qrange(y)[1],
                delta025=lo,delta50=mid,delta975=hi,defined=len(d),eligible=len(eligible),
                above=plus,below=minus,warning=int(max(plus,minus)>=.95*rounds))

def sample(name,data,train,test,mode='plain',paired=False):
    return (name, selected(data,train,mode), selected(data,test,mode,paired),
            {p:selected(data,[p],mode,paired) for p in train+test})

def collisions(items):
    return sum(k*(k-1)//2 for k in Counter(items).values())

def groups(label,book,vs,ms):
    for pair in ('','keep','lose'):
        sets = [list(stream(d,p,pair=pair)) for d,p in ((vs,V[2:]),(ms,M[4:]))]
        count=min(map(len,sets))
        rng=Random(408)
        for key,words in zip((book,'Michael'),sets):
            actual=collisions(words)
            den=len(words)*(len(words)-1)//2
            draws=[collisions(rng.sample(words,count)) for _ in range(rounds)]
            lo,mid,hi=qrange(draws)
            add('repeats',test=label,source=key,pairing=pair or 'single',groups=len(words),
                types=len(set(words)),equal_pairs=actual,possible=den,per_10000=round(10000*actual/den,3),
                matched_n=count,matched_possible=count*(count-1)//2,matched025=lo,matched50=mid,matched975=hi)
    for key,data,train,test in ((book,vs,V[:2],V[2:]),('Michael',ms,M[:4],M[4:])):
        seen = {w for p in train for _,run in data[p] for w in run}
        known = {(a,b) for p in train for _,run in data[p] for a,b in zip(run,run[1:])}
        for p in test:
            joins = [(loc,a,b) for loc,run in data[p] for a,b in zip(run,run[1:])]
            usable = [(loc,a,b) for loc,a,b in joins if a in seen and b in seen]
            novel = [(loc,a,b) for loc,a,b in usable if (a,b) not in known]
            add('joins',test=label,source=key,page=p,all_pairs=len(joins),both_seen=len(usable),
                new_pair=len(novel),prev_pair=len(usable)-len(novel),
                first_new=' '.join(novel[0]) if novel else '')

def main():
    m,alt = michael(),michael(True)
    for book in books:
        v,joined=yale(book),yale(book,True)
        for name,vs,ms,v_mode,m_mode,paired,cut in [
            ('base',v,m,'plain','plain',False,4),
            ('join',joined,m,'plain','plain',False,4),
            ('linked',v,m,'linked','plain',False,4),
            ('extended',v,m,'extended','plain',False,4),
            ('types',v,m,'types','types',False,4),
            ('supply',v,alt,'plain','plain',False,4),
            ('leaf',v,m,'plain','plain',False,3),
            ('finalonly',v,m,'plain','finalonly',False,4),
            ('allographs',v,m,'plain','allographs',False,4),
            ('paired',v,m,'plain','plain',True,4)]:
            label = book+'_'+name
            compare(label, sample(book,vs,V[:2],V[2:],v_mode,paired),
                    sample('Michael',ms,M[:cut],M[cut:],m_mode,paired),name=='base')
            if name in ('base','join','supply'):
                groups(label,book,vs,ms)
    for label,a,b in [('early',M[:2],M[2:4]),('early_late',M[:2],M[4:]),('middle_late',M[2:4],M[4:])]:
        compare('control_'+label,sample('Michael_A',m,M[:4],a),sample('Michael_B',m,M[:4],b))
    for table,records in rows.items():
        with (here/(table+'.csv')).open('w',newline='',encoding='utf8') as f:
            writer=csv.DictWriter(f,fieldnames=records[0])
            writer.writeheader()
            writer.writerows(records)
        print(table,len(records))

if __name__ == '__main__':
    main()
