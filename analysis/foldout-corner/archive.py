"""Preserve original sources and illustrations for the foldout corner note."""
from pathlib import Path
from urllib.parse import urljoin, quote
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import unescape
import csv, hashlib, subprocess, re, sys
root = Path(__file__).resolve().parent
originals = root/'originals'
def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
q14='https://voynich.nu/q14/index.html'
wells='https://blog.sciencemuseum.org.uk/step-back-time-two-historical-clocks-re-displayed/'
sources=[
 ('q14.html',q14,'René Zandbergen','Quire 14, updated 2025-06-13',''),
 ('wells.html',wells,'David Rooney, Science Museum Group','2017-08-25',''),
 ('zandbergen.html','https://www.voynich.ninja/archive/index.php/thread-653.html','René Zandbergen (ReneZ), The Voynich Ninja','2016-07-23, first post','The publicly accessible opening post is present. Some replies restricted.'),
 ('carbon.pdf','https://www.voynich.nu/papers/Carbon_GH_2009.pdf','Greg Hodgins, NSF-Arizona AMS Laboratory','2009-02-17','Parchment samples only.'),
 ('dimperio.pdf','https://www.govinfo.gov/content/pkg/GOVPUB-D-PURL-gpo58694/pdf/GOVPUB-D-PURL-gpo58694.pdf',"Mary E. D’Imperio, NSA / CSS, via GPO",'1978, GOVPUB-D-PURL-gpo58694','Same checksum as project archive 003, not previously restored.'),
 ('picatrix.pdf','https://resources.warburg.sas.ac.uk/pdf/fbh295b2205454.pdf','David Pingree (ed.), The Warburg Institute','Picatrix Latinus, 1986, Studies 39','Same checksum as project archive 028, not previously restored.'),
 ('florence-photo.html','https://commons.wikimedia.org/wiki/File:Clock_24_hours_Florence_Cathedral.jpg','Wikimedia Commons, Jebulon','File description, original uploaded 2011-06-17',''),
 ('florence.jpg','https://upload.wikimedia.org/wikipedia/commons/8/8d/Clock_24_hours_Florence_Cathedral.jpg','Jebulon, Wikimedia Commons, CC0','2011-06-04, Paolo Uccello, Florence Cathedral','Contemporary photo of restored dial'),
 ('dial.html','https://englishcathedrals.co.uk/latest-news/astronomical-clock-wells-cathedral/','Association of English Cathedrals, citing Janet Gough','2023-01-13','HTTP 403 on direct request, including figures.'),
 ('clock.html','https://duomo.firenze.it/en/discover/cathedral/9065/paolo-uccello-orologio-monumentale','Opera di Santa Maria del Fiore','object 9065','HTTP 403 on direct request, including figures.'),
 ('florence.html','https://duomo.firenze.it/en/opera-magazine/post/11558/the-clock-painted-by-paolo-uccello-for-the-cathedral-of-florence','Opera di Santa Maria del Fiore','2025-05-06','HTTP 403 on direct request, including figures.'),
 ('stolfi.html','https://www.ic.unicamp.br/en/~stolfi/EXPORT/voynich/00-06-07-word-grammar/Notes/040/html/f85v2.htm','Jorge Stolfi, Unicamp','page f85v2','HTTP 403 on direct request. Used as lead only.'),
]
for name,url,who,version,_ in sources[:2]:
    src=(originals/name).read_text()
    for i,tag in enumerate(dict.fromkeys(re.findall(r'<img\b[^>]*>',src,re.I))):
        link=unescape(re.search(r'\bsrc="([^"]+)"',tag,re.I)[1])
        if name=='q14.html' and '../img/btn' in link: continue
        if name=='wells.html':
            # Store full image if offered, with a fallback to the embedded size.
            sizes=re.findall(r'(https://[^ ,"\n]+) (\d+)w',tag)
            if sizes: link=max(sizes,key=lambda x:int(x[1]))[0]
            filename=f'wells/photo-{i+1}.'+link.rsplit('.',1)[1]
        else:
            filename='q14/'+link
        sources.append((filename,quote(urljoin(url,link),safe=':/%.-_'),who,version,'Supporting image'))
def get(item):
    file,url,who,version,note=item
    path=originals/file
    date='2026-12-19'
    if not path.exists() and not note.startswith('HTTP') and '--fetch' in sys.argv:
        path.parent.mkdir(parents=True,exist_ok=True)
        result=subprocess.run(['curl','-sSfL','--max-time','42','--connect-timeout','10',url],capture_output=True)
        if result.returncode or not result.stdout or (file.endswith(('jpg','jpeg','gif')) and not result.stdout.startswith((b'\xff\xd8',b'GIF8'))):
            note=result.stderr.decode().strip() or 'No image bytes'
            print(file,note,flush=True)
        else:
            path.write_bytes(result.stdout)
    if path.exists():
        date=datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).date().isoformat()
        sha=digest(path)
    else:
        sha='unavailable'
    return ['originals/'+file,url,who,version,date,sha,note]
with ThreadPoolExecutor(5) as pool:
    rows=list(pool.map(get,sources))
with (root/'../dictionary/10-review/corpus/sources.csv').open() as f:
    for r in list(csv.reader(f))[1:]:
        if int(r[0]) in [114,*range(121,135),*range(155,159)]:
            p=root/'../../'/r[3]
            assert digest(p)==r[7]
            rows.append(['../../'+r[3],r[8],r[9],r[1]+', Yale '+r[2],r[11],r[7],'Project register date. Ordinary colour TIFF.'])
with (root/'../bouchard-overlap/sources.csv').open() as f:
    for r in csv.DictReader(f):
        p=r['local_path']
        if p.endswith(('11-18-otoldy-dessin/rosettes/LECTURE.md','11-18-etoile-en-images/reperes/REPERES.md')):
            assert digest(root/'../bouchard-overlap'/p)==r['sha256']
            rows.append(['../bouchard-overlap/'+p,r['original_url'],r['publisher'],r['commit'],r['retrieval_date'],r['sha256'],'Prior work check.'])
with (root/'sources.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['local_path','original_url','author_or_institution','version','retrieved_UTC','sha256','notes'])
    w.writerows(rows)
# Reading copies keep the original bodies of the relevant sections and use local images.
def offline(name,title,content):
    text = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{title}</title><style>body{{max-width:48rem;margin:auto;padding:1.6rem;line-height:1.55;'
            'font-family:Georgia,serif;color:#162e33}img,figure{max-width:100%;height:auto;margin:1.2em auto;display:block}'
            'h1,h2,h3,h4{line-height:1.15}a{color:#246170}figcaption{font-size:.92em}</style>'
            f'<h1>{title}</h1><p>Offline reading copy · <a href="originals/{name}.html">Saved HTML</a> · '
            f'<a href="sources.csv">Source register</a></p>'+content)
    (root/(name+'.html')).write_text(text)
s=(originals/'q14.html').read_text()
q=s.split('ALT="fRos">',1)[1].split('<H4>Other information',1)[0].split('<H4>General description',1)[1]
q=re.sub(r'<A HREF=".*?">(.*?)</A>',r'\1',q,flags=re.I)
q=re.sub('<P>\\s*Browse interlinear.*?</P>', '',q,flags=re.S)
offline('q14','The Rosettes page · René Zandbergen','<p>Quire 14 · 13 June 2025 · Rosettes section</p><img src="originals/q14/fRos_crd.jpg" alt="The foldout"><h4>General description'+q)
s=(originals/'wells.html').read_text().split('<div class="o-textstyles">',1)[1]
s=s[:s.index('</p>',s.index('The Wells Cathedral clock mechanism has been kindly'))+4]
s=re.sub(r'<a\b[^>]*>(.*?)</a>',r'\1',s,flags=re.S)
idx=iter(range(1,5))
s=re.sub(r'<img\b[^>]*>',lambda m:f'<img src="originals/wells/photo-{next(idx)}.jpeg" alt="Science Museum photograph">',s)
offline('wells','Step back in time · Science Museum','<p>David Rooney · 25 August 2017 · Article body</p>'+s)
