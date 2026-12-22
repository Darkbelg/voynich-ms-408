from view import *
B=R/'analysis/dictionary/10-review/visual/symbols/current'
def read(p,delim='\t'):
    with p.open() as f:return list(csv.DictReader(f,delimiter=delim))
def near(row,window):
    x,y,r,b,angle=window
    if row['scan']!='121':return False
    l,t,u,v=map(int,row['box'].split())
    return x<=(l+u)/2<=r and y<=(t+v)/2<=b
if __name__=='__main__':
    assert hashlib.sha256((D/'independent.tsv').read_bytes()).hexdigest()==(D/'independent.sha256').read_text().split()[0]
    loc=read(B/'locations.tsv')
    words={r['word']:r for r in read(B/'words.tsv')}
    held={r['ink']:r for r in read(B/'held.tsv')}
    codes={r['code'] for r in read(B/'key.tsv')}
    outside={r['ink'] for r in read(R/'analysis/parallel/outside.csv',',')}
    mapped=[]
    for c,window in windows.items():
        for row in loc:
            if near(row,window):
                w=words[row['word']]
                if row['code']:assert row['code'] in codes
                x,y,r,b=map(int,row['box'].split())
                u,v=local(c,(x+r)/2,(y+b)/2)
                mapped.append([c,u,v,*row.values(),w['before'],w['after'],w['status'],held.get(row['ink'],{}).get('note',''),int(row['ink'] in outside)])
    save('mapped','line panel_x panel_y '+' '.join(loc[0].keys())+' word_before word_after word_status held_note outside',mapped)
    # Provenance of D6 is spatial overlap, not a joined part in the current inventory.
    rows=read(D/'mapped.tsv')
    table=[]
    for z in read(D/'independent.tsv'):
        c=z['line'];j=int(z['item'])
        placement=[r for r in rows if r['line']==c]
        if c=='D' and j==6:
            table.append([c,j,z['preference'],'','','','Between 121105005 and 121105006. Both rectangles include the eye. No separate current location.'])
            continue
        p=placement[min(j,len(placement))-1]
        note={('A',1):'Left tip uncertain. Current variant blank.',('A',3):'Crossing and descending diagonal favour G54.',('B',2):'Light left eye. Current variant blank.',('B',4):'Upward line from projecting foot favours G63.',('C',4):'G57 remains plausible.',('C',5):'Compare the diagonal under A3 and D6.',('D',2):'Light left eye. Current variant blank.',('D',7):'Last pocket has its own downward return.'}.get((c,j),'')
        if c=='A' and j>=5:note='One of four visual components in one book G13. Two free slants, open G9a.'
        table.append([c,j,z['preference'],p['ink'],p['code'],p['variant'],note])
    save('crosswalk','line item initial current_ink current_code current_variant note',table)
