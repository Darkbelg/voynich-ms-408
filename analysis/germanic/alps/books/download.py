"""Follow the edition's next-page links. Save full apparatus separately from analysis."""
import csv, re, subprocess, time, sys, hashlib
from pathlib import Path
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parent
def get(work):
    url='https://vokabular.ujc.cas.cz/edice/'+work+'/'
    pages=[]
    folder=ROOT/'originals'/work
    folder.mkdir(exist_ok=True)
    for i in range(220):
        path=folder/(str(i).zfill(3)+'.html') if i else ROOT/'originals'/(work+'.html')
        if not path.exists():
            time.sleep(.28)
            subprocess.run(['curl','-fsSL','--max-time','35','--retry','2',url,'-o',str(path)],check=True)
        s=path.read_text()
        assert 'class="info pb' in s or 'class="info' in s,(path,url)
        pages.append([str(path.relative_to(ROOT)),url,hashlib.sha256(path.read_bytes()).hexdigest()])
        links=re.findall(r'<a href="([^"]*?/folio/[^"]*)"><img alt="(?:>|&gt;)" ',s)
        if not links:
            assert 'rightgreyarrow' in s.lower() or 'rightarrowgrey' in s.lower(),path
            break
        url=urljoin(url,links[0])
        assert url.startswith('https://vokabular.ujc.cas.cz/') and all(r[1]!=url for r in pages)
    else: raise ValueError(work)
    print(work,len(pages),flush=True)
    with (ROOT/(work+'.tsv')).open('w') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows([['path','url','sha256']]+pages)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(get,sys.argv[1:]))
