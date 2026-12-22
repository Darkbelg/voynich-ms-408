"""Audit both editions' cuts and the original transfer scores. Python 3.10+, Node."""
import csv
import gzip
import hashlib
import json
import math
import subprocess
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
E = HERE.parent
ARMS = E/'arms'
BOOK = E.parent
RESERVE = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,
           145,146,147,148,167,168,175,176,191,192,199,200}
EXCLUDE = {128,132,156,164,165,171,179,181}
SCANS = set(range(3,207))
FOLD = {s: 0 if s in RESERVE else bisect_left([42,82,120,158,182,206],s)+1 for s in SCANS}
GAP = {'possible','clear'}
END = {'layout','star','reviewed','lower','upper','inside'}

def table(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def indexed(path, index):
    rows = {}
    for row in table(path):
        k = index(row)
        assert k not in rows, (path,k)
        rows[k] = row
    return rows

def save(name, rows):
    with (HERE/name).open('w') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def check_inventory(pages):
    """Compare every retained position, in run order, with the live visual book."""
    runs = {run[0]: (p['scan'], iter(run[5])) for p in pages for _,_,rr in p['lines'] for run in rr}
    with subprocess.Popen(['node', BOOK.parent/'parallel/inventory.cjs', '--mode', 'parts'],
                          stdout=subprocess.PIPE) as stream:
        for record in stream.stdout:
            m = json.loads(record)
            if m['feature'] or m['status'] in {'folio','separate'}:
                continue
            scan, it = runs[m['word']]
            pos = next(it)
            assert m['scan']==scan and pos[:6] == [m['id'],m['code'] or '?',m['variant'] or '',
                                                    m['part'] or 0,int(m['tentative']),m['box']]
            assert (pos[6] if len(pos)>6 else []) == m['aliases']
        assert stream.wait()==0
    assert all(next(it,None) is None for scan,it in runs.values())

@dataclass
class Site:
    ink: int
    part: int
    seg: int
    codes: tuple
    box: tuple
    reason: str
    mark: list

@dataclass
class Cut:
    scan: int
    row: int
    kind: str
    role: str
    site: Site
    successor: Site|None
    left: tuple
    right: tuple
    spacing: int|float|None
    samples: tuple
    triplets: tuple
    omit: bool
    unsure: bool

    def outcome(self):
        if self.role=='line' and not self.omit:
            if -25<=self.spacing<=6:
                return 0
            if 20<=self.spacing<=150:
                return 1
        return None

    def transition(self):
        return self.role=='wrap' and not self.omit and not self.unsure

def parse(p):
    rows = []
    s = p['scan']
    expected = iter(p['evidence'])
    reasons = iter(p['divisions'])
    seen = set()
    for number,kind,runs in p['lines']:
        places = []
        for word,segment,before,after,join,marks in runs:
            for ink,group in groupby(marks, key=lambda a:a[0]):
                assert ink not in seen
                seen.add(ink)
                seq = list(group)
                for _ in seq[1:]:
                    assert next(expected)[:2]==['none','joined']
                codes = tuple(a[1] for a in seq if a[1]!='?' and not a[4])
                if len(codes)!=len(seq):
                    codes = ()
                edges = [a[5] for a in seq]
                box = tuple(f(xs) for f,xs in zip((min,min,max,max),zip(*edges)))
                places.append(Site(ink,seq[-1][3],segment,codes,box,'',next(expected)))
            places[-1].reason = next(reasons)
        rows.append((number,kind,places,any(t.reason=='inside' for t in places)))
    assert next(expected,None) is None and next(reasons,None) is None
    labels = []
    cuts = []
    for j,(n,k,seq,bad) in enumerate(rows):
        if k=='label' and len(seq)>=3 and all(t.codes for t in seq):
            for i,t in enumerate(seq):
                labels.extend([('begin',t.codes[0],i==0),('end',t.codes[-1],i==len(seq)-1)])
        for i,a in enumerate(seq):
            left = seq[max(0,i-4):i+1][::-1]
            right = seq[i+1:i+6]
            omit = bad
            last = i==len(seq)-1
            if last:
                role = 'edge'
                if k=='ring' and i:
                    right = seq[:5]
                    role = 'ring'
                elif k=='line' and j+1<len(rows) and rows[j+1][:2]==(n+1,'line'):
                    role = 'wrap'
                    right = rows[j+1][2][:5]
                    omit |= rows[j+1][-1]
            else:
                role = k if k=='ring' or a.seg==right[0].seg else 'join'
            b = right[0] if right else None
            d = None
            if role in {'line','label','ring','turned'}:
                l,t,r,u = a.box
                x,y,z,w = b.box
                d = x-r if role=='line' else round(math.hypot(max(0,x-r,l-z),max(0,y-u,t-w)),1)
            L = tuple(t.codes[-1] if t.codes else None for t in left)
            R = tuple(t.codes[0] if t.codes else None for t in right)
            pairs = []
            for h,(x,y) in enumerate(zip(left[:3],right[:3])):
                if a.seg!=x.seg or b.seg!=y.seg or not (x.codes and y.codes):
                    break
                pairs.append((L[h],R[h]))
            samples = tuple(tuple(pairs[:h]) for h in range(1,len(pairs)+1))
            triplets = (tuple(t.codes for t in left[:3]),tuple(t.codes for t in right[:3])) if len(pairs)==3 else ()
            unsure = last and k!='label' and n in p.get('layout',{}).get('open',[])
            cuts.append(Cut(s,n,k,role,a,b,L,R,d,samples,triplets,omit,unsure))
    return labels,cuts

def counts(labels,cuts):
    c = Counter()
    for kind,code,edge in labels:
        c[kind,edge] += 1
        c[kind,edge,code] += 1
    for cut in cuts:
        y = cut.outcome()
        category = None
        if y is not None and cut.samples:
            c['interval',y] += 1
            for key in cut.samples:
                c[key,y] += 1
            if len(cut.samples)>1:
                c['outer',cut.samples[1][-1],y] += 1
            if y:
                category = 'gap'
        if cut.transition():
            entry = cut.site.reason in END
            category = 'entry' if entry else 'wrap'
            for side,forms in enumerate([cut.left,cut.right]):
                for i,code in enumerate(forms):
                    if code:
                        c[side,i,entry] += 1
                        c[side,i,entry,code] += 1
        if category and cut.triplets:
            c[category] += 1
            for side,t in enumerate(cut.triplets):
                c[category,side,t] += 1
            if category=='entry':
                c['exact',cut.triplets] += 1
    return c

def score(cut,c):
    pair = outer = context = None
    n = 0
    for i,key in enumerate(cut.samples):
        total = c[key,0]+c[key,1]
        if i==0:
            n = total
            pair = context = (c[key,1]+5*c['base'])/(n+5)
        else:
            context = (c[key,1]+15*context)/(total+15)
            if i==1:
                t = key[-1]
                outer = (c['outer',t,1]+5*c['base'])/(c['outer',t,0]+c['outer',t,1]+5)
    detached = 0
    if cut.right:
        for kind,code in [('end',cut.left[0]),('begin',cut.right[0])]:
            if c[kind,True,code]+c[kind,False,code]:
                at,away = [(1+c[kind,b,code])/(20+c[kind,b]) for b in [True,False]]
                detached += math.log2(at/away)
    bits = []
    if cut.role=='wrap':
        for side,forms in enumerate([cut.left,cut.right]):
            v = [0.]*5
            for i,code in enumerate(forms):
                if code:
                    at,away = [(2+c[side,i,b,code])/(40+c[side,i,b]) for b in [True,False]]
                    v[i] = math.log2(at/away)
            bits.append(v)
    return pair,outer,context,detached,n,bits

def trial(cut,values,revised):
    pair,outer,x,dedge,n,bits = values
    reason,role,d = cut.site.reason,cut.role,cut.spacing
    if reason in END:
        firm = bits and all(cut.right) and len(cut.right)==5 and sum(bits[1])>=2 and not cut.omit
        return ('stop','strong' if firm else 'tentative')
    unresolved = ('none','open')
    if cut.unsure or role=='edge':
        return unresolved
    supports = n>=20 and dedge>0
    if role in {'wrap','join'}:
        return ('space','tentative') if supports and x>=.60 and not cut.omit else unresolved
    if d>150 or reason=='wide':
        return unresolved
    if reason in GAP:
        keep = revised and (role!='line' or cut.left[0] in {'G54','G63'} or cut.right[0]=='G54')
        if not keep and d<13 and n>=20 and x<.2:
            return unresolved
        firm = role=='line' and d>=20 and supports and x>=.75
        return ('space','strong' if firm else 'tentative')
    if role=='line' and d>=10 and supports and x>=.8:
        return ('space','tentative')
    if d>=20 or (n==0 and d>=10) or (supports and x>=.6):
        return unresolved
    return ('none','joined')

def auc(rows, index):
    neg = sorted(x[index] for y,x in rows if not y)
    pos = [x[index] for y,x in rows if y]
    if not pos or not neg:
        return None
    return sum(bisect_left(neg,x)+bisect_right(neg,x) for x in pos)/(2*len(neg)*len(pos))

def check_results(data,f,model_names,reference):
    result = {}
    for (task,subset),names in model_names.items():
        strata = data[task,subset]
        for j,name in enumerate(names):
            ok = {k:auc(rows,j) for k,rows in strata.items()}
            ok = {k:a for k,a in ok.items() if a is not None}
            total = sum(len(strata[k]) for k in ok)
            positives = sum(y for k in ok for y,_ in strata[k])
            got = (len(ok),positives,total,round(mean(ok.values()),5),sum(a>.5 for a in ok.values()))
            idx = (task,f,subset,name)
            assert got==reference.pop(idx), (idx,got)
            result[task,subset,name] = ok
    return result

def key(r):
    return int(r['scan']),int(r['ink']),int(r['part'])

def check_earlier(pages):
    """Reconstruct the earlier edition from the run boxes and layout anchors."""
    anchors = {int(r['run']):r for r in table(BOOK/'layout/anchors.tsv')}
    for p,totals in zip(pages, table(BOOK/'layout/coverage.tsv'), strict=True):
        assert p['scan']==int(totals['scan'])
        marks = iter(p['divisions'])
        old = Counter()
        for n,k,runs in p['lines']:
            for i,run in enumerate(runs):
                last = i==len(runs)-1
                reason = next(marks)
                old[reason] += 1
                if run[0] in anchors:
                    ref = anchors.pop(run[0])
                    assert key(ref)==(p['scan'],run[-1][-1][0],run[-1][-1][3])
                    assert int(ref['row'])==n and ref['kind']==k
                    if ref['decision']=='end':
                        assert reason in END and (reason=='inside')!=last
                        continue
                    if last:
                        assert n in p['layout']['open']
                if last and k!='ring':
                    assert not reason
                    continue
                after = runs[(i+1)%len(runs)]
                if after[4]:
                    assert reason=='join'
                    continue
                l,t,r,u = run[-1][-1][5]
                x,y,z,w = after[-1][0][5]
                d = x-r if k=='line' else math.hypot(max(0,x-r,l-z),max(0,y-u,t-w))
                assert reason==('wide' if d>150 else run[3].rstrip('^'))
        assert old['clear']==int(totals['clear']) and old['possible']==int(totals['doubtful'])
        assert sum(old[x] for x in END)==int(totals['ends'])
    assert not anchors

def reader_data():
    """Rebuild paired interval assessments from the individual TSV files."""
    answers = {}
    for left,right in [('reed','rose'),('pine','poppy'),('alder','ash'),('clover','cedar'),
                       ('ivy','iris'),('laurel','lime')]:
        for side,reader in enumerate((left,right)):
            for row in table(E/'ink'/(reader+'.tsv')):
                s,n = int(row['scan']),int(row['row'])
                hits = {}
                for rank,field in [(1,'doubtful'),(2,'clear')]:
                    for ink in row[field].split(','):
                        if ink!='-':
                            assert int(ink) not in hits
                            hits[int(ink)] = rank
                answers[s,n,side] = hits
    return answers

def inspection(review,live):
    """Keep row and both neighbouring IDs in the inspection comparison."""
    reports = {}
    batches = [(E/'inspection',i,70) for i in range(10)]
    if live:
        batches.extend([(ARMS,'early',16),(ARMS,'late',18),(ARMS,'leaf',2),(E/'carry','hooks',4),(E/'pockets','pockets',7),(E/'pivot','pivot',4),(E/'cupend','cupend',9),(E/'distances','distances',7),(E/'flanks','flanks',10),(E/'cupnumber','cupnumber',2),(E/'hidden','hidden',1),(E/'progression','progression',2),(E/'slot16','slot16',4),(E/'carry17','carry17',5),(E/'restart18','restart18',3),(E/'link19','link19',6),(E/'link20','link20',5),(E/'turn21','turn21',2)])
    for folder,batch,size in batches:
        files = [table(folder/f'{batch}{suffix}.tsv') for suffix in ('','a','b')]
        count = 0
        for loc,a,b in zip(*files,strict=True):
            ids = ['scan','row','left','right']
            for r in [a,b]:
                assert all(loc[k]==r[k] for k in ids)
                assert r['gap'] in {'close','unsure','wide'} and r['evidence'].strip()
            ref = int(loc['scan']),int(loc['left'])
            assert ref not in reports
            reports[ref] = batch,loc,a,b
            count += 1
        assert count==size, batch
    veto = {(int(r['scan']),int(r['left'])) for r in table(E/'challenge/agreement.tsv')
            if 'close' in (r['a'],r['b'])}
    veto |= {key(r)[:2] for r in table(E/'ink/agreement.tsv') if '0' in (r['left'],r['right'])}
    reviewed = {key(r)[:2] for r in table(review) if r['strength']=='open'}
    return reports,veto,reviewed

def published(cut,prior,pre,reports,veto,reviewed,summary,outcomes):
    a,b = cut.site,cut.successor
    ref = cut.scan,a.ink
    target = cut.role=='line' and prior!=pre[0]
    if ref not in reports:
        assert not target and 'Reader A judged the gap' not in a.mark[2],ref
        return pre
    assert cut.role=='line'
    batch,loc,left,right = reports.pop(ref)
    assert int(loc['right'])==b.ink and int(loc['row'])==cut.row
    assert int(loc['x'])==(a.box[2]+b.box[0])//2
    assert int(loc['y'])==(a.box[1]+a.box[3]+b.box[1]+b.box[3])//4
    assert int(loc['left_center'])==(a.box[0]+a.box[2])//2
    assert int(loc['right_center'])==(b.box[0]+b.box[2])//2
    wide = left['gap']==right['gap']=='wide'
    kind = 'control'
    if not target:
        assert pre[1] in {'joined','strong'} and a.codes and b.codes
        summary['control',pre[1],wide] += 1
        result = pre
    else:
        kind = 'addition' if prior=='none' else 'withdrawal'
        blocked = ref in veto or ref in reviewed
        summary['target',pre[0],wide,blocked] += 1
        result = ('space','tentative') if wide and not blocked else ('none','open')
        assert ('Before the paired check' in a.mark[2]) == (batch not in ('pockets','pivot','cupend','distances','flanks','cupnumber','hidden','progression','slot16','carry17','restart18','link19','link20','turn21'))
        assert a.mark[2].startswith('Keep a tentative space.' if result[0]=='space' else 'Leave open')
    suffix = ''
    for label,record in [('A',left),('B',right)]:
        width = '' if record['px']=='?' else " (about "+record['px']+" px)"
        suffix += f" Reader {label} judged the gap {record['gap']}{width}. {record['evidence']}"
    assert a.mark[2].endswith(suffix),ref
    expected = dict(loc,batch=str(batch),kind=kind,earlier=prior,before=pre[0],a=left['gap'],b=right['gap'],
                    prior_close=str(int(ref in veto)),reviewed_open=str(int(ref in reviewed)),
                    decision=result[0],strength=result[1])
    assert outcomes.pop(ref)==expected,ref
    return result

def check_coverage(pages,stats,coverage):
    for p,r in zip(pages,table(coverage),strict=True):
        s = p['scan']
        c = stats[s]
        assert int(r['scan'])==s and r['folio']==p['label']
        assert r['photograph']==p['source'] and r['yale']==p['yale']
        expected = [c[k] for k in ('space_strong','space_tentative','stop_strong','stop_tentative',
                                    'none_open','none_joined')]
        assert sum(expected)==c['sites']
        expected.extend([c['added_line']+c['added_wrap']+c['added_join'],c['withheld_space'],c['withheld_stop']])
        cols = ('strong_spaces','tentative_spaces','strong_stops','tentative_stops','open','joined',
                'added_spaces','removed_spaces','removed_stops')
        if 'added_stops' in r:
            cols += ('added_stops',)
            expected.append(c['added_stops'])
        assert [int(r[k]) for k in cols]==expected,(s,r,expected)

def check_decision(cut,prior,mark,grade,register):
    if prior!=mark or grade=='open' or mark=='stop':
        a = cut.site
        r = register.pop((cut.scan,a.ink,a.part))
        assert (int(r['row']),r['kind'],r['previous'],r['proposal'],r['strength']) == (
                 cut.row,cut.role,prior,mark,grade)
        assert r['box']==' '.join(map(str,a.box))
        assert r['next']==(str(cut.successor.ink) if cut.successor else '')

def inspect_key(r):
    return int(r['scan']),int(r['left'])

def check_explanation(cut,values,counts):
    """Check displayed training counts and scores even when the mark did not change."""
    _,_,context,_,n,bits = values
    d,reason = cut.spacing,cut.site.reason
    text = cut.site.mark[2].casefold()
    if cut.role=='wrap' and not cut.omit and (reason in END or cut.unsure):
        assert f'{sum(bits[1]):+.2f} bits' in text, (cut.scan,cut.site.ink)
    if d is None or d>150 or reason in END or reason=='wide' or cut.unsure:
        return
    interval = f'boxes {d:g} px apart.' if d>=0 else f'boxes overlap by {-d:g} px.'
    if n:
        wide = counts[cut.samples[0],1]
        interval += f' same pair in other scans, {wide}/{n} wide among decisive intervals. context score {context:.2f}.'
    else:
        interval += ' no reliable pair comparison.'
    assert interval in text, (cut.scan,cut.site.ink,interval,text)

def audit(pages,live):
    review = E/'review.tsv' if live else ARMS/'review-before.tsv'
    coverage = E/'coverage.tsv' if live else ARMS/'coverage-before.tsv'
    inspection_log = E/'inspection/outcomes.tsv' if live else ARMS/'outcomes-before.tsv'
    decisions = ARMS/'decisions.tsv' if live else E/'inspection/before.tsv'
    check_earlier(pages)
    by_scan = {p['scan']:parse(p) for p in pages}
    assert {s for s,(_,cuts) in by_scan.items() if cuts}==SCANS
    train = {s:counts(*by_scan[s]) for s in SCANS-RESERVE-EXCLUDE}
    changes = indexed(decisions,key)
    if not live:
        assert decisions.read_bytes()==(E/'decisions.tsv').read_bytes()
    reports,veto,reviewed = inspection(review,live)
    outcomes = indexed(inspection_log,inspect_key)
    assert len(outcomes)==len(reports)==(807 if live else 700)
    if live:
        for r in table(ARMS/'outcomes-before.tsv'):
            assert outcomes[inspect_key(r)]['kind']==r['kind'], inspect_key(r)
        fresh = Counter(r['kind'] for r in outcomes.values() if r['batch'] in {'early','late'})
        assert fresh=={'withdrawal':22,'control':12}, fresh
        for ink in (168028005,168028008):
            leaf = outcomes[168,ink]
            assert (leaf['batch'],leaf['kind'],leaf['reviewed_open'])==('leaf','withdrawal','1')
    photo_summary = Counter()
    published_stats = defaultdict(Counter)
    overrides = indexed(review,key)
    references = {}
    internal = {}
    transitions = {}
    hist = {}
    # There is only one held-out experiment. Its tables belong to the frozen edition.
    for stem in (() if live else ('development','reserve')):
        for r in table(E/(stem+'.tsv')):
            references[r['test'],int(r['fold']),r['sample'],r['model']] = (
                int(r['strata']),int(r['positive']),int(r['total']),float(r['macro_auc']),int(r['won']))
        for r in table(E/(stem+'-internal.tsv')):
            internal[int(r['fold'])] = Counter({k:int(v) for k,v in r.items() if k!='fold'})
        for r in table(E/(stem+'-transitions.tsv')):
            transitions[int(r['scan']),int(r['row'])] = (int(r['ink']),int(r['next_ink']),int(r['entry']),
                                                         float(r['end_bits']),float(r['start_bits']))
        for r in table(E/(stem+'-spacing.tsv')):
            hist[int(r['fold']),r['recorded'],r['interval'],int(r['bin'])] = int(r['n'])
    model_names = {('spacing','scan'):['pair','context','outer','detached'],
                   ('spacing','scan_pair'):['context'],('spacing','mid_scan_pair'):['context'],
                   **{('restart',k):['last','last5','first','next4','first5','both'] for k in ['scan','scan_first']}}
    stats = defaultdict(Counter)
    changes_by_role = Counter()
    reader_rows = {} if live else reader_data()
    paired = {} if live else indexed(E/'ink/agreement.tsv',key)
    paired_counts = Counter()
    within_row = Counter()
    histogram = Counter()
    reserve = []
    sensitivity = Counter()
    for f in range(7):
        testing = {s for s in SCANS if FOLD[s]==f}
        training = (set(train)-testing) - ({129,130} if f==0 else set())
        assert not training & (RESERVE|testing|EXCLUDE)
        c = Counter()
        for s in training:
            c.update(train[s])
        c['base'] = c['interval',1]/(c['interval',0]+c['interval',1])
        data = defaultdict(lambda:defaultdict(list))
        hits = Counter()
        for s in sorted(testing):
            rec = stats[s]
            for cut in by_scan[s][1]:
                a = cut.site
                idx = (s,a.ink,a.part)
                values = score(cut,c)
                pair,outer,context,detached,n,bits = values
                prior = 'space' if a.reason in GAP else 'stop' if a.reason in END else 'none'
                frozen = trial(cut,values,False)
                if (s,cut.row,0) in reader_rows and cut.kind!='label':
                    within_row[s,cut.row] += 1
                    if cut.role=='line' or (cut.role=='ring' and within_row[s,cut.row]<60 and a.seg==cut.successor.seg):
                        r = paired.pop(idx)
                        ranks = tuple(reader_rows[s,cut.row,j].pop(a.ink,0) for j in (0,1))
                        assert ranks==(int(r['left']),int(r['right']))
                        assert int(r['row'])==cut.row and int(r['next'])==cut.successor.ink
                        assert r['old']==(a.reason or '-') and float(r['px'])==cut.spacing
                        assert (r['decision'],r['strength'])==frozen
                        assert (float(r['score']) if r['score'] else None)==(round(context,4) if context!=None else None)
                        assert round(detached,4)==float(r['detached'])
                        paired_counts['total'] += 1
                        paired_counts[ranks,'earlier',prior] += 1
                        paired_counts[ranks,'frozen',frozen[0]] += 1
                        if 20<=cut.spacing<=150:
                            paired_counts[ranks,'wide',cut.role] += 1
                        if frozen[1]=='strong':
                            paired_counts[ranks,'strong'] += 1
                        if prior!=frozen[0]:
                            paired_counts['changed',prior,frozen[0]] += 1
                draft = trial(cut,values,True)
                rec['revised'] += frozen!=draft
                final = draft
                if idx in overrides:
                    r = overrides.pop(idx)
                    assert int(r['row'])==cut.row and draft==(r['before'],r['grade']), (idx,draft,r)
                    assert r['basis'].casefold() in a.mark[2].casefold(), idx
                    final = r['after'],r['strength']
                    rec['manual'] += draft!=final
                else:
                    check_explanation(cut,values,c)
                current = published(cut,prior,final,reports,veto,reviewed,photo_summary,outcomes)
                assert tuple(a.mark[:2])==current, (idx,a.mark,current)
                tally = published_stats[s]
                tally['sites'] += 1
                tally['_'.join(current)] += 1
                if current[0]!=prior:
                    tally['added_stops' if current[0]=='stop' else 'added_'+cut.role if prior=='none' else 'withheld_'+prior] += 1
                mark,grade = final
                rec['sites'] += 1
                rec['old_'+prior] += 1
                rec[mark+'_'+grade] += 1
                if prior!=mark:
                    changes_by_role[prior,mark,cut.role] += 1
                    if prior=='none':
                        rec['added_'+cut.role] += 1
                    else:
                        rec['withheld_'+prior] += 1
                check_decision(cut,prior,mark,grade,changes)
                if live:
                    continue
                y = cut.outcome()
                if cut.role=='line' and context is not None and not cut.omit:
                    group = 'close' if y==0 else 'wide' if y==1 else 'mid' if 6<cut.spacing<20 else 'other'
                    histogram[f,a.reason or 'unmarked',group,min(4,int(context*5))] += 1
                    if y is not None and outer is not None:
                        data['spacing','scan'][s].append((y,(pair,context,outer,detached)))
                        data['spacing','scan_pair'][s,cut.samples[0]].append((y,(context,)))
                    if group=='mid':
                        data['spacing','mid_scan_pair'][s,cut.samples[0]].append((cut.spacing>=13,(context,)))
                        if outer is not None:
                            data['mid','full'][s,cut.samples[0]].append((cut.spacing>=13,(context,)))
                    if not f:
                        sensitivity[group,'has_pair'] += 1
                        sensitivity[group,'has_outer'] += outer is not None
                        sensitivity[group,'old_gap'] += prior=='space'
                if cut.transition():
                    left,right = bits
                    entry = int(prior=='stop')
                    scores = (left[0],sum(left),right[0],sum(right[1:]),sum(right),sum(left+right))
                    data['restart','scan'][s].append((entry,scores))
                    data['restart','scan_first'][s,cut.right[0]].append((entry,scores))
                    if len(cut.right)==5 and all(cut.right) and len(cut.left)==5 and all(cut.left):
                        data['restart','complete'][s].append((entry,scores))
                    ref = transitions.pop((s,cut.row))
                    assert ref==(a.ink,cut.successor.ink,entry,round(sum(left),3),round(sum(right),3))
                    if not f:
                        sensitivity['entry',entry] += 1
                        if cut.right[0] in {'G7','G3'}:
                            sensitivity['G7 or G3',entry] += 1
                if y==1 and cut.triplets:
                    hits['gaps'] += 1
                    hits['exact'] += c['exact',cut.triplets]>0
                    ok = []
                    for j,t in enumerate(cut.triplets):
                        h = c['entry',j,t]
                        ok.append(h>=3 and all(h*c[u]>2*c[u,j,t]*c['entry'] for u in ['wrap','gap']))
                        hits[('closing','opening')[j]] += ok[-1]
                    hits['both'] += all(ok)
        if live:
            continue
        assert hits==internal.pop(f), (f,hits)
        aucs = check_results(data,f,model_names,references)
        if f==0:
            print('Reserve training scans',len(training),'labels',c['begin',True])
            print('Reserve coverage',sensitivity)
            for s in sorted(testing):
                row = dict(scan=s)
                for task in ['spacing','restart']:
                    rows = data[task,'scan'][s]
                    row[task+'_n'] = len(rows)
                    row[task+'_positive'] = sum(y for y,_ in rows)
                    for name in model_names[task,'scan']:
                        scores = aucs[task,'scan',name]
                        row[name] = round(scores[s],6) if s in scores else ''
                reserve.append(row)
            for task,m,b in [('spacing','context','pair'),('restart','first5','first'),
                             ('restart','both','first'),('restart','both','first5')]:
                base = aucs[task,'scan',b]
                diffs = [v-base[s] for s,v in aucs[task,'scan',m].items()]
                print(m,'vs',b,'wins/ties/losses',sum(d>0 for d in diffs),diffs.count(0),sum(d<0 for d in diffs))
            for task,subset,indices in [('mid','full',[0]),('restart','complete',[1,2,4,5])]:
                for j in indices:
                    elig = [rows for rows in data[task,subset].values() if auc(rows,j) is not None]
                    print(task,subset,j,len(elig),sum(map(len,elig)),round(mean(auc(rows,j) for rows in elig),5))
    assert not any([overrides,changes,internal,references,transitions,reports,outcomes])
    check_coverage(pages,published_stats,coverage)
    print('Inspection',photo_summary)
    print('Publication',sum(published_stats.values(),Counter()))
    if live:
        print('Verified corrected decisions, 807 paired inspections and live coverage.')
        return
    assert not paired and not any(reader_rows.values())
    print('Independent assessments',paired_counts)
    assert histogram==hist
    print('Changes',changes_by_role)
    names = ('sites old_space old_stop space_strong space_tentative stop_strong stop_tentative '
             'none_open none_joined added_line added_wrap added_join withheld_space withheld_stop revised manual').split()
    output = [dict(scan=s,fold=FOLD.get(s,''),**{k:stats[s][k] for k in names}) for s in sorted(by_scan)]
    for desc,ss in [('all',SCANS),('reserve',RESERVE)]:
        print(desc,{k:sum(stats[s][k] for s in ss) for k in names})
    save('scans.tsv',output)
    save('reserve-by-scan.tsv',reserve)
    print('Verified historical decisions, per-fold scores, transitions, bins and internal tests.')

def trial_marks(page):
    """Track physical addresses by ink and part, separately from display order."""
    i = 0
    divisions = iter(page['divisions'])
    for _,_,runs in page['lines']:
        for *_,marks in runs:
            for j,m in enumerate(marks):
                reason = next(divisions) if j==len(marks)-1 else ''
                yield (m[0],m[3]), [*page['evidence'][i][:2],reason]
                i += 1
    assert i==len(page['evidence']) and next(divisions,None) is None

def check_order(before,live):
    """Reconstruct the only allowed inventory change, retaining every position field."""
    orders = indexed(ARMS/'orders.tsv',lambda r:(int(r['scan']),int(r['run'])))
    assert len(orders)==24
    for k in before.keys() | live.keys():
        if k!='pages':
            assert before[k]==live[k], k
    ledgers = {edition:list(table(E/'carry/before'/source)) for edition,source in
               [('edition4','sites.tsv'),('edition5','fifth.tsv'),('edition6','sixth.tsv'),('edition7','seventh.tsv'),('edition8','eighth.tsv'),('edition9','ninth.tsv'),('edition10','tenth.tsv'),('edition11','eleventh.tsv'),('edition12','twelfth.tsv'),('edition13','thirteenth.tsv'),('edition14','fourteenth.tsv'),('edition15','fifteenth.tsv'),('edition16','sixteenth.tsv'),('edition17','seventeenth.tsv'),('edition18','eighteenth.tsv'),('edition19','nineteenth.tsv'),('edition20','twentieth.tsv')]}
    for p,q in zip(before['pages'],live['pages'],strict=True):
        s = p['scan']
        isolated={139:[1,2,3,4,5,6,7,8,25,45],145:list(range(1,11)),158:[55,56]}
        if s in isolated:
            p['detachedRows']=isolated[s]
        prior = dict(trial_marks(p))
        history = {}
        for i,(address,decision) in enumerate(trial_marks(q)):
            previous = prior.pop(address)
            if previous!=decision:
                history[str(i)] = previous
        assert not prior
        if history:
            p['priorTrial'] = history
        marks = list(trial_marks(q))
        for edition,records in ledgers.items():
            for t in records:
                if int(t['scan'])!=s:continue
                i = int(t['idx'])
                address,decision = marks[i]
                assert address==(int(t['ink']),int(t['part']))
                prior_mark = [t['decision'],t['grade']]
                if prior_mark!=decision[:2]:
                    p.setdefault(edition,{})[str(i)] = prior_mark
        for _,_,runs in p['lines']:
            for run in runs:
                order = orders.pop((s,run[0]),None)
                if order:
                    marks = run[-1]
                    first,second = int(order['first']),int(order['second'])
                    i, = [j for j,m in enumerate(marks) if m[0]==second]
                    assert marks[i][:2]==[second,'G7'] and marks[i+1][:2]==[first,'G87'], order
                    marks[i],marks[i+1] = marks[i+1],marks[i]
        for k in p.keys() | q.keys():
            if k!='evidence':
                assert p[k]==q[k], (s,k)
    assert not orders, orders

def read_book(data):
    return json.loads(data.decode().removeprefix('const manuscript=').rstrip(';\n'))

def main():
    frozen = gzip.decompress((ARMS/'before.js.gz').read_bytes())
    assert hashlib.sha256(frozen).hexdigest()=='87a079f54c10efcd0dd80f9c777924f6a84040bf00dbb552d5ceee053b8bdea4'
    before = read_book(frozen)
    del frozen
    print('Frozen edition')
    audit(before['pages'],False)
    live = read_book((BOOK/'readings.js').read_bytes())
    check_order(before,live)
    del before
    check_inventory(live['pages'])
    print('Verified live inventory and 24 changes in order.')
    audit(live['pages'],True)

if __name__=='__main__':
    main()
