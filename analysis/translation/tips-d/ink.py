from photos import *
B=R/'analysis/dictionary/10-review/visual/symbols/current'
def read(p,delim='\t'):
    with p.open() as f:return list(csv.DictReader(f,delimiter=delim))
def near(row,window):
    scan,l,t,r,b=window
    if row['scan']!=str(scan):return False
    x,y,u,v=map(int,row['box'].split())
    return l<=(x+u)/2<=r and t<=(y+v)/2<=b
if __name__=='__main__':
    assert hashlib.sha256((D/'independent.tsv').read_bytes()).hexdigest()==(D/'independent.sha256').read_text().split()[0]
    loc=read(B/'locations.tsv')
    words={r['word']:r for r in read(B/'words.tsv')}
    held={r['ink']:r for r in read(B/'held.tsv')}
    codes={r['code'] for r in read(B/'key.tsv')}
    outside={r['ink'] for r in read(R/'analysis/parallel/outside.csv',',')}
    mapped=[]
    for i,window in enumerate(windows):
        c='ABCDE'[i]
        for row in loc:
            if near(row,window):
                w=words[row['word']]
                if row['code']:assert row['code'] in codes
                mapped.append([c,*row.values(),w['before'],w['after'],w['status'],held.get(row['ink'],{}).get('note',''),int(row['ink'] in outside)])
    save('mapped','window '+' '.join(loc[0].keys())+' word_before word_after word_status held_note outside',mapped)
