"""Look for terminal macron contrasts within each ReF witness. Offline."""
from pathlib import Path
import csv, re, hashlib, tarfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

OUT=Path(__file__).resolve().parent
GER=OUT.parents[2]/'germanic'
CORE=GER/'ref'
ALPS=GER/'alps/ref'
ARCHIVE=CORE/'originals/ReF-v1.0.2.tar.gz'
MACRON='\u0304'

def table(p):
    with p.open() as f:
        yield from csv.DictReader(f,delimiter='\t')

def save(name,fields,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(sorted(rows))

def compare(rows):
    # All lengths in Unicode scalar values. No normalization or punctuation removal.
    pairs=defaultdict(list)
    singles=defaultdict(list)
    used=Counter()
    for row,words in rows:
        for i,k in enumerate(words):
            if k.endswith(MACRON):
                singles[k].append((row,i))
        for i,(l,r) in enumerate(zip(words,words[1:])):
            if l.endswith(MACRON) and r.endswith(MACRON) and len(l)>=3 and len(r)>=3:
                pairs[l,r].append((row,i))
                used[row,i]+=1
                used[row,i+1]+=1
    matches=[]
    for (l,r),both in pairs.items():
        joint=l[:-1]+r
        for split in both:
            for single in singles.get(joint,[]):
                matches.append((l,r,joint,split,single))
    return (sum(map(len,pairs.values())),len(pairs),sum(n>1 for n in used.values()),
            len({(l,r) for l,r,*_ in matches}),len(matches)),matches

selection={}
derived=[]
targets=[]
for folder in (CORE,ALPS):
    for w in table(folder/'witnesses.tsv'):
        sig=w['sig']
        assert sig not in selection
        selection[sig]='core' if folder==CORE else 'regional'
        f=folder/'data'/('ref_'+sig+'_diplomatic.txt')
        counts,matches=compare((n,line.split()) for n,line in enumerate(f.read_text().split('\n'),1))
        derived.append([sig,selection[sig],*counts])
        for l,r,j,(s,i),(t,k) in matches:
            targets.append([sig,l,r,j,s,i+1,t,k+1])
save('selected.tsv','witness sample pairs distinct_pairs shared_middle matches_distinct matches_all',derived)
save('selected_matches.tsv','witness first second joined split_row split_position single_row single_position',targets)
print(targets,flush=True)
files={r['archive_member']:r for r in table(ALPS/'census.tsv')}
assert len(files)==190
assert hashlib.sha256(ARCHIVE.read_bytes()).hexdigest()==next(r['sha256'] for r in table(CORE/'sources.tsv') if r['path'].endswith('.tar.gz'))
census=[]
hits=[]
details=[]
contexts=[]
probes={'F001':{1805:[8956],2698:[13008,13009]}, 'F007':{707:[6133,6134],709:[6148,6149],711:[6166,6167]}}
def layout(raw):
    lay=ET.fromstring(raw[raw.index(b'<layoutinfo>'):raw.index(b'</layoutinfo>')+len(b'</layoutinfo>')])
    refs={}
    for e in lay:
        if e.tag=='page':
            page=e.get('no','')+e.get('side','')
            column=''
        elif e.tag=='column':
            column=e.get('name','')
        elif e.tag=='line':
            refs[len(refs)+1]=(page+column,e.get('name',''),e.get('id'),e.get('range'))
    return refs

def annotation(t):
    a=t.findall('tok_anno')
    def attr(key):
        return ' '.join(x.get(key,'?') for x in a)
    def sub(key):
        return ' '.join(x.find(key).get('tag','?') if x.find(key) is not None else '?' for x in a)
    return [t.get('id'),' '.join(x.get('utf') for x in t.findall('tok_dipl')),attr('utf'),attr('ascii'),sub('lemma'),sub('pos')]

with tarfile.open(ARCHIVE,'r|gz') as archive:
    for m in archive:
        if m.name not in files:continue
        meta=files[m.name]
        sig=meta['sig']
        data=archive.extractfile(m).read()
        refs=layout(data)
        # Reduce memory by parsing only diplomatic elements before checking the full XML of hits.
        raw_dips=re.findall(rb'<tok_dipl\s[^>]*>',data)
        assert len(raw_dips)==data.count(b'<tok_dipl ')
        dips=ET.fromstring(b'<all>'+b''.join(tag if tag.endswith(b'/>') else tag[:-1]+b'/>' for tag in raw_dips)+b'</all>')
        did=[d.get('id') for d in dips]
        offsets={v:i for i,v in enumerate(did)}
        assert len(did)==len(offsets)
        words=[d.get('utf') or '' for d in dips]
        rows={}
        start={}
        for i,(_,_,_,span) in refs.items():
            first,_,last=span.partition('..')
            start[i]=offsets[first]
            rows[i]=words[start[i]:offsets[last or first]+1]
        assert sum(map(len,rows.values()))==len(did)
        counts,found=compare(rows.items())
        census.append([sig,selection.get(sig,'other'),meta['medium'],meta['time'],len(did),*counts])
        if found or sig in probes:
            root=ET.fromstring(data)
            tokens=root.findall('token')
            dipl={d.get('id'):t for t in tokens for d in t.findall('tok_dipl')}
            assert list(dipl)==did
            if sig in ('F252','F001','F007','F081','F163'):
                limits={'F252':[(2054,2058),(2135,2139)],'F001':[(1799,1806),(2694,2699)],
                        'F007':[(704,713)],'F081':[(2266,2268)],'F163':[(696,698)]}
                for low,high in limits[sig]:
                    for row in range(low,high+1):
                        z=start[row]
                        contexts.append([sig,row,*refs[row][:3],did[z],did[z+len(rows[row])-1],' '.join(rows[row])])
            for row,ids in probes.get(sig,{}).items():
                toks={t.get('id'):t for t in tokens}
                for n in ids:
                    t=toks['t'+str(n)]
                    assert all(start[row]<=offsets[d.get('id')]<start[row]+len(rows[row]) for d in t.findall('tok_dipl'))
                    details.append([sig,row,*refs[row][:3],*annotation(t)])
            for l,r,j,(s,i),(t,k) in found:
                idx=[did[start[s]+i],did[start[s]+i+1],did[start[t]+k]]
                hits.append([sig,l,r,j,s,t,*idx])
                for n,q in zip(idx,[s,s,t]):
                    details.append([sig,q,*refs[q][:3],*annotation(dipl[n])])
        if len(census)%40==0:print(len(census),len(hits),flush=True)
assert len(census)==190
save('contexts.tsv','witness layout_row page_or_leaf line layout_id first_id last_id diplomatic',contexts)
save('raw.tsv','witness sample medium period diplomatic_tokens pairs distinct_pairs shared_middle matches_distinct matches_all',census)
save('raw_matches.tsv','witness first second joined split_row single_row first_id second_id joined_id',hits)
save('readings.tsv','witness layout_row leaf line layout_id token diplomatic editorial expanded lemma part_of_speech',set(tuple(t) for t in details))
for sample in ('core','regional','other','all'):
    sub=[r for r in census if sample in (r[1],'all')]
    print(sample,len(sub),[sum(c) for c in zip(*(r[-5:] for r in sub))])
print('Exact site combinations',len(hits))
