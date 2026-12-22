"""Combine the independent readings and derive the offline search index."""
from details import *
import json,html,statistics,hashlib
hist=defaultdict(list)
for n,r in enumerate(read('../../Historical plant matches.csv'),2):
    if r['Rank in historical reading']:hist[(r['Folio'],r['Position'])].append((n,r))
def names(f):
    opts=sorted(hist[f['folio'],f['position']],key=lambda x:int(x[1]['Rank in historical reading']))
    n,r=opts[0]
    return dict(name=r['Plant'],taxon=r['Taxon'],alt=' / '.join(o['Plant'] for _,o in opts[1:]),look=r['Features'],why=r['Candidate traits and limitations'],atlas=n)
labels={(l['edition'],l['loc']):l for l in read('labels.csv')}
matrix=defaultdict(dict)
for m in read('comparisons.csv'):matrix[m['edition'],m['label']][m['page']]=m
H=sorted(set(r['folio'] for r in herbs.values())-{'f65r'})
lines={(r['edition'],r['loc']):r for r in read('passages.csv')}
def coords(a):return ','.join(map(str,a))
eds=[('ZL3b','zl'),('IT2a','it')]
def source_info(r):
    s=originals[r['scan']]
    return dict(scan=r['scan'],folio=r['folio'],pos=r['position'],box=coords(bounds(r)),file='../../'+s['file'],url=s['yale_original_url'],**names(r))
def rec(k,ed,short,page):
    loc=ink[k][short]
    if loc=='-':return {}
    l=labels[ed,loc]
    res=dict(l)
    if l['status']!='clean':return res
    data=matrix[ed,loc];m=data.get(page)
    if not m:return dict(res,kind='no prose')
    res.update(m)
    for field in ('exact','gaps','near'):
        res[field+'N']=sum(bool(data[h][field]) for h in H)
    res['home']=' '.join(a['exact'] for a in data.values() if a['pool']=='fragment' and a['exact'])
    res['others']=' '.join(o['loc'] for (e,x),o in labels.items() if ed==e and x!=loc and o['status']=='clean' and spaced(l['printed'])==spaced(o['printed']))
    res['exactPages']=' '.join(h for h in H if data[h]['exact'])
    res['pick']=next(iter((m['exact'] or m['gaps'] or m['locus']).split()),'')
    if res['pick']:
        r=lines[ed,res['pick']];res.update(context=r['raw'],textline=r['line'])
    # Restore the label's source line and raw markup after adding target fields.
    res['line']=l['line'];res['raw']=l['raw']
    return res
def same(k,field,h):
    maps=[matrix[ed,ink[k][s]].get(h,{}) for ed,s in eds]
    return set(maps[0].get(field,'').split())&set(maps[1].get(field,'').split())
def matches(k,field,h):
    return bool(same(k,field,h))
items=[];flat=[];groups=defaultdict(list)
for k,f in frags.items():
    i=ink[k];v=visual[k];t=herbs[v['target']];page=t['folio']
    z,a=[rec(k,ed,s,page) for ed,s in eds]
    agree=bool(z.get('query') and a.get('query') and clean(z['query'])==clean(a['query']))
    possible=[field for field in ('exact','gaps','near') if matches(k,field,page)]
    if not i['box'] or i['box']=='-':result='No label'
    elif page=='f65r':result='No prose'
    elif not z.get('query') and not a.get('query'):result='Unscored'
    elif not agree:result='Editions differ'
    elif 'exact' in possible:result='Exact'
    elif 'gaps' in possible:result='Gap change'
    elif 'near' in possible:result='One edit'
    elif any(x.get('kind') in ['exact','gaps','near'] for x in [a,z]):result='Editions differ'
    else:result='No close hit'
    if possible and agree:
        which=possible[0]
        pick=min(same(k,which,page),key=lambda l:int(l.split('.')[1]))
        for dd in (z,a):
            r=lines[dd['edition'],pick]
            dd.update(pick=pick,context=r['raw'],textline=r['line'])
    primary=agree and i['confidence']=='clear' and v['grade']!='weak'
    if agree:
        groups['All agreed'].append((k,page))
        groups[i['confidence']+' / '+v['grade']].append((k,page))
        if primary:
            groups['Primary'].append((k,page))
            if int(f['scan']) in (161,162,175,176,177,178):groups['Priority primary'].append((k,page))
            if len(clean(z['query']))>=4:groups['Primary 4+'].append((k,page))
    one=dict(id=k,source=source_info(f),target=source_info(t),visual=v,ink=i,region=coords(part(k)),ZL=z,IT=a,result=result,primary=primary,
             repeated=sum(matches(k,'exact',h) for h in H) if agree else None)
    items.append(one)
    r={'id':k,'priority':int(f['scan']) in (161,162,175,176,177,178)}
    for side in ['source','target']:
        r.update({side+'_'+key:value for key,value in one[side].items()})
    r.update(i);r.update(visual_id=v['target'],part=v['part'],target_part_box=one['region'],grade=v['grade'],shared=v['shared'],difference=v['difference'],result=result,primary=primary,same_line_exact_pages=one['repeated'])
    for ed,d in [('ZL',z),('IT',a)]:
        for key in ['line','raw','printed','status','kind','nearest','distance','locus','exact','gaps','near','pick','context','textline','exactN','gapsN','nearN','exactPages','others','home']:
            r[ed+'_'+key]=d.get(key,'')
    flat.append(r)
save('index.csv',flat)
seen=set()
for k,h in groups['Primary']:
    pair=(ink[k]['zl'],ink[k]['it'])
    if pair not in seen:groups['Distinct caption'].append((k,h));seen.add(pair)
scores=[]
for label,rows in groups.items():
    for field in ['exact','gaps','near']:
        sub=[(k,h) for k,h in rows if field!='near' or len(clean(labels['ZL3b',ink[k]['zl']]['printed']))>=4]
        if len(sub)<2:continue
        n=len(sub)
        def hit(k,h):return matches(k,field,h) if field!='near' else any(matches(k,f,h) for f in ('exact','gaps','near'))
        ns=[sum(hit(k,sub[(j+i)%n][1]) for j,(k,h) in enumerate(sub)) for i in range(n)]
        scores.append(dict(group=label,test=field,n=n,hits=ns[0],mean_shift=round(statistics.mean(ns[1:]),3),low=min(ns[1:]),high=max(ns[1:]),shifts_tying_or_beating=sum(x>=ns[0] for x in ns[1:]),ids=' '.join(k for k,h in sub if hit(k,h)),shifts=' '.join(map(str,ns[1:]))))
save('controls.csv',scores)
Path('entries.json').write_text(json.dumps(items,ensure_ascii=False))
print(Counter(r['result'] for r in items))
for r in scores:
    if r['group'] in ('Primary','All agreed','clear / strong','Primary 4+'):print(*list(r.values())[:-1])
for r in flat:
    if r['result'] in ('Exact','Gap change','One edit'):print(*[r[f] for f in ['id','zl','ZL_printed','target_folio','grade','confidence','result','ZL_nearest','IT_nearest','ZL_exactN','ZL_nearN']])
