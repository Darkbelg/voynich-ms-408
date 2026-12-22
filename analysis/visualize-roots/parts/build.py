"""Validate independent comparisons and map the two photographed regions back to Yale pixels."""
from collections import Counter, defaultdict
import json
from prepare import HERE, SITE, entries, sources, read, save

def region(e,box):
    a,b,c,d=entries[e]['box']
    return ','.join(str(round(lo+(hi-lo)*n/100)) for n,lo,hi in zip(box,[a,b]*2,[c,d]*2))

def second_pass(key):
    maps={(row['small'],row['part']):row for row in read('second-key.tsv')}
    authors={r['id']:f.stem for f in (HERE/'observations').glob('*.tsv') for r in read(f)}
    assert maps.keys()==key.keys()
    scored={}
    for f in sorted((HERE/'ratings').glob('*.tsv')):
        for r in read(f):
            i,p=r['small'],r['part']
            m=maps[i,p]
            assert m['reader']==f.stem and len({f.stem,authors[i],key[i,p]['batch']})==3,r
            for letter in 'ABCDE':
                k=i,p,m[letter]
                pts=list(map(int,r[letter]))
                assert k not in scored and len(pts)==3 and all(v<=mx for v,mx in zip(pts,(4,3,3))),r
                scored[k]=pts,m['reader'],m['file'],letter
    return scored

def compile_reviews():
    obs=sources()
    # Display corrections keep the original photographs and the blinded review sheets intact.
    for row in read('display.tsv'):
        part=obs[row['id'],row['part']]
        assert 'caution' not in part,row
        part['caution']=row['caution']
        if row['box']:
            l,t,r,b=map(int,row['box'].split(','))
            assert 0<=l<r<=100 and 0<=t<b<=100,row
            part['box']=row['box']
    codes={r['code']:(r['large'],r['part']) for r in read('codes.tsv')}
    key={(r['small'],r['part']):r for r in read('key.tsv')}
    scored=second_pass(key)
    edits={(r['small'],r['part'],r['code']):r for r in read('adjustments.tsv')}
    assert set(key)=={k for k in obs if not k[0].startswith('H')}
    bypart=defaultdict(list)
    for f in sorted((HERE/'reviews').glob('*.tsv')):
        for r in read(f):
            assert list(r)==['small','part','code','shape','arrangement','detail','reason'] and all(r.values()), (f,r)
            pair=r['small'],r['part']
            assert key[pair]['batch']==f.stem, (f,r)
            bypart[pair].append(r)
    out={}
    rows=[]
    for (i,p),info in sorted(key.items(),key=lambda z:(int(z[0][0]),obs[z[0]]['role']!='main',z[0][1])):
        a=obs[i,p]
        source=list(map(int,a['box'].split(',')))
        group=bypart[i,p]
        assert len(group)==len(set(r['code'] for r in group))==5, (i,p,group)
        items=[]
        for r in group:
            code=r['code']
            h,part=codes[code]
            b=obs[h,part]
            assert p==part and b['confidence']=='clear' and h.startswith('H'),r
            pts=[int(r[k]) for k in ('shape','arrangement','detail')]
            assert all(0<=v<=mx for v,mx in zip(pts,(4,3,3))),r
            other,second,file,letter=scored.pop((i,p,code))
            mean=[(v+w)/2 for v,w in zip(pts,other)]
            score=sum(mean)
            change=edits.pop((i,p,code),None)
            box=list(map(int,(change['box'] if change else b['box']).split(',')))
            l,t,u,v=box
            assert 0<=l<u<=100 and 0<=t<v<=100,r
            assert not items or sum(pts)>=sum(items[-1]['readings'][0]),(i,p,r)
            strength='close' if score>=8 else 'partial' if score>=5 else 'weak'
            rank=5-len(items)
            items.append(dict(id=h,box=box,strength=strength,points=mean,readings=[pts,other],score=score,text=r['reason'].strip()))
            if b.get('caution'):items[-1]['caution']=b['caution']
            rows.append(dict(small=i,folio=entries[i]['folio'],part=p,role=a['role'],confidence=a['confidence'],
                rank=rank,large=h,plant=entries[h]['folio'],position=entries[h]['pos'],score=score,strength=strength,
                shape=mean[0],arrangement=mean[1],detail=mean[2],observation=items[-1]['text'],
                first_score=sum(pts),second_score=sum(other),first_rank=rank,second_reader=second,
                first_points=','.join(map(str,pts)),second_points=','.join(map(str,other)),
                second_sheet='parts/second/'+file,second_letter=letter,
                small_scan=entries[i]['n'],small_px=region(i,source),large_scan=entries[h]['n'],large_px=region(h,box),
                link=f'index.html#{i}/{h}/features/{p}',batch=info['batch'],sheet='parts/sheets/'+info['file'],
                code=code,origin='sheet' if code in info['choices'].split() else 'gallery',
                small_note=a.get('caution',''),large_note=b.get('caution','')))
        # Stable ties preserve the first reader's ordering only when the component means also tie.
        order=sorted(range(5),key=lambda j:(items[j]['score'],items[j]['points'][2],items[j]['points'][1]))
        items=[items[j] for j in order]
        rows[-5:]=[dict(rows[j-5],rank=5-k) for k,j in enumerate(order)]
        out.setdefault(i,{})[p]=dict(box=source,main=a['role']=='main',low=a['confidence']=='low',
                                     visible=a['visible'].strip().rstrip('.'),items=items,caution=a.get('caution',''),
                                     secondSheet=file)
    assert not edits and not scored,(edits,scored)
    assert len(out)==172 and len(rows)==len(key)*5
    return out,rows

if __name__=='__main__':
    data,rows=compile_reviews()
    save('../top-five.tsv',rows)
    (SITE/'top-five.js').write_text('const comparisons='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
    print(len(data),'drawings,',len(rows)//5,'sets,',len(rows),'comparisons')
    print('All',Counter(r['origin'] for r in rows),'First choices',Counter(r['strength'] for r in rows if r['rank']==1))
