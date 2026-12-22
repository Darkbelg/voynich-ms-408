"""Align saved manual measurements with book segments after independent.sha256."""
from observe import *
B=R/'analysis/dictionary/10-review/visual/symbols/current'
def scan(path,delim='\t'):
    with path.open() as f:return [row for row in csv.DictReader(f,delimiter=delim) if row['scan']=='121']
locations=scan(B/'locations.tsv')
def pos(entry,n):
    l,t,r,b=map(int,entry['box'].split())
    return local(n,(l+r)/2,(t+b)/2)
if __name__=='__main__':
    for s in (D/'independent.sha256').read_text().splitlines():
        h,p=s.split()
        assert hashlib.sha256((D/p).read_bytes()).hexdigest()==h
    with (B/'key.tsv').open() as keyfile:
        codes={row['code'] for row in csv.DictReader(keyfile,delimiter='\t')}
    words={r['word']:r for r in scan(B/'words.tsv')}
    held={r['ink']:r for r in scan(B/'held.tsv')}
    assert not scan(R/'analysis/parallel/outside.csv',',')
    groups={int(r['segment']):[] for r in locations}
    for r in locations: groups[int(r['segment'])].append(r)
    panelrows=[];inks=[];source_map={}
    for i,(par,top,bottom,body,x,y,face_top,inner_x,inner_y,*_) in enumerate(data,1):
        for j,(p,q,v) in enumerate(par+[(inner_x-90,inner_x+90,inner_y)],1):
            # use centre (x,y) of group, so width does not penalise long lines
            def offset(seg):
                xy=[pos(r,i) for r in groups[seg]]
                return math.hypot((min(u for u,w in xy)+max(u for u,w in xy))/2-(p+q)/2,sum(w for u,w in xy)/len(xy)-v+13)
            seg=min((k for k in groups if 81<=k<=131),key=offset)
            assert offset(seg)<45,(i,j,seg,offset(seg))
            assert seg not in source_map
            source_map[seg]=i
            role='inner' if j>len(par) else 'candidate' if j==len(par) else 'outer'
            rows1=groups[seg]
            panelrows.append([i,j,role,seg,rows1[0]['ink'],rows1[-1]['ink'],round(offset(seg)),len(rows1),' '.join(dict.fromkeys(r['word'] for r in rows1))])
            for r in rows1:
                word=words[r['word']]
                if r['code']:assert r['code'] in codes
                if r['status']=='open':assert r['ink'] in held
                inks.append([i,j,role,*pos(r,i),*[r[k] for k in r.keys()],word['before'],word['after'],word['status'],held.get(r['ink'],{}).get('note','')])
    assert sorted(source_map)==list(range(81,132))
    save('matching','sector row role segment first_ink last_ink residual_px entries words',panelrows)
    save('mapped','sector row role panel_x panel_y '+' '.join(locations[0].keys())+' word_before word_after word_status held_note',inks)
    # Comparison plate. Only the ink IDs and working group numbers are typeset.
    ids=[121084004,121096005,121100008,121126003,121088002,121096006,121100009,121126006,121100004,121103004,121099008,121107003,121126004,121108005,121092002,121088004]
    src=Image.open(P)
    im=Image.new('RGB',(1400,4*344),'white')
    d=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    for k,target in enumerate(ids):
        row=next(r for r in locations if r['ink']==str(target))
        n=source_map[int(row['segment'])]
        x,y=pos(row,n)
        a,b,u,c,t,v=transform(n)
        l=x-56;r=y-51
        piece=src.transform((336,306),Image.Transform.AFFINE,(a/3,b/3,u+a*l+b*r,c/3,t/3,v+c*l+t*r),Image.Resampling.BICUBIC)
        j=350*(k%4);h=344*(k//4)
        d.text((j+5,h+2),f"{target}    {row['code']}",font=font,fill='black')
        im.paste(piece,(j,h+30))
    im.save(D/'comparison.jpg',quality=98,subsampling=0)
