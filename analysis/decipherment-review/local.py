"""Conservative screening of printed locus strings, not an ink transcription."""
import re,csv
from collections import defaultdict
from pathlib import Path
eds=('ZL3b','IT2a')
def compact(s):return re.sub(r'[.,]','',s)
def read(ed):
    lines=Path('../../handoff/sources/'+ed+'-n.txt').read_text().splitlines()
    panels={m[1] for l in lines if (m:=re.match(r'^<(f\w+)>.*\$I=P\b',l))}
    labels={}; prose={}
    for n,line in enumerate(lines,1):
        m=re.match(r'^<((f\w+)\.\d+),.(Lf|P0)>\s+(.*)',line)
        if not m or m[2] not in panels:continue
        loc,p,kind,s=m.groups()
        if kind=='Lf':
            label=re.sub('^(?:<![^>]+>)*','',s)
            labels[loc]=(n,s,label if re.fullmatch('[a-z]+(?:[.,][a-z]+)*',label) else '')
        else:
            body=re.sub(r'<%>|<\$>','',s)
            body=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',body)
            prose[loc]=(n,s,body)
    pool={l.split('.')[0] for l in labels}&{p.split('.')[0] for p in prose}
    print(ed,sorted(pool))
    return labels,{l:v for l,v in prose.items() if l.split('.')[0] in pool},pool
def find(query,body,join):
    if not query:return False
    patt='[.,]*'.join(compact(query)) if join else re.sub('[.,]','[.,]',query)
    return bool(re.search('(?:^|[.,])'+patt+'(?:[.,]|$)',body))
joint={};lines=[]
with open('local.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['edition','scope','loc','line','original_label','eligible','same_panel','other_panels','matching_lines'])
    for ed in eds:
        labels,prose,pool=read(ed)
        for join in (False,True):
            scope='internal_gaps_optional' if join else 'as_divided'
            summary=[0,0,0,0]
            uniq={}
            for loc,(n,s,q) in labels.items():
                p=loc.split('.')[0]
                accepted=bool(q and p in pool)
                hits={l for l,(_,_,body) in prose.items() if accepted and find(q,body,join)}
                own={l for l in hits if l.split('.')[0]==p}
                rivals={l.split('.')[0] for l in hits-own}
                if own and not rivals:uniq[loc]=(compact(q),own)
                w.writerow([ed,scope,loc,n,s,int(accepted),' '.join(sorted(own)),len(rivals),' '.join(sorted(hits))])
                for i,t in enumerate([p in pool,accepted,own,own and not rivals]): summary[i]+=int(bool(t))
                for l in sorted(own):lines.append([ed,scope,loc,l,*prose[l][:2]])
            print(ed,scope,summary,sorted(uniq))
            joint[ed,scope]=uniq
with open('local-hits.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['edition','scope','label','line_id','file_line','raw_line']);w.writerows(lines)
for scope in ['as_divided','internal_gaps_optional']:
    a,b=[joint[e,scope] for e in eds]
    for k in sorted(a.keys()&b.keys()):
        if a[k][0]==b[k][0] and a[k][1]&b[k][1]:print(scope,k,a[k][0],sorted(a[k][1]&b[k][1]))
