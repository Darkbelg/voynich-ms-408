"""Check the full edition against the frozen input and write the offline comparison."""
from context import raw,read,ROOT,Counter,Path,csv,subprocess,collections
import json
from review import assess
import itertools

def replay(before,filename):
    edits={d['ink']:d for d in read('../../parallel/'+filename)}
    aliases={d['also'] for d in edits.values() if d['also']}
    assert not aliases.intersection(edits)
    groups={d['group']:(d['code'],d['symbol']) for d in read('../../parallel/groups.tsv')}
    expected=[]
    seen=set()
    for m in before:
        id=m[2]
        if id in aliases: continue
        if id not in edits:
            expected.append(m)
            continue
        assert id not in seen
        seen.add(id)
        for label,weak,l,t,r,b in json.loads(edits[id]['parts']):
            group,token=groups[label]
            expected.append(m[:3]+[group,'',token,str(int(weak)),*map(str,[l,t,r,b]),'0'])
    assert seen==set(edits)
    return expected

def compare():
    emitted=subprocess.check_output(['node','../../grounding/display.cjs',*map(str,range(1,214))],text=True)
    live=list(csv.reader(emitted.splitlines(),delimiter='\t'))
    first=list(csv.reader(open('recheck/design/book.tsv'),delimiter='\t'))
    assert replay(raw,'cups.tsv')==first
    expected=replay(first,'guided-cups.tsv')
    assert expected==list(csv.reader(open('../../cup-audit/design/current.tsv'),delimiter='\t'))
    expected=replay(expected,'audit-cups.tsv')
    assert len(live)==len(expected)
    for old,new in zip(expected,live):
        assert old==new,(old,new)
    print(len(live),'entries. Only the declared transformations differ.')
    return live

def main():
    subprocess.run(['sha256sum','-c','--quiet','design/selection.sha256','design/eyes.sha256'],check=True)
    checks=assess()
    assert len(checks)==637 and len({d['ink'] for d in checks})==637
    decisions={r['ink']:r for r in read('results/decisions.tsv')}
    assert set(decisions)=={d['ink'] for d in checks if d['status'] in ('count','link')}
    src={r['order']:r for r in read('sources.tsv')}
    assert len(src)==73 and all((ROOT/'..'/s['file']).exists() for s in src.values())
    guided={d['ink']:d for d in read('recheck/results/paired.tsv')}
    verdict={d['ink']:d for d in read('recheck/results/verdicts.tsv')}
    assert len(guided)==len(verdict)==192
    assert {d['ink'] for d in checks if decisions.get(d['ink'],{}).get('action',d['status'])=='open'}=={i for i,d in guided.items() if d['kind']=='recheck'}
    guided_edits=list(read('../../parallel/guided-cups.tsv'))
    alias={d['also']:d['ink'] for d in guided_edits if d['also']}
    key={d['code']:d['symbol'] for d in read('../../parallel/groups.tsv')}
    checks.extend(d for d in guided.values() if d['kind']=='comparison')
    for s in read('recheck/design/sources.tsv'):
        if s['order'] in {d['scan'] for d in checks}:
            src[s['order']]=dict(s,file=s['file'].removeprefix('../../'))
    assert len(checks)==681 and all((ROOT/'..'/s['file']).exists() for s in src.values())
    live=compare()
    layout=json.loads(Path('../../parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
    lines={(s,str(w)):i for s,p in layout.items() for i,words in p['rows'].items() for w in words}
    index=collections.defaultdict(list)
    part=Counter()
    marks=[]
    for j,m in enumerate(live):
        ink=m[2]
        index[ink].append(j)
        part[ink]+=1
        marks.append([ink,part[ink],m[3]+('?' if m[6]=='1' else ''),m[5],*map(int,m[7:11])])
    cupCases=[]
    for r in checks:
        ink=r['ink']
        ids=list(dict.fromkeys(r['ids'].split()))
        included=list(dict.fromkeys(alias.get(id,id) for id in ids))
        indices=[j for id in included for j in index[id]]
        assert indices==list(range(min(indices),max(indices)+1))
        d=decisions.get(ink,{})
        reviewed=guided.get(ink)
        follow=None
        if reviewed:
            v=verdict[ink]
            status={'supported':'agree'}.get(v['action'],v['action'])
            follow=dict(no=int(v['no']),kind=v['kind'],previous=reviewed['original'],
                observations=[[reviewed[k+'_'+f] for f in ('reading','confidence','alternative','observation')] for k in 'ab'])
            x,y,w,h=[int(reviewed[k]) for k in ('x','y','w','h')]
            panel=int(reviewed['group'])
            tile=int(reviewed['tile'])
            old=' '.join(key[c] for c in v['previous'].split('+'))
            if status=='revised':
                for id in included:
                    if id not in ids:
                        other=next(a for a in guided_edits if a['ink']==id)
                        name=next(g['symbol'] for g in read('../../parallel/groups.tsv') if g['group']==other['prior'].split('|')[0])
                        old=name+' '+old if int(id)<int(ids[0]) else old+' '+name
            current='+'.join(live[j][3] for j in indices if included and live[j][2] in ids)
            assert current==v['current'] or (v['current']=='NONE' and not current) or (v['current']=='G57' and not current and marks[indices[0]][2]=='G57'),(ink,current,v)
        else:
            status=d.get('action',r['status'])
            pat=''.join({'G296':'o','G2':'=','G5':'^'}[live[j][3]] for j in indices)
            assert pat==d.get('current',r['pattern']),(ink,pat)
            x,y,w,h=[int(r[k]) for k in ('left','top','width','height')]
            panel,tile=int(r['panel']),int(r['tile'])
            old=r['symbols']
        target=[marks[j] for j in indices]
        for m in target:
            assert x<=m[4]<m[6]<=x+w and y<=m[5]<m[7]<=y+h,(m,ink,x,y)
        around=[]
        after=max(indices)+1
        neighbors=[min(indices)-1,*indices,after]
        if after+1<len(live) and live[after][3]=='G64' and live[after+1][3]=='G75' and int(live[after+1][9])<=x+w:
            neighbors.append(after+1)
        for j in neighbors:
            if j<0 or j>=len(live) or live[j][0]!=r['scan']: continue
            m=marks[j]
            if j not in indices and not (x+2<(m[4]+m[6])/2<x+w-2 and y+12<(m[5]+m[7])/2<y+h-12):continue
            around.append(m+[j in indices])
        reason=d.get('reason','')
        if ink=='195037019':reason='Both readers saw three cups. One left the last two tips unresolved. I favour three separate tops, but a faint G2 is possible.'
        if ink=='195038015':reason='Four cups. The middle two share a bar. The first cup and the joined pair share ink number 195038015.'
        if ink=='195036019':reason='Three cups. The bar joins the first two, leaving a separate third cup before G64.'
        if reviewed:
            reason=verdict[ink]['note']
        readers=[] if r.get('kind')=='comparison' else [[r[k+'_'+f] for f in ('count','links','certainty','observation')] for k in 'ab']
        cupCases.append(dict(ids=ids,scan=r['scan'],line=lines.get((r['scan'],r['run'])),section=r.get('section','new'),follow=follow,
                          panel=panel,tile=tile,box=[x,y,w,h],old=old,marks=around,
                          action=status,note=reason,readers=readers))
    print(len(src),'scans',Counter(c['action'] for c in cupCases),sum(len(c['marks']) for c in cupCases),'links')
    sources={k:[s['yale_label'],'../'+s['file'],s['yale_original_url']] for k,s in src.items()}
    Path('data.js').write_text('const sources='+json.dumps(sources,ensure_ascii=False)+'\nconst cupCases='+json.dumps(cupCases,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':main()
