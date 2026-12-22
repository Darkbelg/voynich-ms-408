from predict import *
d=defaultdict(Counter)
z=defaultdict(lambda:defaultdict(Counter))
leads=[]
for t in table(O/'trials.tsv'):
    common=[t['mode'],'dev' if int(t['band']) else 'reserve',t['fixed'],t['which']]
    if t['head']=='0':
        views=['extra']
    else:
        views=['all','cross' if t['crosses']=='1' else 'within']
        if t['repeat']=='0':views+=['different']
        if t['balanced']=='1':views+=['balanced']
        if t['balanced']=='1' and t['repeat']=='0':views+=['balanced_diff']
        if t['pool'] not in ('0','1'):views+=['contest']
        if int(t['length'])>=4:views+=['long']
    rec={k:float(t[k]) for k in ['available','repeat','has_triangle','base',*rules]}
    rec.update(n=1)
    for view in views:
        key=tuple(common+[view])
        d[key].update(rec)
        z[key][t['scan']].update(rec)
    if t['first'] in '142002027 142003018 142018008 142008007 142013011 142015027'.split():leads.append(t)
write(O/'f78v.tsv',leads)
out=[]
for k,v in sorted(d.items()):
    row=dict(zip(['mode','panel','fixed','which','subset'],k))
    row.update(n=v['n'],scans=len(z[k]))
    row.update({name:round(amount,4) for name,amount in v.items() if name!='n'})
    for r in rules:
        g=[(a[r]-a['base'])/a['n'] for a in z[k].values()]
        row[r+'_up']=sum(x>0 for x in g)
        row[r+'_down']=sum(x<0 for x in g)
        row[r+'_avg']=round(mean(g),5)
    out.append(row)
write(O/'summary.tsv',out)
