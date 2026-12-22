"""Recheck both neighbouring sites in the two photographs before scoring."""
from .base import OUT,table,write
from collections import Counter

def main():
    obs=list(table(OUT/'observations.tsv'))
    result=[]
    for t in table(OUT/'answers.tsv'):
        tag=t['test']
        i,=[i for i,r in enumerate(obs) if t['area']==r['area'] and t['ink']==r['ink']]
        d=-1 if tag in ('cliff','shore') else 1
        u=[obs[i-2*d],obs[i-d],obs[i]]
        assert all(r['area']==t['area'] for r in u)
        assert [r['book'] for r in u[:-1]]==t['context'].split()[-2:]
        expected=all(r['book']==r['reading1'].strip('[]')==r['reading2'].strip('[]') for r in u[:-1])
        adjacent=all(r['use1']==r['use2']=='1' for r in u[::d][:-1])
        ok=t['agreed']!='?' and expected and adjacent
        result.append(dict(area=t['area'],ink=t['ink'],pair=int(expected),adjacent=int(adjacent),scored=int(ok),firm=int(t['firm']),one=int(t['guess1']==t['agreed']),two=int(t['guess2']==t['agreed'])))
    write(OUT/'confirmed.tsv',result)
    for flag in (0,1):
        pool=[z for z in result if z['scored'] and z['firm']>=flag]
        print(len(pool),Counter((t['one'],t['two']) for t in pool))
if __name__=='__main__':main()
