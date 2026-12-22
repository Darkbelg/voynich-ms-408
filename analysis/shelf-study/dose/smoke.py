"""Small tests of the search machinery, unrelated to MS 408."""
from types import SimpleNamespace
import search as s

def block(text):
    r=SimpleNamespace(n=1,s=5,m=[[0,0,0,0,0]]*len(text),base=text,strict=text,e=[('none','joined')]*len(text))
    return [(r,i) for i in range(len(text))]

def test():
    it='abcTTpqTTxyzabcTTTpTTTxyz'
    assert any(g=='T' and n=='2233' and min(l,r)==3 and f for g,n,l,r,f,*_ in s.windows(block(it)))
    assert not any(n=='2233' for g,n,*_ in s.windows(block(it.replace('pq','?'))))
    example=block(it)
    example[0][0].e[3]=('space','strong')
    assert not any(n=='2233' for g,n,*_ in s.windows(example))
    assert any(g=='T' and n=='112233' for g,n,*_ in s.windows(block('TaTq'+it)))
    assert s.latin('si duo duobus si tria tribus'.split())==2
    assert s.latin('si duo duobus si tria tribux'.split())==1
    assert s.latin('si duo duobus si ignis tribus'.split())==0
if __name__=='__main__':test()
