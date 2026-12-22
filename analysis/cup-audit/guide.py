"""Supply disjoint single-cup and linked-pair examples for the two dictionary leaves."""
from inventory import *
import sys
sys.path.insert(0,str(ROOT.parent/'dictionary/10-review/visual/reader-guide'))
from plates import sheet
def main():
    key=read('../parallel/review/late-guide/examples.tsv')
    rep={'131128':'195036019','131040':'195007003','202001021':'195036012'}
    current={d['ink']:d for d in load() if d['ink'] in rep.values()}
    for d in key:
        if d['ink'] in rep:
            m=current[rep[d['ink']]]
            assert d['code']==m['code']
            for k in ('ink','scan','left','top','right','bottom'):d[k]=str(m[k])
    save('design/illustrations.tsv',key)
    for name in ('key','variants'):
        sheet([r for r in key if r['plate']==name],ROOT/'design'/f'{name}.png')
    ids={id for d in read('design/sites.tsv') if 215<=(int(d['site'])-1)//96+1<=221 for id in d['ids'].split()}
    assert not ids.intersection(r['ink'] for r in key)
if __name__=='__main__':main()
