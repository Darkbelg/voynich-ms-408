"""Archive the public supporting material for the two Feaster posts. Retain unpublished gaps."""
from pathlib import Path
import hashlib, html, csv, re, subprocess, concurrent.futures, io
D=Path(__file__).resolve().parent
O=D/'originals'
F=O/'feaster-figures'
F.mkdir(exist_ok=True)
posts=(O/'feaster2020.html').read_text()
imgs=sorted({html.unescape(u).split('?')[0] for u in re.findall(r'<img [^>]*?src="(.*?)"',posts,re.I)
             if u.startswith('https://griffonagedotcom.wordpress.com/wp-content/uploads/') and 'crop=1' not in u})
links=[(u.split('/')[-1],u,'2020-08-24') for u in imgs]
for num in (7103,7104,7105):
    links.append((f'{num}.jpg','https://www.voynich.ninja/attachment.php?aid='+str(num),'2022-12-18 post 81'))
assert len(set(s[0] for s in links))==len(links)
def fetch(item):
    name,url,version=item
    assert re.fullmatch(r'[\w.\-]+',name)
    path=F/name
    status='saved'
    if not path.exists():
        r=subprocess.run(['curl','--fail','--silent','--show-error','--location','--max-time','35',
                          '--proto','=https','--retry','1',url],capture_output=True)
        if r.returncode: status=r.stderr.decode().strip().splitlines()[-1]
        elif not r.stdout.startswith((b'\x89PNG',b'\xff\xd8\xff',b'GIF8',b'RIFF')):status='No public image returned'
        else:path.write_bytes(r.stdout)
    h=hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ''
    return (path.relative_to(D) if h else '',url,'Patrick Feaster','2026-12-24',version,h,status)
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    rows=list(pool.map(fetch,links))
s=io.StringIO()
w=csv.writer(s,delimiter='\t',lineterminator='\n')
w.writerow('path url author retrieved publication sha256 status'.split())
w.writerows(rows)
(D/'figures.tsv').write_text(s.getvalue())
print(len(rows),'sources;',sum(bool(r[5]) for r in rows),'saved')
