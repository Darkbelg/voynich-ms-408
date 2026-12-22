"""Offline completeness, local references, image decoding and PDF fidelity checks."""
import subprocess, re, json
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urldefrag
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from build import D, ORIG, books, additions, pdfs, read, sha, logs, scans, views, reader, index
from build import latest, new_ids, note_titles, note_html
from wellcome import wellcome, manifest, width
from prepare import extract

class Local(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.path=path
        self.links=0
        self.images=0
    def handle_starttag(self,tag,attributes):
        attributes=dict(attributes)
        for key in ('href','src','data-pdf'):
            link=attributes.get(key)
            if link is None:continue
            if link.startswith('https://'):
                assert tag=='a'
                continue
            assert not link.startswith(('/','http:','//','file:')),link
            file,frag=urldefrag(link)
            file=self.path.parent/file if file else self.path
            if self.path.suffix=='.md' and link.endswith('/'):
                assert file.is_dir(),(self.path,link)
            else:
                assert file.is_file(),(self.path,link)
            self.links+=1
            if key=='src' and tag=='img':self.images+=1
            if file.parent==D/'books' and file.suffix=='.html' and frag:
                a,*b=frag.split('/')
                assert a=='grid' or 1<=int(a)<=counts[file.stem]
                if b:assert len(b)==1 and 1<=int(b[0])<=len(scans)
            if key=='data-pdf':
                assert frag.startswith('page=') and 1<=int(frag[5:])<=counts[file.stem]
def check_html(path,expected,num):
    text=path.read_text()
    assert text==expected,path
    parser=Local(path)
    parser.feed(text)
    parser.close()
    assert parser.images==num,path
    return parser.links
def check_guide():
    guide=D/'README.md'
    parser=Local(guide)
    for link in re.findall(r'\]\(([^)]+)\)',guide.read_text()):
        parser.handle_starttag('a',[('href',link)])
    return parser.links
def decode(r):
    with Image.open(D/r['image']) as im, Image.open(D/r['thumb']) as t:
        assert im.format==t.format=='JPEG' and max(im.size)>=1000 and min(im.size)>40,r
        im.load()
        t.load()
        # Thin binding and edge views can be less than 40 px across in the grid.
        scale=min(202/im.width,252/im.height)
        assert abs(t.width-scale*im.width)<=1 and abs(t.height-scale*im.height)<=1,r

if __name__=='__main__':
    catalogue=read('sources.tsv')
    assert len(catalogue)==len(logs)
    assert not list(ORIG.rglob('*.part')), 'An incomplete transfer is still present'
    for x in catalogue:
        path=D/x['local']
        assert path.stat().st_size==int(x['bytes']) and sha(path)==x['sha256']
        assert x['sha256']==logs[str(path.relative_to(ORIG))]['sha256']
    register=read('views.tsv')
    counts=Counter(r['id'] for r in register)
    assert counts=={b['id']:int(b['views']) for b in books}
    assert len(books)==len(counts)==len({r['shelfmark'] for r in books})
    assert len(latest)==len(new_ids) and {r['id'] for r in latest}==new_ids
    assert len({logs[b+'/'+(b+'.pdf' if b in pdfs else 'manifest.json')]['sha256'] for b in counts})==len(books)
    links=check_html(D/'index.html',index(),len(books))
    links+=check_html(D/'additions.html',index(additions),len(additions))
    links+=check_html(D/'latest.html',index(latest),len(latest))
    for name in note_titles:
        links+=check_html(D/'notes'/f'{name}.html',note_html(name),0)
    links+=check_guide()
    for book in books:
        b=book['id']
        n=counts[b]
        if b in wellcome:
            data=json.loads((ORIG/b/'manifest.json').read_text())
            assert data['@id']==manifest(b)
            for i,c in enumerate(data['sequences'][0]['canvases'],1):
                # The service limits enlargement and can round up by one pixel.
                scale=min(1,width/c['width'])
                with Image.open(ORIG/b/f'{i:04}.jpg') as im:
                    assert abs(im.width-min(width,c['width']))<=1 and abs(im.height-scale*c['height'])<=1,(b,i)
        if b in pdfs:
            assert extract(b)==n
            info=subprocess.check_output(['pdfinfo',ORIG/b/(b+'.pdf')],text=True)
            assert int(re.search(r'^Pages:\s+(\d+)',info,re.M)[1])==n
        rows=list(views(book))
        assert [x for x in register if x['id']==b]==[{k:str(v) for k,v in x.items()} for x in rows]
        links+=check_html(D/'books'/(b+'.html'),reader(book,rows),n)
        print(b,n,flush=True)
    for i,r in enumerate(scans,1):
        assert int(r['order'])==i
        with Image.open(D.parent/'parallel'/'plates'/f'{i:03}.jpg') as img:img.verify()
    with ThreadPoolExecutor(4) as pool:list(pool.map(decode,register))
    print(len(catalogue),'sources,',len(register),'views and thumbnails,',links,'local links,',len(scans),'Yale plates checked')
