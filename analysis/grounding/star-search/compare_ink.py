from history import *
from packet import src
def prepare():
    old=sequence_file(root/'../frequency/projection.tmp');new=sequence_file(root/'book.tsv.tmp')
    a,x=find(old);b,y=find(new)
    ww=set()
    for t in x:
        if t in ['S11','S28','S63','S75','Z188']:
            ww.update(set(sites[t])|x[t]^y[t])
    for name,nums in [('cups',ww),('near',{12300601,12306701,12307001,16700104,15700307,17801505})]:
        if name=='near':
            nums={12300601,12306701,12307001,5501305,7101503,7900805}
            nums.update(int(z['runs']) for z in read('matches.tsv') if z['site'] in ('S6','S67','S70') and z['mode']=='lookalike' and z['different_scan']=='1')
        sel=[]
        for w in sorted(nums):
            r=index[w];n=r['n']
            sel.append(dict(scan=n,panel=r['p'],ink=r['ink'],box=r['box'],file=src[n]['file'][6:],view_ccw=r['rotation']))
        save(name+'.tsv',sel)
if __name__=='__main__':prepare()
