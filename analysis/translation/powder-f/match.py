from view import *
B=R/'analysis/dictionary/10-review/visual/symbols/current'
def read(p,delim='\t'):
    with p.open() as f:return list(csv.DictReader(f,delimiter=delim))
if __name__=='__main__':
    assert hashlib.sha256((D/'independent.tsv').read_bytes()).hexdigest()==(D/'independent.sha256').read_text().split()[0]
    loc=read(B/'locations.tsv')
    words={r['word']:r for r in read(B/'words.tsv')}
    held={r['ink']:r for r in read(B/'held.tsv')}
    codes={r['code'] for r in read(B/'key.tsv')}
    outside={r['ink'] for r in read(R/'analysis/parallel/outside.csv',',')}
    mapped=[]
    for scan,(x,y,r,b) in windows.items():
        for row in loc:
            if row['scan']!=str(scan):continue
            u,v,s,t=map(int,row['box'].split())
            if not (x<=(u+s)/2<=r+65 and y<=(v+t)/2<=b):continue
            w=words[row['word']]
            if row['code']:assert row['code'] in codes
            mapped.append([*row.values(),w['before'],w['after'],w['status'],held.get(row['ink'],{}).get('note',''),int(row['ink'] in outside)])
    save('mapped',' '.join(loc[0].keys())+' word_before word_after word_status held_note outside',mapped)
    saved=read(D/'mapped.tsv')
    rows=[r for r in saved if (r['scan'],r['segment']) in [('191','34'),('192','32')]]
    save('central',' '.join(saved[0].keys()),[r.values() for r in rows])
    notes=read(D/'independent.tsv')
    rows191=[r for r in rows if r['scan']=='191']
    rows192=[r for r in rows if r['scan']=='192']
    # Align both the G13 components and the unresolved grouping at 191034039.
    ids=[0,1,2,3,4,5,6,6,6,6,7,8,9,9,9,9,10,11,12,12,13]
    ids2=[0,1,2,3,4,5,6,7,8,9,9,9,9,10,11,12,12,12,12,13,14,15]
    fields=['word','ink','code','variant','slants','return_variant','note']
    align=[]
    for scan,selected,indices in [('191',rows191,ids),('192',rows192,ids2)]:
        initial=[row for row in notes if row['scan']==scan]
        assert len(indices)==len(initial)
        for obs,i in zip(initial,indices):
            row=selected[i]
            align.append([*obs.values(),*[row[f] for f in fields]])
    save('comparison',' '.join(notes[0].keys())+' '+' '.join(fields),align)
