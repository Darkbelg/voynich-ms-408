from prepare import *
windows=read('boundary-windows.csv')
flagged=[]
fields='scan panel reader line order x0 y0 x1 y1 gap_px'.split()
for r in read('new-spans.tsv','\t'):
    x,y,z,w=(int(r[k]) for k in ('x0','y0','x1','y1'))
    for b in windows:
        if b['scan']!=r['scan']: continue
        a,c,d,e=(int(b[k]) for k in ('x0','y0','x1','y1'))
        if x<d and z>a and y<e and w>c:
            flagged.append([r[k] for k in fields]+[b['reason']])
table('boundary-flags.tsv',fields+['review_reason'],flagged)
print(len(flagged),'intersecting boxes;',sum(bool(r[-2]) for r in flagged),'with gap field')
