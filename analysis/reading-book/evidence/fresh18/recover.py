"""Audit restoration only after selecting by recorded exposure."""
from audit import OUT, HERE, table, write
from collections import defaultdict
answers={(t['mode'],t['first']):t for t in table(HERE/'restart18/questions.tsv')}
assert len(answers)==4913
short={(t['mode'],t['first']):t for t in table(OUT/'selected.tsv')}
batches=defaultdict(list)
focus=[]
for p in table(OUT/'pairs.tsv'):
    if p['role']=='page':continue
    k=p['mode'],p['first']
    v=answers.pop(k)
    for name in ('role','first','cut','second','last','row','n','m'):
        assert v[name]==p[name]
    if p['strict']!='1':continue
    bucket=['all']
    if p['rowclear']=='1':bucket+=['row']
    if p['mask']=='0':bucket+=['unmasked']
    if p['level']=='0':
        bucket+=['row_unmasked']
        x=short[k]
        if not x['other_locations']:
            bucket+=['extended']
            if int(x['matching_other_rule']):bucket+=['both']
    role=p['role']
    score={k+'_'+metric.strip('_'):float(v[model+metric]) for k,model in [('role',role),('flank','flank'),('freq','freq')]
          for metric in ('A','B','AB','_cut')}
    score.update(gap=float(v['gap_cut']),size=float(v['size_cut']),possible=int(v['freq_supported']))
    if p['level']=='0' or p['first'] in ('58025001','58021001'):
        focus.append(dict(mode=k[0],scan=p['scan'],row=p['row'],first=k[1],last=p['last'],level=p['level'],bucket=' '.join(bucket),**score))
    for k in bucket:batches[p['mode'],role,k].append(score)
assert not answers
write(OUT/'restore.tsv',[dict(mode=m,role=r,filter=f,n=len(g),**{k:round(sum(t[k] for t in g),3) for k in g[0]}) for (m,r,f),g in sorted(batches.items())])
write(OUT/'cases.tsv',focus)
