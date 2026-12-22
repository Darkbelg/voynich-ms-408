"""Reconcile two independent readings of each five-site lead."""
from ..model import HERE,table,write
import csv,hashlib
DIR=HERE/'carry'
ROOT=HERE.parents[2]
def main():
    inputs={}
    matches=[]
    failures=[]
    names=set()
    for path in DIR.glob('*/locations.tsv'):
        batch=path.parent
        for t,a,b in zip(table(path),table(batch/'1.tsv'),table(batch/'2.tsv'),strict=True):
            assert t['ink']==a['ink']==b['ink']
            names.add(t['file'])
            if batch.name in ('s140','s146','s152','earlier','later'):
                output=failures if batch.name in ('earlier','later') else matches
                output.append(dict(t,first=a['reading'],second=b['reading'],gap1=a['gap'],gap2=b['gap'],px1=a['px'],px2=b['px']))
            else:inputs[int(t['ink'])]=t,a,b
    assert len(matches)==55 and len(failures)==35
    write(DIR/'exceptions.tsv',sorted(failures,key=lambda r:r['ink']))
    write(DIR/'matches.tsv',sorted(matches,key=lambda r:r['ink']))
    assert len(inputs)==85
    print(len(inputs),'ink sites')
    data=[]
    tests=[]
    converted=[[],[]]
    for t in table(DIR/'passages.tsv'):
        head=int(t['group'])
        a=head+3
        loc,u,v=inputs[a]
        nxt=inputs[a+1][0]
        data.append(dict(scan=t['scan'],row=t['row'],head=head,left=a,right=a+1,first=u['gap'],second=v['gap'],px1=u['px'],px2=v['px'],
                 readings1=' '.join(inputs[i][1]['reading'] for i in range(head,head+5)),
                 readings2=' '.join(inputs[i][2]['reading'] for i in range(head,head+5)),
                 left_box=loc['box'],right_box=nxt['box'],batch=t['batch']))
        if a not in {80019016,197035004,193001047}: continue
        x,y=[list(map(int,p['box'].split())) for p in (loc,nxt)]
        ref=dict(scan=t['scan'],row=t['row'],left=a,right=a+1)
        tests.append(dict(ref,x=(x[2]+y[0])//2,y=(x[1]+x[3]+y[1]+y[3])//4,
                  left_center=(x[0]+x[2])//2,right_center=(y[0]+y[2])//2))
        for arr,r in zip(converted,(u,v)):
            arr.append(dict(ref,gap={'clear':'wide','close':'close','doubtful':'unsure'}[r['gap']],px=r['px'],evidence=r['observation']))
    records={int(t['ink']):(t,a,b) for t,a,b in zip(*(table(DIR/'earlier'/name)
             for name in ('locations.tsv','1.tsv','2.tsv')),strict=True)}
    loc,other=records[138009023],records[138009024]
    assert [t[0]['ink'] for t in (loc,other)]==['138009023','138009024']
    x,y=[list(map(int,p[0]['box'].split())) for p in (loc,other)]
    ref=dict(scan=138,row=5,left=138009023,right=138009024)
    tests.append(dict(ref,x=(x[2]+y[0])//2,y=(x[1]+x[3]+y[1]+y[3])//4,
                      left_center=(x[0]+x[2])//2,right_center=(y[0]+y[2])//2))
    for arr,r in zip(converted,loc[1:]):
        assert r['gap']=='clear'
        arr.append(dict(ref,gap='wide',px=r['px'],evidence=r['observation']))
    write(DIR/'hooks.tsv',tests)
    for k,out in zip('ab',converted):write(DIR/f'hooks{k}.tsv',out)
    write(DIR/'observations.tsv',data)
    output=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for r in csv.DictReader(f):
            p=ROOT/r['file']
            if r['file'] in names or (DIR/('p'+r['order'])).is_dir():
                with p.open('rb') as img: assert hashlib.file_digest(img,'sha256').hexdigest()==r['sha256']
                output.append(dict(r,local=str(p)))
    write(DIR/'sources.tsv',output)
    print(len(output),'photographs verified')
if __name__=='__main__':main()
