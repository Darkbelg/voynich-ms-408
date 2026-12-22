"""Archive the two public Garden pages and linked presentation assets. Never load scripts in the local reader."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
import csv, subprocess, re
from records import HERE, GARDEN, EARLY, ROOT, SITE, CAT

base='https://thevoynichgarden.cryptobotany.org'
pages={base+'/proposals_table':GARDEN,base+'/about_tvg':HERE/'originals/about.html'}
manifest=HERE/'sources.tsv'
providers={'fonts.googleapis.com':'Google Fonts','fonts.gstatic.com':'Google Fonts','code.jquery.com':'jQuery',
           'cdn.datatables.net':'DataTables','cdn.jsdelivr.net':'Bootstrap via jsDelivr',
           'thevoynichgarden.cryptobotany.org':'QuantumLynx Research · The Voynich Garden'}
class Items(HTMLParser):
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag in ('img','script') and attrs.get('src'):add(attrs['src'],base+'/')
        if tag=='link' and attrs.get('rel')!='preconnect' and attrs.get('href'):add(attrs['href'],base+'/')

def add(link,ref):
    if link.startswith(('data:','#')):return
    url=urljoin(ref,link)
    dom=urlsplit(url)
    if dom.hostname not in providers or dom.scheme!='https':return
    path=dom.path.split('/')[-1]
    if dom.hostname=='fonts.googleapis.com':path='tangerine.css' if 'Tangerine' in url else 'roboto.css'
    assets[url]=HERE/'originals/assets'/dom.hostname/path

def get(url):
    path=assets[url]
    if not path.exists():
        path.parent.mkdir(parents=True,exist_ok=True)
        p=subprocess.run(['curl','-fsSL','--max-time','24','--retry','1','--proto','=https',url],capture_output=True)
        if p.returncode:return (url,p.stderr.decode().strip().splitlines()[-1])
        path.write_bytes(p.stdout)
    return (url,'')

def capture():
    for path in pages.values():Items().feed(path.read_text())
    log={}
    with ThreadPoolExecutor(5) as pool:
        while todo:=sorted(assets.keys()-log.keys()):
            log.update(pool.map(get,todo))
            for u in todo:
                if not log[u] and assets[u].suffix=='.css':
                    for f in re.findall(r'url\([\'"]?([^\'"\)]+)',assets[u].read_text()):
                        add(f,u)
    assert len(set(assets.values()))==len(assets)
    with manifest.open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['file','author','original','retrieved','version','sha256','note'])
        for url,path in sorted((pages|assets).items()):
            exists=path.exists()
            build=re.search('Build ([a-z0-9]+)',path.read_text())[1] if url in pages else '-'
            when=datetime.fromtimestamp(path.stat().st_mtime, timezone.utc) if exists else datetime.now(timezone.utc)
            out.writerow([str(path.relative_to(HERE)) if exists else '-',providers[urlsplit(url).hostname],url,
                          when.date().isoformat(),build,sha256(path.read_bytes()).hexdigest() if exists else '-',
                          log.get(url) or ('Original HTML. Analytics excluded from asset collection.' if url in pages else 'Supporting file')])
            if not exists:print(url,log[url])
        old=next(csv.DictReader((EARLY.parents[1]/'sources.csv').open()))
        assert old['path']=='originals/extra.html' and sha256(EARLY.read_bytes()).hexdigest()==old['sha256 or gap']
        out.writerow(['../../plant-label-index/first-leaf/'+old['path'],old['creator'],old['url'],old['retrieved'],old['version'],old['sha256 or gap'],'Table of tentative herb identifications, first table after introduction.'])
        out.writerow(['../../../Historical plant matches.csv','MS 408 project','../../../analysis/historical/build.py','local','revised atlas',sha256(CAT.read_bytes()).hexdigest(),'Herbal rows only.'])
        paper=ROOT/'analysis/reproductive-tests/04-astronomy/bax.txt'
        out.writerow(['../../reproductive-tests/04-astronomy/bax.txt','Stephen Bax, University of Bedfordshire',
                      'https://stephenbax.net/wp-content/uploads/2014/01/Voynich-a-provisional-partial-decoding-BAX.pdf',
                      '2026-12-17','Version 1, January 2014',sha256(paper.read_bytes()).hexdigest(),
                      'Prior local text extract, lines 863, 961, 1251 and 1544. Original PDF logged in reproductive-tests/04-astronomy/sources.csv row 19 and archive-index.tsv. Original absent on disk, both download attempts returned HTTP 403 on 2026-12-20.'])
    print(len(assets),'support files checked')
assets={}
if __name__=='__main__':capture()
