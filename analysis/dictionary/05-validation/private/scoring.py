"""Join only after every masked decision is saved and sealed."""
from blind import *
def decisions():
    answers={}
    for i in range(10):
        j='j'+str(i)
        ids=(here/'blind'/j/'ids.txt').read_text().splitlines()
        seen=set()
        for row in (here/'judgments'/(j+'.tsv')).read_text().splitlines():
            code,vote,note=row.split('\t')
            assert code in ids and vote in ('M','F','U') and code not in seen and len(note)>12,(j,row)
            seen.add(code)
            answers[j,code]=(vote,note)
        assert set(ids)==seen,(j,set(ids)-seen)
    return answers
def save(p,rows):
    with (here/p).open('x',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0])
        w.writeheader();w.writerows(rows)
def outcome(a,b):
    if a==b=='M':return 'supported'
    if a==b=='F':return 'failed'
    return 'unresolved'
def paired(a,b):
    if a in ('unresolved','no-return') or b in ('unresolved','no-return'):return 'indeterminate'
    if a==b:return 'tie'
    return 'win' if a=='supported' else 'loss'
def aggregate(data,keys):
    stats=defaultdict(Counter)
    for row in data:
        k=tuple(row[f] for f in keys)
        c=stats[k]
        c['n']+=1
        c[row['result']]+=1
        c['disagreements']+=row['vote1']!=row['vote2']
        if row.get('vs_decoy'):c[row['vs_decoy']]+=1
    return [dict(zip(keys,k),**{f:c[f] for f in ['n','supported','failed','unresolved','no-return','disagreements','win','loss','tie','indeterminate']}) for k,c in sorted(stats.items())]

def main():
    answers=decisions()
    mask=records(here/'key.jsonl')
    predictions={r['query_id']:r for r in records(here/'predictions04.jsonl')}
    chosen={r['id']:r for r in rows(here/'selection.csv')}
    assert len(answers)==2*len(mask)==648
    assert len(predictions)==64 and set(predictions)==set(chosen)
    assert all(r['status']=='ranked' and len(r['hits'])==5 and r['query_angle']==0 for r in predictions.values())
    paths={a['parent_id']:a for a in records(D/'02-components/development/regions.jsonl')}
    inventory={a['id']:a for a in rows(D/'01-orientation/development/regions.csv')}
    notes=[]; pairs=defaultdict(dict)
    for a in mask:
        q,code,role=a['query'],a['code'],a['role']
        j,k=a['judges']
        v1,n1=answers[j,code]
        v2,n2=answers[k,code]
        l,r=a['left'],a['right']
        sc=l['scan']
        t=r['scan']
        rep=role=='repeat'
        if rep:
            stratum='consistency'
            rule='repeat'
            panel=next(p['panel'] for p in rows(here/'repeats.csv') if int(p['scan'])==sc and p['repeat']==q[:2])
            rightview=''
        else:
            c=chosen[q]
            stratum='quarantine' if c['quarantine'] else c['stratum']
            rule=c['rule']
            panel=c['panel']
            assert r['image_id']==src[t]['image_id']
            assert groups[sc]!=groups[t]
            rightview='../02-components/'+paths[r['parent']]['view']
            assert (team/rightview).is_file()
            if role in ('first','second','third','half'):
                pos={'first':0,'half':0,'second':1,'third':2}[role]
                assert r['id']==predictions[q]['hits'][pos]['id']
            if role=='decoy':
                assert r['scale']==predictions[q]['hits'][0]['scale']
                assert groups[t] not in {groups[h['scan']] for h in predictions[q]['hits'][:3]}
        outcome_row=dict(query=q,stratum=stratum,rule=rule,group=groups[sc],scan=sc,image_id=src[sc]['image_id'],panel=panel,
            box=l['box'],ccw=l.get('rotate',regs.get(q,{}).get('ccw')),query_rect=l.get('rect',''),query_scale='repeat' if rep else 'area',
            role=role,code=code,target=r.get('id',q[:2]),target_scale=r.get('scale','repeat'),target_scan=t,target_image=src[t]['image_id'],
            target_panel=inventory[r['parent']]['panel'] if not rep else next(p['panel'] for p in rows(here/'repeats.csv') if int(p['scan'])==t and p['repeat']==q[:2]),
            parent=r.get('parent',''),core=r['box'],target_view=rightview,rect=r.get('rect',''),target_ccw=r.get('angle',r.get('rotate')),
            extra_turn=a['turn'],score=r.get('score','') if role in ('first','second','third') else '',
            judge1=j,vote1=v1,reason1=n1,judge2=k,vote2=v2,reason2=n2,result=outcome(v1,v2),vs_decoy='')
        assert role not in pairs[q]
        pairs[q][role]=outcome_row
    for q in list(chosen)+sorted(set(pairs)-set(chosen)):
        d=pairs[q]
        if q in chosen:
            assert len(d)==5
            d['first']['vs_decoy']=paired(d['first']['result'],d['decoy']['result'])
        notes.extend(d[r] for r in ['first','decoy','half','second','third','repeat'] if r in d)
    save('scores.csv',notes)
    for name,keys in [('strata',['stratum','rule','role']),('groups',['stratum','rule','group','role']),('scales',['stratum','rule','role','target_scale'])]:
        save(name+'.csv',aggregate(notes,keys))
    save('unsupported.csv',[dict(query=q,stratum=('quarantine' if v['quarantine'] else v['stratum']),group=v['group'],rule=v['rule'],scale=s,status='abstain',reason='No external span generator in locked v1') for q,v in chosen.items() for s in ('cell','site','1','2','3')])
    def location(n,b):
        r=src[n]
        return f"[Scan {n}](../../../../{r['file']}) [Yale {r['image_id']}]({r['yale_original_url']}) {b}"
    with (here/'cases.md').open('x') as out:
        print('# Paired decisions\n\nUse the top displays in each comparison. Blue outlines below locate the original neighbourhood and may cover only the core. A displayed angle is independent of reading order. Half turns are extra rotations of a candidate patch. M denotes support, F a contradiction, U uncertain. See [exact rectangles, transforms and votes](scores.csv), [raw retrieval](predictions04.jsonl) and [mapping](README.md).\n',file=out)
        for q,d in pairs.items():
            first=next(iter(d.values()))
            print(f"## {q}\n\n{first['stratum']} · {first['rule']} · {first['group']} · {first['panel']} · {location(first['scan'],first['box'])}\n",file=out)
            for role in ['first','decoy','half','second','third','repeat']:
                if role not in d:continue
                a=d[role];code=a['code']
                print(f"### {role} · {a['result']} · {code}\n\n[Comparison](cards/{code}.jpg) · [A](cards/{code}A.png) · [B](cards/{code}B.png) · {a['target']} · {location(a['target_scan'],a['core'])}\n",file=out)
                for i in ['1','2']:
                    print(f"* {a['judge'+i]} ({a['vote'+i]}) {a['reason'+i]}",file=out)
                print(file=out)
    print(Counter((a['role'],a['result']) for a in notes))
    print(Counter(a['vs_decoy'] for a in notes if a['role']=='first'))
    print('Tied leaders',sum(r['hits'][0]['score']==r['hits'][1]['score'] for r in predictions.values()))
if __name__=='__main__':main()
