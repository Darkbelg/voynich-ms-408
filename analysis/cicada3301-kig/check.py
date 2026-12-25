"""Reproduce the edition audit and the grammatical tests. Python 3.11, offline."""
from pathlib import Path
import csv, hashlib, html, io, re, sys
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
A = HERE.parent
sys.path.insert(0, str(A / 'translation'))
import corpus

KONRAD = A / 'decipherment-review/04-historical/biling/original/germanica/Chronologie/14Jh/KonradMegenberg'
ED = A / 'milezxbt/originals/data'
ART = ('dem', 'den', 'der', 'die')
PAIRS = (('dem', 'em'), ('den', 'en'), ('der', 'er'))
# Glosses here are hypotheses, never imported from a transliteration.
CODES = {('G64', 'G13.2'): 'dem', ('G64', 'G13.1'): 'den',
         ('G64', 'G57', 'G63'): 'der', ('G64', 'G75'): 'die',
         ('G13.2',): 'em', ('G13.1',): 'en', ('G57', 'G63'): 'er',
         ('G64', 'G13.0'): 'das?', ('G64',): 'singleton'}
TABLES = defaultdict(list)

def editions():
    # The unmodified tweet image is the authoritative record of these editorial keys.
    forms = 'daiin dain dar dy aiin ain ar or al ol y o s l r d dan chedy shedy chey shey'.split()
    quoted = [797,191,300,231,495,109,397,376,256,550,294,191,307,187,167,62]
    data = {}
    plants = {}
    matched, kept, broken = [], [], []
    split_counts = Counter()
    article = dict(zip(forms[:4], ART))
    for filename, sep, label in [('IT2a-n.txt','.', 'IT'), ('ZL3b-n.txt','.', 'ZL_split'),
                                 ('ZL3b-n.txt','', 'ZL_join')]:
        counts = defaultdict(Counter)
        for line in (ED / filename).read_text(encoding='latin-1').splitlines():
            page = re.match(r'^<(f\w+)>', line)
            if page:
                meta = dict(re.findall(r'\$(\w)=(.)', line))
                ab = meta.get('L', '?')
                if label == 'ZL_split' and meta.get('I') == 'H':
                    plants[page[1]] = ab
            match = re.match(r'^<f\w+\.[^>]+>\s+(.*)', line)
            if not match:
                continue
            if label == 'ZL_split':
                # This extra processing was reconstructed after the direct counts.
                # Keep the original editorial file intact. Non-letter tokens block contact.
                raw = re.sub(r'<[^>]+>', '', match[1].replace('<->','*').replace('<~>','*'))
                plain = re.sub(r'\[([^:\]]*):[^\]]*\]', r'\1', raw).replace('{','').replace('}','')
                words = re.split('[.,]',plain)
                split_counts.update(re.split('[.,*]',plain))
                counts['fit'].update(words)
                counts['fit_'+ab].update(words)
                ok = [w if re.fullmatch('[a-z]+',w) else None for w in words]
                matched.append([article.get(w,'') for w in ok])
                kept += [w for w in ok if w]
                if any(ok):broken.append(next(w for w in reversed(ok) if w))
            row = re.sub(r'<[^>]*>', '', match[1].replace('<->','.').replace('<~>','.'))
            bits = row.replace(',',sep).split('.')
            counts['all'].update(bits)
            counts[ab].update(bits)
        assert counts['all'].total() == {'IT':37919,'ZL_join':36278,'ZL_split':39026}[label]
        for group in ('all','A','B'):
            data[label+'_'+group] = counts[group]
        if label == 'ZL_split':
            for group in ('fit','fit_A','fit_B','fit_?'):
                data[group] = counts[group]
    data['break_at_drawing'] = split_counts
    c=data['fit']
    assert [c[k] for k in forms[:16]] == quoted
    assert c['chedy']+c['shedy']==931 and c['chey']+c['shey']==618
    assert [data['fit_'+x]['chedy'] for x in 'AB']==[1,490]
    assert (c.total(),split_counts.total(),len(kept))==(38262,39026,37189)
    for desc,k,n,claim in [('initial q-o',sum(w.startswith('qo') for w in kept),len(kept),13.9),
                         ('final l',sum(w.endswith('l') for w in kept),len(kept),16),
                         ('final y',sum(w.endswith('y') for w in kept),len(kept),40),
                         ('d last retained',broken.count('d'),c['d'],32),
                         ('s last retained',broken.count('s'),c['s'],16)]:
        TABLES['percentages'].append(dict(test=desc,number=k,total=n,percent=round(100*k/n,3),shown=claim))
    totals('ZL_fit',matched)
    for i, form in enumerate(forms):
        TABLES['editions'].append(dict(source_key=form, quoted=quoted[i] if i<len(quoted) else '',
                                         **{k:v[form] for k,v in data.items()}))
    return plants

def german():
    for chapter in range(1,90):
        page = (KONRAD / f'kon_{5000+chapter}.html').read_text()
        body, = re.findall(r'<h3>(.*?)</h3>', page, re.S)
        raw = html.unescape(re.sub(r'<[^>]*>', '', body))
        tokens = re.findall(r'[^\W\d_]+', raw.lower())
        assert len(tokens)>5
        yield chapter, tokens

def key(u):
    if not all(m.certain for m in u):
        return None
    return tuple(m.strict[:5] if m.base=='G13' else m.base for m in u)

def names(keys):
    return [CODES.get(k, '') for k in keys]

def totals(label, sequences):
    # A position is a run even when its ink is uncertain. No match across such a run.
    sizes, pairs = Counter(), Counter()
    expect = same = doubled = 0.
    triples = []
    for row in sequences:
        n = len(row)
        counts = Counter(w for w in row if w in ART)
        sizes.update(counts)
        sizes['runs'] += n
        k = counts.total()
        expect += k*(k-1)/n
        same += sum(v*(v-1)/n for v in counts.values())
        doubled += counts['dem']*(counts['dem']-1)/n
        pairs.update((x,y) for x,y in zip(row,row[1:]) if x in ART and y in ART)
        triples.extend(' '.join(t) for t in zip(row,row[1:],row[2:]) if all(x in ART for x in t))
    TABLES['contacts'].append(dict(sample=label, runs=sizes['runs'], **{w:sizes[w] for w in ART},
        pairs=pairs.total(), expected=round(expect,2), same=sum(pairs[w,w] for w in ART),
        same_expected=round(same,2), dem_dem=pairs['dem','dem'], dem_dem_expected=round(doubled,2),
        triples=len(triples), triple_readings=' / '.join(triples)))
    for x in ART:
        TABLES['pair_matrix'].append(dict(sample=label, first=x, **{y:pairs[x,y] for y in ART}))

def near(label,rows,is_german=False):
    for side,step in [('left',-1),('right',1)]:
        folds = [Counter(), Counter()]
        for leaf,keys in rows:
            for i,k in enumerate(keys):
                if (k if is_german else CODES.get(k))!='dem':
                    continue
                j=i+step
                if 0<=j<len(keys) and keys[j]:
                    folds[leaf%2][keys[j]]+=1
        for test in (0,1):
            train = folds[1-test]
            ranked = sorted(train,key=lambda k:(-train[k],k))[:5]
            hits = [folds[test][w] for w in ranked]
            TABLES['neighbours'].append(dict(sample=label, side=side,
                tested='odd' if test else 'even',eligible=folds[test].total(),top_one=hits[0],top_five=sum(hits),
                fixed_choices=' / '.join(w if is_german else ' '.join(w) for w in ranked),hits=' '.join(map(str,hits))))

def contexts(label,rows):
    around = defaultdict(Counter)
    ab = defaultdict(Counter)
    by_preceding = defaultdict(Counter)
    for scan,group,units,keys in rows:
        words=names(keys)
        if group in ('A','B'):
            ab[group].update(words)
        for i,w in enumerate(words):
            if w not in ('dem','em','den','en','der','er'):continue
            if i+1<len(keys) and keys[i+1]:around[w,'right'][keys[i+1]]+=1
            if i and keys[i-1]:
                around[w,'left'][keys[i-1]]+=1
                by_preceding[w][keys[i-1][-1]]+=1
    for long,short in PAIRS:
        for w in (long,short):
            c = by_preceding[w]
            TABLES['preceding'].append(dict(sample=label,form=w,eligible=c.total(),
                after_G63=c['G63'], after_G54=c['G54'], after_G75=c['G75'],
                after_G13=sum(v for k,v in c.items() if k.startswith('G13.'))))
        for side in ('left','right'):
            a,b = around[long,side],around[short,side]
            common=a.keys() & b.keys()
            TABLES['overlap'].append(dict(sample=label,pair=long+'/'+short,side=side,
                n_long=a.total(),n_short=b.total(),types_long=len(a),types_short=len(b),
                shared=len(common),long_with_shared=sum(a[k] for k in common),short_with_shared=sum(b[k] for k in common),
                share_both_twice=sum(min(a[k],b[k])>=2 for k in common),
                commonest=' / '.join(' '.join(k)+f' ({a[k]},{b[k]})' for k in sorted(common,key=lambda k:(-min(a[k],b[k]),k))[:5])))
        if label.startswith('plants'):
            for group in ('A','B'):
                x,y = ab[group][long],ab[group][short]
                TABLES['variants'].append(dict(sample=label,group=group,pair=long+'/'+short,
                                               long=x,short=y,short_percent=round(100*y/(x+y),1)))
                for condition in ('hook','other'):
                    z=Counter()
                    for _,g,u,keys in rows:
                        if g!=group:continue
                        for k,nxt in zip(keys,keys[1:]):
                            if k and (k[-1]=='G63')==(condition=='hook'):
                                z[CODES.get(nxt)]+=1
                    x,y=z[long],z[short]
                    TABLES['conditional'].append(dict(sample=label,group=group,pair=long+'/'+short,
                        left=condition,long=x,short=y,short_percent=round(100*y/(x+y),1) if x+y else ''))

def predict(mode, lines, boundaries):
    for label, subset in [('plant_A', [z for z in lines if z[1]=='A']),
                          ('plant_B', [z for z in lines if z[1]=='B']),
                          ('pools', [z for z in lines if 135<=z[0]<=154]),
                          ('stars', [z for z in lines if 183<=z[0]<=205])]:
        c=Counter()
        scores=defaultdict(Counter)
        clear=Counter()
        for s,_,u,keys in subset:
            for i,k in enumerate(keys):
                w=CODES.get(k)
                if w not in ('dem','em'):continue
                if i==0:
                    c['start',w]+=1
                    continue
                if not keys[i-1] or u[i-1][-1].seg!=u[i][0].seg:
                    c['skipped',w]+=1
                    continue
                hook=keys[i-1][-1]=='G63'
                if mode=='index' and boundaries[u[i-1][-1].word]=='clear':
                    clear[hook,w]+=1
                c[hook,w]+=1
                scores[s][w]+=1
                scores[s]['hit']+=(w=='em')==hook
                TABLES['choices'].append(dict(mode=mode,section=label,scan=s,line=u[i][0].line,
                    previous=corpus.addr(u[i-1]),ending=u[i-1][-1].strict,
                    ink=corpus.addr(u[i]),box=corpus.boxes(u[i]),proposed=w,
                    gap=u[i][0].box[0]-u[i-1][-1].box[2]))
        long=c[True,'dem']+c[False,'dem']
        short=c[True,'em']+c[False,'em']
        most='dem' if long>=short else 'em'
        if mode=='index':
            TABLES['clear'].append(dict(section=label,hook_long=clear[True,'dem'],hook_short=clear[True,'em'],
                other_long=clear[False,'dem'],other_short=clear[False,'em']))
        margins=[v['hit']-v[most] for v in scores.values()]
        TABLES['hook'].append(dict(mode=mode,section=label,hook_long=c[True,'dem'],hook_short=c[True,'em'],
            other_long=c[False,'dem'],other_short=c[False,'em'],correct=c[True,'em']+c[False,'dem'],
            common=max(long,short),eligible=long+short,better=sum(d>0 for d in margins),
            tied=margins.count(0),worse=sum(d<0 for d in margins),first_long=c['start','dem'],
            first_short=c['start','em'],excluded=c['skipped','dem']+c['skipped','em']))

def manuscript(meta):
    ix = {int(r['order']):'f'+r['yale_label'] for r in corpus.rows(A.parent/'index.csv')}
    boundaries = {int(r['word']):r['after'] for r in corpus.rows(corpus.VIS/'words.tsv')}
    pp = corpus.pages()
    for mode in ('index','trial'):
        lines=[]
        for s,ll in pp.items():
            for line in ll:
                if not line or line[0].kind!='line': continue
                u=list(corpus.units([line],mode))
                keys=list(map(key,u))
                g=meta.get(ix[s],'?') if 4<=s<=113 else '-'
                lines.append((s,g,u,keys))
                i=0
                while i<len(u):
                    j=i
                    while j<len(u) and CODES.get(keys[j]) in ART: j+=1
                    if j-i>=2:
                        span=sum(u[i:j],[])
                        TABLES['sequences'].append(dict(mode=mode,scan=s,folio=ix[s],line=line[0].line,
                            proposed=' '.join(names(keys[i:j])),ink=corpus.addr(span),box=corpus.boxes(span),
                            inside=' '.join(boundaries[v[-1].word] if mode=='index' else v[-1].trial for v in u[i:j-1]),
                            gaps=' '.join(str(u[k][0].box[0]-u[k-1][-1].box[2]) for k in range(i+1,j)),
                            strict=' '.join(corpus.seq(span))))
                    i=max(i+1,j)
        predict(mode,lines,boundaries)
        for sample,subset in [('all',lines),('plants',[z for z in lines if 4<=z[0]<=113])]:
            label=sample+'_'+mode
            totals(label,[names(x[3]) for x in subset])
            # Do not let the result depend on continuing across an illustration.
            # Split the line at each original segment boundary, retaining unresolved units.
            split=[]
            for _,_,u,keys in subset:
                for i,(v,k) in enumerate(zip(u,keys)):
                    if not i or v[0].seg != u[i-1][-1].seg:split.append([])
                    split[-1].append(CODES.get(k,''))
            totals(label+'_segments',split)
            contexts(label,subset)
            if sample=='plants':
                near(label,[(int(ix[s][1:-1]),keys) for s,g,u,keys in subset])
                for group in ('A','B'):
                    near(label+'_'+group,[(int(ix[s][1:-1]),keys) for s,g,u,keys in subset if g==group])
        c=Counter(w for s,g,u,k in lines for w in names(k))
        assert (c['den'],c['dem'],c['das?'])==((187,821,7) if mode=='index' else (178,802,7))

def main():
    if (HERE/'sources.tsv').exists():
        for r in corpus.rows(HERE/'sources.tsv'):
            f = HERE/r['local_path']
            assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'], f
    meta=editions()
    chapters=list(german())
    blocks=[(i,w[j:j+10]) for i,w in chapters for j in range(0,len(w),10)]
    for label,lines in [('Konrad_10',blocks),('Konrad_whole',chapters)]:
        totals(label,[w for i,w in lines])
        near(label,lines,True)
    manuscript(meta)
    for name,rows in TABLES.items():
        out=io.StringIO()
        writer=csv.DictWriter(out,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
        path=HERE/(name+'.tsv')
        if '--write' in sys.argv:path.write_text(out.getvalue())
        assert out.getvalue()==path.read_text(),path
        print(name,len(rows))

if __name__=='__main__': main()
