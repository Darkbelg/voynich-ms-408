"""Read-only V1 audit. Run with python3, no command-line options."""
import csv
import hashlib
import io
import re
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent
BASE = OUT.parents[2]
MAN = 'coordination/development-v1.sha256'
SHA = '226794b902cd8ea03370f24aa2d45ea15ead70fec81f6eb904f0ac0b3ccfedd0'
checked = {}
def check(condition, *info):
    if not condition:
        raise ValueError(info)

def read(path, digest):
    data = (BASE / path).read_bytes()
    check(hashlib.sha256(data).hexdigest() == digest, path)
    checked[path] = digest
    return data.decode('utf-8-sig')

def listing(content):
    result = {}
    for line in content.splitlines():
        digest, name = line.split('  ',1)
        if name.startswith('../'):
            continue
        check(not Path(name).is_absolute() and '..' not in Path(name).parts and
              'supplement-01' not in name and 'private' not in Path(name).parts and name not in result, name)
        result[name] = digest
    return result

def table(name, data):
    return list(csv.DictReader(io.StringIO(data),delimiter='\t' if name.endswith('.tsv') else ','))

def save(name, header, rows):
    with (OUT/name).open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)

top = listing(read(MAN,SHA))
shared = {f:read(f,v) for f,v in top.items()}
teams = {p.split('/')[0]:listing(txt) for p,txt in shared.items() if p.endswith('/frozen.sha256')}
check(len(teams)==6)
split=table('split.csv',shared['10-checks/split.csv'])
parts={int(r['scan']):r['split'] for r in split}
groups={r['group']:r['split'] for r in split}
check(len(split)==len(parts)==213 and set(parts)==set(range(1,214)))
check(all(groups[r['group']]==r['split'] for r in split))
dev={s for s,p in parts.items() if p=='development'}
nav=table('navigation.csv',shared['coordination/development-navigation.csv'])
panels={(int(r['scan']),r['panel']):tuple(int(r[k]) for k in ('left','top','right','bottom')) for r in nav}
check(len(panels)==len(nav) and {s for s,p in panels}==dev)
statuses=[]; assignments=[]; views=[]; readers=[]; links=[]; totals=[]; pair_panels=[]
def rid(r):
    return r['reader'].lstrip('r')
def ident(r):
    return int(r['scan']),r['panel'],rid(r),r['line'],int(r['order'])
def rect(r):
    return [int(r[k]) for k in ('x0','y0','x1','y1')]
def hit(a,b):
    return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
def flatten(data):
    return ' '.join(map(str,data))
for t,(team,files) in enumerate(teams.items(),1):
    def get(f):
        return read(team+'/'+f,files[f])
    def rows(f):
        return table(f,get(f))
    for f in (['report.md'] + {
        1:['method.md','r01/batch2/notes.md','paired.csv','intervals.csv'],
        2:['readers/09/batch4.md'],3:['exposure.md','gaps.md','lead/spans.tsv'],
        4:['folds.md','gaps.md','lead/series.tsv','readers/06/correction.md'],
        5:['gaps.csv','r03/report.md','r04/report.md','r06/batch3.md','r07/report.md'],
        6:['handoff.md','gaps.csv','gap-check.csv','readers/09/notes.md','readers/10/notes.md']
    }[t]):
        get(f)
    cov=rows('coverage.csv')
    seq=defaultdict(list)
    byscan=defaultdict(list)
    for r in rows('assignment.csv'):
        s=int(r['scan']); u=rid(r)
        check(s in dev and s not in seq[u] and int(r['position'])==len(seq[u])+1,team,u,s)
        seq[u].append(s); byscan[s].append(u)
    check(sorted(seq)==['%02d'%j for j in range(1,11)])
    for j in range(1,11,2):
        check(seq['%02d'%j]==seq['%02d'%(j+1)][::-1],team,j)
    check(set(byscan)=={int(r['scan']) for r in cov if int(r['scan']) in dev})
    ledger=rows('ledger.csv')
    for r in ledger:
        u=rid(r)
        if t!=4 and r.get('batch')!='4':
            check(r[['','sequence','scans','ordered_scans','','scans_in_order','order'][t]]==flatten(seq[u]),team,u)
    raw={}; rc=Counter(); batches=defaultdict(list); originals=Counter()
    for f in sorted(files):
        match=re.fullmatch(r'(?:readers/)?r?(\d\d)/(?:\w+/)?(?:spans\d?|batch\d|correction|corrected)\.tsv',f)
        if not match:
            continue
        u=match[1]; data=rows(f)
        check(len(data)>0,f)
        replaced=t==6 and f.replace('spans.tsv','corrected.tsv')!=f and f.replace('spans.tsv','corrected.tsv') in files
        if 'correct' not in f:
            batches[u].append(f)
        for n,r in enumerate(data,2):
            s=int(r['scan'])
            check(rid(r)==u and s in seq[u],team,u,f,n)
            if replaced:
                originals[u]+=1
            else:
                raw[f,n]=r
                rc[s,u]+=1
    check(set(batches)==set(seq)=={rid(l) for l in ledger})
    for u,b in batches.items():
        check(len(b)==3+int((t,u) in [(1,'05'),(1,'06'),(2,'07'),(2,'09'),(3,'05'),(3,'06'),(3,'09'),(3,'10')]),team,u,b)
        ls=[l for l in ledger if rid(l)==u]
        for ll in ls:
            report_fields={1:['batch1','batch2','batch3','supplement'],2:['report','notes'],3:['report'],4:['report'],5:['report'],6:['notes']}[t]
            for field in report_fields:
                for fn in ll[field].split():
                    check(get(fn).strip(),team,fn)
        if t in (3,4):
            check(sorted(l['records' if t==3 else 'spans'] for l in ls)==b,team,u,b)
        elif t in (2,5,6):
            check(sorted(ls[0]['records' if t==2 else 'raw'].split())==b,team,u,b)
        else:
            check(sorted(str(Path(q['spans'])) for q in rows('readings.csv') if rid(q)==u and int(q['scan'])==seq[u][0] and int(q['batch'])<=3)==sorted(f for f in b if 'supplement' not in f))
    exported=rows('spans.tsv')
    if t==5:
        for i,r in enumerate(rows('lead/spans.tsv'),2):
            raw['lead/spans.tsv',i]=r
    lookup={ident(r):n for n,r in enumerate(exported,2)}
    check(len(lookup)==len(exported),team,'duplicate local key')
    contexts={}; mapped={}; omitted=set(); changed=Counter()
    if t==1:
        for d in rows('changes.csv'):
            src=d['folder']+'/spans.tsv',int(d['raw_row'])
            if d['action']=='omit':
                omitted.add(src)
            else:
                check(raw[src]['panel']==d['original'])
                raw[src]['panel']=d['shared']
        check(len(omitted)==24)
    if t in (1,3):
        for src,r in raw.items():
            if src not in omitted:
                mapped[lookup[ident(r)]]=src
    else:
        f,source,source_row,outrow={
          2:('provenance.csv','path','source_row','output_row'),4:('origins.csv','source','source_row','merged_row'),
          5:('raw-map.tsv','source','raw_row','export_row'),6:('provenance.csv','source','source_row','export_row')}[t]
        if t==2:
            cc=rows('context-only.tsv')
            contexts={ident(r):n for n,r in enumerate(cc,2)}
        if t==4:
            omitted.add(('readers/06/spans.tsv',34))
        if t==6:
            omitted.update((d['path'],int(d['raw_row'])) for d in rows('context.csv'))
        provenance=rows(f)
        for d in provenance:
            src=d[source],int(d[source_row])
            if t==2 and d['table']!='spans.tsv':
                if d['table']=='context-only.tsv':
                    check(raw[src]['scan']==cc[int(d[outrow])-2]['scan'])
                else:
                    check(raw[src]['scan']=='94' and 'superseded' in d['table'])
                omitted.add(src)
            else:
                mapped[int(d[outrow])]=src
    check(set(mapped)==set(range(2,len(exported)+2)) and len(raw)==len(mapped)+len(omitted)
          and set(mapped.values())==set(raw)-omitted,team,len(raw),len(mapped),len(omitted))
    bypanel=defaultdict(list); ec=Counter(); gc=Counter(); lc=Counter(); zeros=Counter()
    if t==2:
        strips={(int(r['scan']),rid(r),r['line'],int(r['order'])):r for r in rows('gap-strips.csv')}
    if t==3:
        audit={ident(r):r for r in rows('gap-audit.tsv')}
    if t==4:
        audit={int(r['row']):r for r in rows('gap-context.csv')}
    for n,r in enumerate(exported,2):
        src=mapped[n]; old=raw[src]
        s,p,u,line,o=ident(r)
        check((s,p) in panels and (u in byscan[s] or (t==5 and u=='lead')),team,n)
        box=rect(r)
        check(0<=box[0]<box[2] and 0<=box[1]<box[3],team,n)
        check(not (s==155 and box[0]<100 or s==157 and box[0]<335 or s==186 and box[2]>2590 or s==191 and box[0]<150),s,n)
        diff=tuple(k for k in r if r[k]!=old[k])
        changed[diff]+=1
        check(all(k in {'line','gap_px','status','x0'} for k in diff),team,n,diff)
        if 'gap_px' in diff:
            check(t==2 and s==97 and not r['gap_px'])
        if 'x0' in diff:
            check(t==5 and s==169 and old['x0']=='-4' and r['x0']=='0')
        bypanel[s,p,u].append(box); ec[s,u]+=1
        if not r['gap_px']:
            continue
        gap=int(r['gap_px']); check(gap>=0)
        gc[u]+=1; zeros[u]+=int(gap==0)
        side='following' if t in (2,3) or (t==5 and u not in ('04','08')) else 'preceding'
        key=s,p,u,line,o+(1 if side=='following' else -1)
        near=lookup.get(key); other=contexts.get(key)
        state='same run' if near else ('context only' if other else 'no same-run neighbor')
        if r['status']=='gap-disputed':
            state='disputed'
        lc[state]+=1
        if t==2:
            check(strips[s,u,line,o]['gap_px']==r['gap_px'])
        if t==3:
            check(audit[ident(r)]['gap_px']==r['gap_px'])
        if t==4:
            check(int(audit[n]['preceding_row'])==near and audit[n]['gap_px']==r['gap_px'])
        links.append([team,n,s,p,u,line,o,gap,side,near or '',other or '',state,*src])
    for u,scans in sorted(seq.items()):
        readers.append([team,u,flatten(scans),len(batches[u]),sum(rc[s,u] for s in scans),originals[u],sum(ec[s,u] for s in scans),gc[u],zeros[u],' '.join(batches[u])])
        for pos,s in enumerate(scans,1):
            evidence='span'
            if not ec[s,u]:
                check(t==6 and re.search(r'^## '+str(s)+r'\b',get('readers/'+u+'/notes.md'),re.M),team,u,s)
                evidence='notes and context' if rc[s,u] else 'notes'
            assignments.append([team,u,pos,s,rc[s,u],ec[s,u],evidence])
    for c in cov:
        s=int(c['scan']); status=c['status']
        check((s not in dev)==status.startswith('excluded') and c.get('split',parts[s])==parts[s],team,s)
        statuses.append([s,parts[s],team,status])
        if s not in dev:
            continue
        a,b=sorted(byscan[s])
        pair=c.get('readers' if t==4 else 'reader_pair','').split() or [c['reader_a'].lstrip('r'),c['reader_b'].lstrip('r')]
        check(pair==[a,b],team,s,pair)
        if t in (2,3,5):
            check((ec[s,a],ec[s,b])==(int(c['spans_a']),int(c['spans_b'])),team,s)
        if t==1:
            check(ec[s,a]+ec[s,b]==int(c['spans']))
        if t==4:
            check(ec[s,a]+ec[s,b]==sum(int(c['batch'+str(j)]) for j in [1,2,3]))
        if t==6:
            check(c['spans_per_reader']==flatten([ec[s,a],ec[s,b]]))
        views.append([s,team,a,b,ec[s,a],ec[s,b],ec[s,'lead']])
        for sn,p in panels:
            if sn!=s: continue
            A,B=bypanel[s,p,a],bypanel[s,p,b]
            pair_panels.append([s,p,team,a,b,len(A),len(B),sum(hit(x,y) for x in A for y in B),
                sum(not hit(x,panels[s,p]) for x in A+B)])
    totals.append([team,len(cov),len(byscan),len(raw),len(omitted),len(exported),sum(gc.values()),sum(zeros.values()),lc['same run'],lc['context only'],lc['no same-run neighbor'],lc['disputed']])
    print(t,totals[-1],changed)
    if t==5:
        for record in rows('gaps.csv'):
            check(int(record['measured'])==gc[rid(record)])
    if t==6:
        print(Counter(d['gap_method'] for d in provenance if d['gap_state']!='unknown'))
        print('replaced originals',originals)
    print('duplicates within reader/view by box',sum(x-1 for x in Counter((r['scan'],r['reader'],*rect(r)) for r in exported).values()))
    print('duplicate boxes across readers by scan',sum(x-1 for x in Counter((r['scan'],*rect(r)) for r in exported).values()))

check(sorted(s[0] for s in statuses)==list(range(1,214)) and len(assignments)==370 and len(readers)==60)
save('status.csv','scan split release status',sorted(statuses))
save('assignments.csv','release reader position scan input_rows exported evidence',assignments)
save('readers.csv','release reader assigned_order batches input_rows replaced_original_rows exported filled zero original_batches',readers)
save('views.csv','scan release reader_a reader_b count_a count_b lead',sorted(views))
save('panels.csv','scan panel release reader_a reader_b count_a count_b intersecting_rectangle_pairs boxes_missing_panel',sorted(pair_panels))
save('gaps.csv','release export_row scan panel reader line order gap_px side neighbor_export_row neighbor_context_row linkage source raw_row',links)
save('totals.csv','release statuses assigned_views input_rows omitted exported filled zero same_run context_only no_same_run disputed',totals)
print('split groups',Counter(groups.values()),'hashed files including manifests',len(checked))
