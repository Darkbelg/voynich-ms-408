"""Reconcile dictionary-guided readings, comparing confidence separately."""
from prepare import *
import re
def assess():
    key=read('design/private.tsv')
    readers={}
    for p in Path('readers').glob('[1-8][ab].tsv'):
        group,side=p.stem
        entries=read(p)
        assert len(entries)==24,(p,len(entries))
        for j,d in enumerate(entries):
            assert tuple(d)==('tile','ink','reading','confidence','alternative','observation') and all(d.values()),(p,d)
            assert d['confidence'] in ('clear','likely','unsure') and int(d['tile'])==j+1
            assert re.fullmatch(r'(?:G\d+[ab]?(?:\+G\d+[ab]?)*|NONE|\?)',d['reading']),(p,d)
            readers[group,d['tile'],side]=d
    data=[]
    past={r['ink']:r for r in read('../results/checks.tsv')}
    for r in key:
        t=r['group'],r['tile']
        info={}
        for side in 'ab':
            d=readers[*t,side]
            assert d['ink']==r['ink']
            info.update({side+'_'+k:v for k,v in d.items() if k not in ('ink','tile')})
        a,b=[info[s+'_reading'] for s in 'ab']
        result='disagree' if a!=b else 'tentative' if a=='?' or 'unsure' in (info['a_confidence'],info['b_confidence']) else 'same' if a==r['pattern'] else 'challenge'
        old=past.get(r['ink'])
        orig='comparison'
        if r['kind']=='recheck':
            assert old
            orig='inspect' if old['status']!='open' else 'count' if old['count']=='?' else 'bar' if old['links']=='?' else 'confidence'
            if orig=='count' and '?' not in (old['a_count'],old['b_count']) and abs(int(old['a_count'])-int(old['b_count']))==2:orig='next_G5'
        data.append(dict(**r,**info,original=orig,result=result))
    ordered=sorted(data,key=lambda d:(['challenge','disagree','tentative','same'].index(d['result']),int(d['ink'])))
    assert len(ordered)==192
    save('results/paired.tsv',[dict(no=i,**d) for i,d in enumerate(ordered,1)])
    print(len(readers)//24,'files',len(ordered),'cases',collections.Counter((d['kind'],d['result']) for d in data))
    print(collections.Counter((d['original'],d['result']) for d in data))
    return ordered
def context(rows):
    with tempfile.TemporaryDirectory(dir=HERE) as name:
        def make(j):
            tmp=Path(name)
            cites=[]
            for k,d in enumerate(rows[j:j+16]):
                f=tmp/f'{j}-{k}.png';cites.append(str(f))
                x=int(d['x'])+46;y=int(d['y'])+24
                call('crop',src[int(d['scan'])]['file'],f,x,y,176,98)
            sheet=tmp/f'{j}.png'
            call('arrayjoin',' '.join(cites),sheet,'--across',4,'--shim',6,'--background',245)
            call('resize',sheet,f'results/context{1+j//16}.png',2.2,'--kernel','linear')
        with ThreadPoolExecutor(5) as pool:list(pool.map(make,range(0,len(rows),16)))
if __name__=='__main__':context(assess())
