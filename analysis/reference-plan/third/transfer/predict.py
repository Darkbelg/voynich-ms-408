"""Reconstruct the projected abbreviation from each eligible label, then test panels."""
from pathlib import Path
import collections as co
import csv
import itertools as it
import sys
sys.dont_write_bytecode=True
wide="--wide" in sys.argv
D=Path(__file__).resolve().parent
A=D.parents[2]
T=A/'translation'
sys.path.insert(0,str(T))
import corpus as b
def save(name,rows):
    if wide:name='wide-'+name
    with open(D/(name+'.tsv'),'w') as f:
        writer=csv.DictWriter(f,delimiter='\t',fieldnames=rows[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
def join(s):return ' '.join(map(str,sorted(s)))
blocks={int(r['vessel']):r for r in b.rows(T/'paired_labels/mapping.tsv') if int(r['first'])}
if wide:
    for v,s,p,l,r in [(30,178,'f101r',10,19),(33,179,'f101v2',1,10),(34,180,'f101v1',1,10)]:
        blocks[v]=dict(scan=s,panel=p,first=l,last=r)
scans={r['panel']:int(r['scan']) for r in blocks.values()}
slots={'F%03d'%int(r['drawing']):r for r in b.rows(A/'recipe-parallels/formulas/slots.tsv') if r['drawing'] and (wide or int(r['canister']) in blocks)}
register={r['id']:r for r in b.rows(T/'labels/register.tsv') if r['id'] in slots and r['label_id'] and not (r['tentative'] or r['open'])}
band=lambda i:int(slots[i]['band'])
block=lambda i:int(slots[i]['canister'])
panel=lambda i:slots[i]['drawing_panel'] if wide else blocks[block(i)]['panel']
ban={int(w) for r in b.rows(T/'labels/queries.tsv') for w in r['words'].split()} | {int(r['run']) for r in b.rows(T/'vessels/inscriptions.tsv') if r['run']}
words={int(r['word']):r for r in b.rows(b.VIS/'words.tsv') if int(r['scan']) in scans.values()}
outside={int(r['ink']) for r in b.rows(A/'parallel/outside.csv')}
hold={int(r['ink']) for r in b.rows(b.VIS/'held.tsv')}
key={r['code'] for r in b.rows(b.VIS/'key.tsv')}
pages=b.pages()
labels=co.defaultdict(list)
for s in set(scans.values()):
    for line in pages[s]:
        for m in line:
            if m.word in ban:
                labels[m.word].append(m)
complete={}
for i,x in register.items():
    mm=[m for w in x['words'].split() for m in labels[int(w)]]
    assert all(m.certain and m.ink not in outside|hold and m.base in key for m in mm)
    assert ' '.join(map(str,(m.ink for m in mm)))==x['ink']
    assert ' '.join(b.seq(mm,False))==x['codes']
    complete[i]=mm
base={i:b.seq(ms,False) for i,ms in complete.items()}
cuts={}
for i,seq in base.items():
    if register[i]['status']!='clear':continue
    for n in range(3,len(seq)):
        if any(s[:n]==seq[:n] for j,s in base.items() if i!=j and band(i)==band(j)):continue
        if 'G75' not in seq[n-1:n+1]:cuts[i]=n
        break
if not wide:assert cuts=={r['id']:int(r['preserved']) for r in b.rows(D.parent/'order/queries.tsv') if r['mode']=='curl3'}
all_runs=[]
for v,x in blocks.items():
    for line in pages[int(x['scan'])]:
        if line[0].kind!='line' or not int(x['first'])<=line[0].line<=int(x['last']): continue
        for seq in b.units([line]):
            if not all(m.certain and m.word not in ban for m in seq):continue
            w=words[seq[0].word]
            assert seq[0].before and seq[-1].after and len(set(m.word for m in seq))==1
            if len(seq) in (4,5):
                assert all(m.ink not in outside|hold and m.base in key for m in seq)
            firm='possible' not in (w['before'],w['after'])
            all_runs.append((v,x['panel'],seq[0].line,firm,seq))
save('labels',[dict(id=i,scan=register[i]['scan'],panel=panel(i),block=block(i),band=band(i),ink=b.addr(complete[i]),box=b.boxes(complete[i]),retained=cuts[i],total=len(complete[i]),kept_variants=join([f'{m.ink}:{m.strict}' for m in complete[i][:cuts[i]] if m.strict!=m.base])) for i in cuts])
save('panels',[dict(panel=p,scan=scans[p],rows=len(set(line for _,q,line,_,_ in all_runs if q==p)),eligible_runs=sum(q==p for _,q,*_ in all_runs),labels=join(i for i in cuts if panel(i)==p)) for p in scans])
summary=[]; records=[]; table=[]
for detail in ('pooled','strict'):
    strict=detail=='strict'
    forms={i:b.seq(complete[i][:n],strict)+('G75',) for i,n in cuts.items()}
    keys=co.defaultdict(list)
    for i,f in forms.items():keys[f].append(i)
    for test in ('index','firm'):
        matches=co.defaultdict(list)
        for v,p,line,firm,mm in all_runs:
            if test=='firm' and not firm:continue
            for i in keys.get(b.seq(mm,strict),()):
                matches[i].append((p,line,v))
                if test=='index':
                    table.append(dict(detail=detail,label=i,home=panel(i),target=p,block=v,line=line,ink=b.addr(mm),box=b.boxes(mm),firm=int(firm)))
        for scope in ('all','other','outside102'):
            panels=[p for p in scans if scope=='all' or (p!='f102v2' if scope=='other' else not p.startswith('f102'))]
            sets={i:{(p,l) for p,l,_ in matches[i] if p in panels} for i in cuts if panel(i) in panels}
            for selection in ('three','flexible'):
                candidates=[i for i in sets if selection=='flexible' or cuts[i]==3]
                positive=[]; unique=set()
                for i,j in it.combinations(candidates,2):
                    p=panel(i)
                    if p!=panel(j) or base[i][:cuts[i]]==base[j][:cuts[j]]:continue
                    if set(register[i]['ink'].split()) & set(register[j]['ink'].split()):continue
                    # Repeated keys on one page count once for locating that page.
                    identity=(p,tuple(sorted((forms[i],forms[j]))))
                    same=sets[i]&sets[j]
                    together={q for q,_ in sets[i]} & {q for q,_ in sets[j]}
                    line={q for q,_ in same}
                    peer={q for q in panels if q!=p and scans[q]==scans[p]}
                    row=dict(detail=detail,boundary=test,scope=scope,selection=selection,source=p,i=i,j=j,fi=len(sets[i]),fj=len(sets[j]),adjacent=int(abs(block(i)-block(j))==1),both=int(bool(sets[i] and sets[j])),targets=join(together),lines=join(f'{q}.{l}' for q,l in same),own=int(p in together),own_line=int(p in line),wrong=len(together-{p}),wrong_line=len(line-{p}),peer=len(peer),peer_both=len(together&peer),peer_line=len(line&peer),distinct=int(identity not in unique))
                    records.append(row)
                    unique.add(identity)
                    positive.append(row)
                for subset in (('all','distinct') if wide else ('all','adjacent','distinct')):
                    pp=[r for r in positive if subset=='all' or r[subset]]
                    total=lambda key:sum(r[key] for r in pp)
                    sr=dict(detail=detail,boundary=test,scope=scope,selection=selection,subset=subset,targets=len(panels),labels=len(candidates),match=sum(bool(sets[i]) for i in candidates),local=sum(any(q==panel(i) for q,_ in sets[i]) for i in candidates),sources=len(set(r['source'] for r in pp)),pairs=len(pp),available=total('both'),together=sum(bool(r['targets']) for r in pp),oneline=sum(bool(r['lines']) for r in pp),own=total('own'),own_line=total('own_line'),wrong_tests=len(pp)*(len(panels)-1),wrong=total('wrong'),wrong_line=total('wrong_line'),same_scan=total('peer'),peer=total('peer_both'),peer_line=total('peer_line'))
                    summary.append(sr)
save('summary',summary)
save('pairs',records)
save('hits',table)
