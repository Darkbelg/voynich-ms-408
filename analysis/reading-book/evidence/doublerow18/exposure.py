"""Which exact groups underlay earlier prediction questions?"""
from .select import O,table,write,edition,rows,HERE
from collections import defaultdict, Counter
import hashlib
def main():
    before={}
    for s,rr in rows(edition()).items():
        for r in rr:
            for a,b in zip(r.sites,r.sites[1:]):before[str(s),str(b.ink)]=str(a.ink)
    old=defaultdict(set)
    for n in ('hidden/prediction','hidden/new-prediction','slot16/answers','carry17/predictions'):
        for t in table(HERE/(n+'.tsv')):
            a,b=t['first'],t['last']
            if 'target' in t:
                if t['target']=='L':b=t['left']
                else:a=t['right']
            old[t['scan'],a,b].add(n)
    out=[]
    for t in table(O/'scores.tsv'):
        if t['shift']!='0':continue
        row={k:t[k] for k in ('mode','region','case','scan','folio','row','start','first','middle','last','prior_status','prior_packet','row_packet')}
        s=t['scan']
        lo=old[s,t['first'],before[s,t['middle']]]
        hi=old[s,t['middle'],t['last']]
        out.append(dict(row,older2=' '.join(sorted(lo)),older3=' '.join(sorted(hi)),no_flags=int(not (lo or hi or t['prior_packet']))))
    write(O/'exposure.tsv',out)
    index={(t['mode'],t['start']):t for t in out}
    data=[]
    for t in table(O/'pairs.tsv'):
        if t['shift']!='0':continue
        if all(index[t['mode'],t[k]]['no_flags'] for k in ('start','control')):
            data.append(t)
    print(Counter((t['mode'],t['region'],t['contrast']) for t in data))
    if data:write(O/'unflagged.tsv',data)
    for t in table(O/'sources.tsv'):
        with open(t['local'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==t['sha256']
    print('All registered photographs verified')
if __name__=='__main__':main()
