"""Align masked readers and count the individual shapes implied by the earlier edition."""
from panels import *
import re
def decode(pattern):
    count=0;links=[]
    for c in pattern:
        if c!='o':links.append(str(count+1))
        count+=1 if c=='o' else 2
    return str(count),','.join(links) or '-'
def encode(n,b):
    if '?' in (n,b):return '?'
    joins=set() if b=='-' else set(map(int,b.split(',')))
    return ''.join('=' if i in joins else 'o' for i in range(1,int(n)+1) if i-1 not in joins) or '0'
def assess():
    key=list(read('design/key.tsv'));eyes={}
    for path in sorted(Path('readers').glob('[1-8][ab].tsv')):
        i,letter=path.stem
        expected={(d['panel'],d['tile']) for d in key if (int(d['panel'])-1)//4+1==int(i)}
        data=list(read(path))
        fields=['observation','count','links','certainty']
        if len(data)!=len(expected) or {(d['panel'],d['tile']) for d in data}!=expected:
            print(path,len(data),'need',len(expected));continue
        for d in data:
            assert d['certainty'] in ('clear','likely','unsure') and d['observation'],(path,d)
            assert all(d[k] for k in fields),(path,d)
            eyes[d['panel'],d['tile'],letter]={letter+'_'+k:d[k] for k in fields}
    records=[]
    for r in sorted(key,key=lambda r:(0 if r['section']=='passage' else 1 if r['scan']=='195' else 2,int(r['ink']))):
        p,t=r['panel'],r['tile']
        a=eyes.get((p,t,'a'));b=eyes.get((p,t,'b'))
        if not (a and b):continue
        n,l=decode(r['pattern'])
        joint=[a['a_'+k] if a['a_'+k]==b['b_'+k] else '?' for k in ('count','links')]
        cn,cl=joint
        codes=encode(cn,cl)
        grade='unsure' if 'unsure' in (a['a_certainty'],b['b_certainty']) else 'clear' if a['a_certainty']==b['b_certainty']=='clear' else 'likely'
        status='open' if codes=='?' or grade=='unsure' else 'agree' if [n,l]==joint else 'count' if n!=cn else 'link'
        records.append(dict(**r,book_count=n,book_links=l,**a,**b,count=cn,links=cl,choice=codes,grade=grade,status=status))
    if records:
        save('results/checks.tsv',records)
        print(len(records),Counter((r['section'],r['status']) for r in records))
    return records
def sheets(data,label):
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        paths=[]
        for i,d in enumerate(data):
            s=int(d['tile'])-1
            # The panel was resized once after its grid was assembled.
            x=round((s%4)*238*1.65);y=round((s//4)*134*1.65)
            path=Path(td)/f'{i}.png'
            call('crop',f"plates/panel{d['panel']}.png",path,x,y,375,204)
            paths.append(str(path))
        for i in range(0,len(paths),20):
            call('arrayjoin',' '.join(paths[i:i+20]),f'plates/{label}{i//20+1}.png','--across',4,'--shim',10,'--background',245)
        if data:save(f'results/{label}.tsv',[dict(sheet=i//20+1,cell=i%20+1,**r) for i,r in enumerate(data)])
if __name__=='__main__':
    data=assess()
    if 'initial' in sys.argv:
        rows=list(read('design/key.tsv'))
        print('all',Counter(c for r in rows for c in r['pattern']),Counter(r['section'] for r in rows))
        print('on 195',Counter(c for r in rows if r['scan']=='195' for c in r['pattern']))
        sheets(sorted([r for r in rows if r['section']=='passage'],key=lambda r:r['ink']),'focus')
        flagged=set()
        for d in read('../results/masked.tsv'):
            if 'no' in (d['correct_count'],d['correct_bar']):flagged.add(d['ink'])
        for d in read('../results/details.tsv'):
            if d['match_count']=='0' and d['count']!='?' or d['match_link']=='0' and d['bar']!='?':flagged.add(d['ink'])
        sheets(sorted([r for r in rows if r['anchor'] in flagged],key=lambda r:int(r['anchor'])),'before')
    if 'inspect' in sys.argv:
        sheets([d for d in data if d['status'] in ('count','link')],'issues')
        sheets([d for d in data if d['status']=='open'],'open')
