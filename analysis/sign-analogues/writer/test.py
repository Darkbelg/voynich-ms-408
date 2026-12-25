"""Run from the root with python3 -B analysis/sign-analogues/writer/test.py."""
import sys, csv, tarfile, xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'handmer'))
from book import collect,table

def save(name,header,rows):
    with (d/(name+'.tsv')).open('w',newline='') as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow(header.split())
        wr.writerows(rows)

def german():
    f=a/'germanic/ref/originals/ReF-v1.0.2.tar.gz'
    with tarfile.open(f) as tar:
        xml=ET.fromstring(tar.extractfile('./ReF-v1.0.2/ref-mlu/F120.xml').read())
    ends={l.get('range').split('..')[-1] for l in xml.findall('layoutinfo/line')}
    cases=[]
    for t in xml.findall('token'):
        ds,es=t.findall('tok_dipl'),t.findall('tok_anno')
        if len(ds)!=1 or len(es)!=1: continue
        x,y=ds[0].get('utf'),es[0].get('ascii')
        if (x in ('vn̄','vnd') and y=='vnd') or (x in ('mā','man') and y=='man') or (x in ('ougen','ougn̄','ougē') and y=='ougen'):
            cases.append((t.get('id'),ds[0].get('id'),x,y,int(ds[0].get('id') in ends)))
    save('german','token diplomatic_id recorded editorial line_end',cases)
    print(Counter((z[2],z[-1]) for z in cases))

def data(words,runs,segments):
    idx={}; allrows=defaultdict(list)
    for r in table(a/'sentences/intervals.tsv'):
        if r['rule']!='excess' or r['scan']=='186':continue
        for line in range(int(r['start']),int(r['end'])+1):
            key=(int(r['scan']),line)
            assert key not in idx
            idx[key]=(r['sample'],key[0],int(r['start']))
    for ms in segments.values():
        for m in ms:
            key=m['scan'],m['line']
            if key in idx: allrows[key].append(m)
    assert set(idx)==set(allrows)
    rows=[]
    for key in sorted(idx):
        group=idx[key]
        ms=sorted(allrows[key],key=lambda m:sum(m['box'][::2]))
        ws=list(dict.fromkeys(m['word'] for m in ms))
        for i,w in enumerate(ws):
            z=words[w]
            if w not in runs: continue
            marks=runs[w]
            assert all((m['scan'],m['line'])==key for m in marks)
            def tok(m):
                if m['code']=='G13':return 'G13.'+str(m['slants'])+(m.get('returnVariant') or '')
                return m['variant'] or m['code']
            q=tuple(map(tok,marks))
            assert w not in {k[1] for k in rows[-20:]}
            firm=z['before'] in ('clear','start') and z['after'] in ('clear','end')
            rows.append((group,w,key[1],int(i==0),int(i==len(ws)-1),int(firm),q,z['ink'],z['box']))
    save('locations','sample scan entry word line left right firm forms ink box',([*g,w,l,b,e,f,' '.join(q),ink,box] for g,w,l,b,e,f,q,ink,box in rows))
    print(len(set(idx.values())), 'intervals',len(rows),'groups')
    return rows

C='G75'
B='G64'
example=('G1','G87','G3','G296','G296')
def read(g):return ' '.join(g)
def first(c):
    return min(c,key=lambda x:(-c[x],x),default='-')
def process(rows):
    results=[]; edits=[]; positions=[]; cross=[]; prediction=[]; around=[]
    for mode in ('exact','inner','firm','pooled','no_start'):
        blocks=defaultdict(dict)
        pos={}
        for g,w,l,b,e,f,q,ink,box in rows:
            if mode=='inner' and (b or e) or mode=='firm' and not f or mode=='no_start' and b:continue
            if mode=='pooled': q=tuple(x.rstrip('abum') if not x.startswith('G13.') else 'G'+x.split('G',2)[1] for x in q)
            blocks[g][w]=q
            pos[w]=(g,l,b,e,f,q)
        seeds=defaultdict(Counter)
        for g,items in blocks.items():
            if g[0]!='fit':continue
            for w,q in items.items():
                if len(q)>=4 and q[-1]==C:
                    for k in (q[:-2],()):seeds[k][q[-2]]+=1
        counts=defaultdict(Counter)
        def record(sample,kind,base,i,j):
            label='five' if base==example else 'rest'
            for subset in ('all',label):
                counts[sample,kind,subset]['long_first' if i<j else 'short_first']+=1
            g=pos[i][0]
            if mode=='exact':
                edits.append([*g,kind,read(base),int(i<j),pos[i][1],pos[j][1],i,j,read(pos[i][-1]),read(pos[j][-1])])
        compare=defaultdict(list)
        for g,items in blocks.items():
            sample,scan,entry=g
            shorts={}; longs=defaultdict(list); other=defaultdict(list)
            for w,q in items.items():
                if q[-1]==C:
                    if len(q)>=3:shorts.setdefault(q[:-1],w)
                    if len(q)>=4:longs[q[:-2]].append((w,q[-2]))
                else:
                    for k in range(2,len(q)-1):other[q[:k]].append(w)
            for base,j in shorts.items():
                if base in other: record(sample,'replace',base,other[base][0],j)
                seen=set()
                for i,x in longs[base]:
                    if not seen:record(sample,'retain_any',base,i,j)
                    kind='lobes' if x==B else 'alternative'
                    if kind not in seen:record(sample,kind,base,i,j)
                    seen.add(kind)
                if longs[base]:
                    i,x=longs[base][0]
                    prediction.append([mode,*g,read(base),i,j,x,first(seeds[()]),first(seeds[base]),int(i<j)])
                if mode=='exact':
                    z=items[j]
                    around.append([*g,read(base),j,len([q for q in items.values() if q==z])-1,len([q for q in items.values() if q==base+(B,C)]),sum(1 for g2,items2 in blocks.items() if g2[1]==scan and g2!=g and base+(B,C) in items2.values()),sum(1 for g2 in blocks if g2[1]==scan and g!=g2)])
            for w,q in items.items():
                if q[-1]!=C:continue
                if len(q)>=3:compare[scan,q[:-1]].append((w,0))
                if len(q)>=4 and q[-2]==B:compare[scan,q[:-2]].append((w,1))
        for (sample,kind,which),v in sorted(counts.items()):
            v1,v2=v['long_first'],v['short_first']
            results.append([mode,sample,kind,which,v1,v2,v1+v2])
        for (scan,base),obs in compare.items():
            if len(set(t for _,t in obs))<2:continue
            sample=pos[obs[0][0]][0][0]
            ct=Counter((k,pos[w][3]) for w,k in obs)
            positions.append([mode,sample,scan,read(base),ct[1,0],ct[1,1],ct[0,0],ct[0,1]])
            if mode not in ('exact','inner'):continue
            for n,(w1,l1) in enumerate(obs):
                for w2,l2 in obs[n+1:]:
                    gap=pos[w2][1]-pos[w1][1]
                    if gap>6:break
                    g1,g2=pos[w1][0],pos[w2][0]
                    cross.append([mode,sample,scan,read(base),w1,w2,gap,int(g1==g2),l1,l2])
    save('order','mode sample mechanism opening long_first short_first total',results)
    save('pairs','sample scan entry mechanism opening long_first long_row short_row long_word short_word long_reading short_reading',edits)
    save('edge','mode sample scan opening long_inside long_end short_inside short_end',positions)
    save('distances','mode sample scan opening first second lines same_entry long_first long_second',cross)
    save('predict','mode sample scan entry opening long_word short_word observed fit_overall fit_opening long_first',prediction)
    save('repeats','sample scan entry opening short_word more_short more_long other_entries_long other_entries',around)
    for sample in ['fit','check','pilot']:
        print(sample,[(r[2],r[4:6]) for r in results if r[0]=='exact' and r[1]==sample and r[3]=='all'])
        v=[r for r in prediction if r[0]=='exact' and r[1]==sample]
        print('predictions',Counter(r[7] for r in v),len(v),sum(r[7]==r[9] for r in v))

if __name__=='__main__':
    german()
    process(data(*collect()))
