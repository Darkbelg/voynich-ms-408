"""D53 development-only stopping check. No access to the later comparison entries."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import groupby
import re,sys,io,csv
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from coverage import intervals,blocked,S,read,sha

def write(name,fields,rows):
    s=io.StringIO()
    w=csv.writer(s,delimiter='\t',lineterminator='\n')
    w.writerow(fields.split())
    w.writerows(rows)
    dest=D/name
    if dest.exists():assert dest.read_text()==s.getvalue()
    else:dest.write_text(s.getvalue())

def collect():
    for r in read(S/'frozen.tsv'):assert sha(S/r['path'])==r['sha256']
    exclude=blocked()
    queries=defaultdict(list)
    anchors=defaultdict(list)
    data={};counts=Counter()
    for e in intervals('fit'):
        leaf=int(re.match('[0-9]+',e['folio']).group())
        assert 103<=leaf<=108
        for line,row in enumerate(e['lines'],e['first']):
            if (e['scan'],line) in exclude:continue
            groups=[];ids=[]
            for w,g in groupby(row,key=lambda t:t[3]):
                items=list(g)
                t=tuple(m[1] for m in items)
                groups.append(t if None not in t else None)
                ids.append(items[0][0])
            for i,left in enumerate(groups):
                if not left or len(left)<2:continue
                counts[left]+=1
                for j in range(i+1,min(i+4,len(groups))):
                    right=groups[j]
                    if not right or len(right)<2:continue
                    site=(ids[i],ids[j])
                    data[site]=(leaf,e['folio'],line,i/(len(groups)-1),groups,i,j)
                    anchors[left,right[:2]].append(site)
                    if j==i+1 and len(left)>=3:
                        queries[left[:-1],right[:2],left[-1]].append(site)
    def links(k):
        return [(s,a) for s in queries[k] for a in anchors.get(k[:2],()) if data[s][0]!=data[a][0]]
    avail={k:v for k in queries if (v:=links(k))}
    cases=sorted((k for k in avail if k[-1]=='G75'),key=lambda k:min(avail[k]))
    assert len(cases)==36
    used=set()
    rows=[]
    for n,k in enumerate(cases,1):
        left,right,_=k
        orig=min(avail[k])[0]
        def rank(other):
            l=other[0]
            s=min(avail[other])[0]
            return (l!=left,l[-2:]!=left[-2:],abs(counts[l]-counts[left]),
                    abs(data[s][3]-data[orig][3]),s)
        pool=[q for q in avail if q[-1]!='G75' and len(q[0])==len(left)
              and q[1]==right and q not in used]
        ctrl=min(pool,key=rank) if pool else None
        if ctrl:used.add(ctrl)
        for key,role in [(k,'curl'),(ctrl,'other')]:
            if key is None:
                rows.append([n,role]+['']*8)
                continue
            for s,a in sorted(avail[key]):
                rows.append([n,role,*data[s][1:3],*s,*data[a][1:3],*a])
    write('earlier-sites.tsv','case role short_folio short_row short_first short_right other_folio other_row other_first other_right',rows)
    return data,cases,avail

def evaluate():
    data,cases,avail=collect()
    labels={};votes=defaultdict(list);across=defaultdict(set);rows=[]
    for n,key in enumerate(cases,1):
        mids=set();leaves=set()
        for _,a in avail[key]:
            leaf,_,_,_,groups,i,j=data[a]
            mid=tuple(groups[i+1:j])
            mids.add(mid);leaves.add(leaf)
            if mid and None not in mid:across[mid].add(n)
        if any(None in m for m in mids):outcome='unknown'
        elif len(mids)>1:outcome='conflict'
        elif () in mids:outcome='empty'
        else:
            outcome='single'
            mid=next(iter(mids))
            labels.setdefault(mid,len(labels)+1)
            votes[mid].append((n,key,leaves))
        rows.append([n,len(avail[key]),len(mids),int(() in mids),outcome,
                     labels[mid] if outcome=='single' else ''])
    write('earlier-outcomes.tsv','case pairings distinct_alternatives includes_empty outcome replacement_id',rows)
    passed=[m for m,w in votes.items() if len({k[0] for _,k,_ in w})>=2 and
            len({k[1] for _,k,_ in w})>=2 and len(set.union(*(ll for _,_,ll in w)))>=2]
    print('cases',Counter(r[4] for r in rows),'distinct single replacements',len(labels),
          'repeats',[[n for n,_,_ in w] for w in votes.values() if len(w)>1],
          'qualifying',len(passed),'even allowing conflicting alternatives',
          [sorted(a) for a in across.values() if len(a)>1])
if __name__=='__main__':evaluate()
