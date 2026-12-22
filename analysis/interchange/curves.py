"""Count every indexed interior between the two anchors. Keep doubtful edges visible."""
from collections import Counter
import hashlib,subprocess
from test import words, marks, layout, exclude, save, read, here
sites=[]
for n in range(3,206):
    for row,ws in layout[str(n)]['rows'].items():
        for w in ws:
            r=words[w];ms=marks[w]
            if not ms or r['features'] or r['span'] or int(r['segment'])>=900 or (n,r['segment'])==(130,'79'):continue
            if any(m[5]=='?' or m[6]!='0' or m[11]!='0' for m in ms):continue
            s=''.join(m[5] for m in ms)
            if not s.startswith('◇▲■') or not s.endswith('★✚'):continue
            strict=not any(m[2] in exclude for m in ms)
            clear=not ('possible' in r['before']+r['after'] or '^' in r['before']+r['after'])
            sites.append(dict(scan=n,folio=r['folio'],row=row,run=w,first=ms[0][2],last=ms[-1][2],inside=s[3:-2],
                         middle_ids=' '.join(z[2] for z in ms[3:-2]),strict=int(strict),clear=int(clear),box=r['box']))
save('curve-sites.tsv',sites)
summary=[]
for middle,count in Counter(d['inside'] for d in sites).most_common():
    g=[d for d in sites if d['inside']==middle]
    summary.append(dict(middle=middle or '(empty)',all=count,strict=sum(d['strict'] for d in g),clear=sum(d['clear'] for d in g),
                        strict_clear=sum(d['strict']*d['clear'] for d in g),scans=len(set(d['scan'] for d in g))))
save('curve-counts.tsv',summary)
print(len(sites),sum(d['strict'] for d in sites),sum(d['clear'] for d in sites))
sources={int(d['order']):d for d in read('../grounding/sources.tsv')}
crops=[]
for d in sites:
    if d['first'] not in {'86005001','139036015','149021025'}:continue
    src=sources[d['scan']]; orig=here/src['file']
    with open(orig,'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==src['sha256']
    l,t,r,b=map(int,d['box'].split())
    name='details/'+d['first']+'-curves.png'
    subprocess.run(['vips','crop',orig,here/name,*map(str,(l-250,t-150,r-l+500,b-t+300))],check=True)
    crops.append(dict(**d,photo=name,x=l-250,y=t-150,width=r-l+500,height=b-t+300,source=src['file'],yale=src['yale_original_url'],
                     retrieved=src['retrieved'],institution=src['institution'],original_sha256=src['sha256'],
                     crop_sha256=hashlib.sha256((here/name).read_bytes()).hexdigest()))
save('curve-crops.tsv',crops)
# Align the start of the open cups on f77r. Keep original pixel scale and add white gutters.
from tempfile import TemporaryDirectory
src=sources[139]
parts=[]
with TemporaryDirectory() as temp:
    strips=[]
    for row,start,stop,x,y in [(28,139030026,139030031,2024,1693),(28,139030019,139030025,1789,1687),(34,139036015,139036022,1248,2052)]:
        path=f'{temp}/{start}.png'
        subprocess.run(['vips','crop',here/src['file'],path,str(x),str(y),'300','110'],check=True)
        strips.append(path)
        parts.append(dict(scan=139,row=row,first=start,last=stop,x=x,y=y,width=300,height=110,source=src['file'],
                           original_sha256=src['sha256'],retrieved=src['retrieved'],yale=src['yale_original_url'],institution=src['institution']))
    out=here/'details/curve-strip.png'
    subprocess.run(['vips','arrayjoin',' '.join(strips),out,'--across','1','--shim','6','--background','255'],check=True)
    for d in parts:d['plate_sha256']=hashlib.sha256(out.read_bytes()).hexdigest()
    save('curve-strip.tsv',parts)
