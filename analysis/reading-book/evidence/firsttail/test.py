"""From analysis/reading-book run python3 -m evidence.firsttail.test [--reserve]."""
from collections import Counter, defaultdict
from statistics import mean
from math import expm1, log1p
import sys
from ..model import HERE, PARTS, book, rows, fold, table, write, trans

OUT = HERE/'firsttail'
TYPES = ('G7','G3','gap')
MODES = ('any','wide')
BLOCK = PARTS | {129,130}


def locate(row, sites):
    box = [f(s.box[i] for s in sites) for i,f in enumerate((min,min,max,max))]
    return f'{row.s}/{row.n} {sites[0].ink}-{sites[-1].ink} @ '+','.join(map(str,box))


def firm(sites):
    return len(sites)==5 and all(s.codes and s.seg==sites[0].seg for s in sites)


def add(counts, sources, name, tail, row, sites):
    counts[name,()] += 1
    for i in range(1,5):
        key = name,tail[:i]
        counts[key] += 1
        if key not in sources:
            sources[key] = locate(row,sites)


def gather():
    stars = {int(t['next_ink']):int(t['star_next']) for t in table(HERE.parents[1]/'sentences/endings.tsv')
             if t['sample']!='pilot' and t['clear_match']=='1'}
    pools, examples, queries = defaultdict(Counter), defaultdict(dict), defaultdict(list)
    for scan, page in rows(book()).items():
        if scan in BLOCK:
            continue
        band = fold(scan)
        for row in page:
            if trans(row):
                sites = row.next.sites[:5]
                if firm(sites) and sites[0].codes in [(7,),(3,)]:
                    a = sites[0]
                    target = dict(scan=scan,row=row.next.n,ink=a.ink,entry=int(row.end),
                                  star=stars.get(a.ink,''),initial=f'G{a.first}',query=locate(row.next,sites))
                    queries[band].append((target,tuple(x.codes for x in sites[1:])))
            if row.kind!='line' or row.bad or not band:
                continue
            for i in range(1,len(row.sites)-4):
                sites = row.sites[i:i+5]
                if not firm(sites):
                    continue
                a,b = sites[:2]
                tail = tuple(x.codes for x in sites[1:])
                if 20<=b.box[0]-a.box[2]<=150:
                    add(pools[band],examples[band],'gap',tail,row,sites)
                if a.codes in [(7,),(3,)]:
                    add(pools[band],examples[band],f'G{a.first}',tail,row,sites)
                    prev = row.sites[i-1]
                    if prev.seg==a.seg and prev.codes and 20<=a.box[0]-prev.box[2]<=150:
                        add(pools[band],examples[band],f'wideG{a.first}',tail,row,sites)
    return pools, examples, queries


def matchup(counts,sources,tail,mode):
    names = [(mode if mode=='wide' and t!='gap' else '')+t for t in TYPES]
    draws = min(counts[name,()] for name in names)
    assert draws>0
    data = dict(mode=mode,draws=draws,follower=" ".join(f"G{k}" for k in tail[0]))
    for name,t in zip(names,TYPES):
        n = counts[name,()]
        hits = [counts[name,tail[:i]] for i in range(1,5)]
        probs = [1 if k==n else -expm1(draws*log1p(-k/n)) for k in hits]
        best = sum(x>0 for x in hits)
        data[t+'_pool'] = n
        data[t+'_counts'] = ' '.join(map(str,hits))
        data[t+'_example'] = sources.get((name,tail[:best]),'')
        data[t+'_freq'] = hits[0]/n
        data[t+'_1'] = probs[0]
        data[t+'_4'] = sum(probs)
    return data


def vote(diff):
    return 'win' if diff>1e-10 else 'loss' if diff< -1e-10 else 'tie'


def evaluate(data):
    summary = []
    for mode in MODES:
        for label in ('entry','star'):
            valid = [q for q in data if q['mode']==mode and q[label]!='']
            for length in (4,1,'freq'):
                for initial in (*TYPES[:2],'both'):
                    chosen = [q for q in valid if q['initial']==initial or initial=='both']
                    def margin(q,alt):
                        t = q['initial']
                        other = 'G7' if t=='G3' else 'G3'
                        rival = 'gap' if alt=='drop' else other
                        return q[f'{rival}_{length}']-q[f'{t}_{length}']
                    def report(task,records):
                        tally = Counter(vote(v) for s,v in records)
                        pages = defaultdict(list)
                        for s,v in records:
                            pages[s].append({'win':1,'tie':0,'loss':-1}[vote(v)])
                        pagevotes = Counter(vote(sum(v)) for v in pages.values())
                        summary.append(dict(mode=mode,label=label,length=length,initial=initial,task=task,
                            n=len(records),win=tally['win'],tie=tally['tie'],loss=tally['loss'],
                            accuracy=round((tally['win']+tally['tie']/2)/len(records),5) if records else '',
                            mean_margin=round(mean(v for s,v in records),5) if records else '',
                            scans_win=pagevotes['win'],scans_tie=pagevotes['tie'],scans_loss=pagevotes['loss']))
                    for alt in ('swap','drop'):
                        for y,name in [(1,'opening'),(0,'ordinary')]:
                            report(name+'_keep_over_'+alt, [(q['scan'],-margin(q,alt)) for q in chosen if q[label]==y])
                        if length==4:
                            report('matched_follower_'+alt,[(a['scan'],margin(a,alt)-margin(b,alt)) for a in chosen if a[label]
                                   for b in chosen if not b[label] and a['scan']==b['scan'] and a['initial']==b['initial']
                                   and a['follower']==b['follower']])
                        report('paired_'+alt,[(a['scan'],margin(a,alt)-margin(b,alt)) for a in chosen if a[label]
                               for b in chosen if not b[label] and a['scan']==b['scan'] and a['initial']==b['initial']])
    return summary


def main():
    reserve = '--reserve' in sys.argv
    name = 'reserve' if reserve else 'development'
    pools, examples, queries = gather()
    cases = []
    for band in ([0] if reserve else range(1,7)):
        counts, sources = Counter(), {}
        for j in range(1,7):
            if j!=band:
                counts.update(pools[j])
                sources.update(examples[j])
        for info,tail in queries[band]:
            for mode in MODES:
                cases.append(dict(**info,band=band,**matchup(counts,sources,tail,mode)))
    write(OUT/f'{name}-cases.tsv',cases)
    write(OUT/f'{name}.tsv',evaluate(cases))


if __name__=='__main__':
    main()
