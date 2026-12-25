"""Existing detached inscription placements vs star-to-star intervals. No visual reread."""
from common import *
save('inputs','file sha256',[(p.relative_to(A.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in (Q,T,B,A/'parallel/inventory.cjs',*(CURRENT/f for f in ('locations.tsv','words.tsv','held.tsv','key.tsv')))])
band={'F%03d'%int(r['drawing']):r['band'] for r in table(B) if r['drawing']}
I={}; byRow={}
for row in table(T):
    if row['rule']!='excess' or row['sample']=='pilot':continue
    s=int(row['scan']); e='%s.%s-%s'%(s,row['start'],row['end']);I[e]=s
    for i in range(int(row['start']),int(row['end'])+1):
        assert (s,i) not in byRow
        byRow[s,i]=e
assert len(I)==256
nominal='199.10-12'
labels={};bySig=defaultdict(list); marks={};ids={}
for r in table(Q):
    if r['status'] not in ['clear','uncertain'] or r['open'] or r['tentative'] or not r['words']:continue
    f=r['id'];ws=list(map(int,r['words'].split())); ms=[m for w in ws for m in runs[w]]
    assert link(ms)==r['ink'] and j(m['code'] for m in ms)==r['codes'],f
    if len(ms)<4:continue
    labels[f]=r;marks[f]=ms;ids[f]=set(m['id'] for m in ms)
    bySig[tuple(m['code'] for m in ms)].append(f)
freq=Counter(); found=defaultdict(lambda:defaultdict(list)); hits=[]; anchors=[]
sizes=sorted(set(map(len,bySig)))
for (s,k),seg in segments.items():
    for i in range(len(seg)):
        for n in sizes:
            if i+n>len(seg):break
            ms=seg[i:i+n];key=tuple(m['code'] for m in ms)
            if key not in bySig or any(m['word'] not in runs for m in ms) or not all(adjacent(x,y) for x,y in zip(ms,ms[1:])): continue
            r=ms[0]['line'];e=byRow.get((s,r)) if all(m['line']==r for m in ms) else None
            inside=i>0 and seg[i-1]['word']==ms[0]['word']
            end=i+n<len(seg) and seg[i+n]['word']==ms[-1]['word']
            before='internal' if inside else words[ms[0]['word']]['before']
            after='internal' if end else words[ms[-1]['word']]['after']
            for f in bySig[key]:
                if not ids[f].isdisjoint(m['id'] for m in ms):continue
                detailed=sig(ms)==sig(marks[f])
                strict=detailed and not (inside or end) and cuts(ms)==cuts(marks[f])
                firm=strict and before in ['clear','start'] and after in ['clear','end']
                record=[f,s,r,k,e or '',int(strict),int(firm),int(detailed),before,after,*printable(ms)]
                if f in ['F042','F234'] and detailed:anchors.append(record)
                modes=['base']+['details']*detailed+['strict']*strict+['firm']*firm
                for mode in modes:
                    freq[mode,f]+=1
                    if e:found[mode,f][e].append((int(r),int(k),i,i+n,ms[0]['id'],ms[-1]['id']))
                if e:hits.append(record)
head='id scan line segment interval strict firm same_details before after ink parts aliases box'
save('hits',head,hits)
save('anchors',head,anchors)
save('labels','id scan folio band status ink parts aliases box strict firm details base strict_intervals details_intervals base_intervals',[(f,x['scan'],x['folio'],band.get(f,''),x['status'],*printable(marks[f]),*(freq[m,f] for m in ['strict','firm','details','base']),*(len(found[m,f]) for m in ['strict','details','base'])) for f,x in labels.items()])
print('labels',len(labels),'hits',len(hits),[x[:5] for x in hits if x[4]==nominal])
def disjoint(a,b):
    return a[:2]!=b[:2] or (a[3]<=b[2] and a[5]!=b[4]) or (b[3]<=a[2] and b[5]!=a[4])
allpairs=[]; summaries=[]; recovered=[]
for mode in ['strict','firm','details','base']:
    for status in ['clear','both']:
        # Count each source location once. Distinct slots with the same base string cannot form a pair.
        choices=[f for f,l in labels.items() if status=='both' or l['status']=='clear']
        for rare in [True,False]:
            eligible=[f for f in choices if not rare or freq[mode,f]<=10]
            stats=defaultdict(Counter)
            for x,y in combinations(eligible,2):
                u=labels[x];v=labels[y]
                if u['codes']==v['codes'] or not ids[x].isdisjoint(ids[y]):continue
                fx,fy=(found[mode,f] for f in (x,y))
                related='same' if u['scan']==v['scan'] else 'other'
                categories=[related]
                if related=='same' and u['folio']==v['folio']:categories.append('panel')
                if related=='same' and band.get(x) and band[x]==band.get(y):categories.append('tier')
                joints=[]
                for e in sorted(fx.keys()&fy.keys()):
                    valid=[(a,b) for a,b in product(fx[e],fy[e]) if disjoint(a,b)]
                    if valid:joints.append((e,valid))
                for cat in categories:
                    st=stats[cat];st['total']+=1;st['both']+=int(bool(fx and fy));st['joint']+=int(bool(joints));st['unique']+=int(len(joints)==1);st['target']+=any(e==nominal for e,L in joints)
                    # Hold the first set of entries fixed. Rotate the second within each face,
                    # counting shared intervals before the destination ink-overlap exclusion.
                    if fx and fy:
                        p=Counter(I[e] for e in fx);q=Counter(I[e] for e in fy)
                        counts=Counter(I.values())
                        st['expected']+=sum(p[s]*q[s]/counts[s] for s in p if s in q)
                        st['raw']+=len(fx.keys()&fy.keys());st['observed']+=len(joints)
                if status=='both' and not rare and related=='same' and fx and fy:
                    allpairs.append((mode,x,y,u['scan'],j(categories),freq[mode,x],freq[mode,y],len(fx),len(fy),len(joints),j(e for e,L in joints)))
                    for e,L in joints:
                        for a,b in L:recovered.append([mode,x,y,u['scan'],e,j(categories),a[4],a[5],b[4],b[5]])
            for cat in ['tier','panel','same','other']:
                t=stats[cat]
                summaries.append([mode,status,'scarce' if rare else 'all',cat,*(t[h] for h in 'total both joint unique target observed raw'.split()),round(t['expected'],4)])
save('pairs','mode first second scan co_placement count1 count2 intervals1 intervals2 joint_intervals list',allpairs)
save('together','mode first second scan interval co_placement start1 end1 start2 end2',recovered)
save('summary','mode placement frequency scope candidates both_available joint unique target intervals raw_intervals expected_raw_within_face',summaries)
lines=defaultdict(list)
for (s,k),seg in segments.items():
    for m in seg:
        if (s,m['line']) in byRow:lines[s,m['line']].append(m)
assert set(lines)==set(byRow)
widths=[]; endings=[]
for (s,l),ms in sorted(lines.items()):
    widths.append((s,l,len(set(m['id'] for m in ms))))
    # Terminal resemblance. In a split location each part keeps its own tag.
    def tail(q):
        return max([0]+[z for z in range(1,len(q)+1) if sig(ms[-z:])==sig(q[-z:]) and all(m['word'] in runs for m in ms[-z:])])
    end=tail(marks['F050'])
    lens=set()
    for i in range(len(ms)):
        if not all(m['word'] in runs for m in ms[i:i+4]):continue
        for n in range(1,5):
            if sig(ms[i:i+n])==sig(marks['F053'][-n:]):lens.add(n)
    endings.append([s,l,byRow[s,l],ms[-1]['id'],end,max(lens or {0})])
save('widths','scan row locations',widths)
save('ends','scan row interval final_ink exact_tail_F050 longest_match_to_end_of_F053_anywhere',endings)
