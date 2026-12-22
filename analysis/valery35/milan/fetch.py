"""Archive only manuscript Vat.lat.3163 and article PMCID 1033926 from their saved manifests."""
from pathlib import Path
import re, json, time, subprocess, sys
here = Path(__file__).parent
src = here/'originals'
def entries():
    canvases = json.loads((src/'vatlat3163.json').read_text())['sequences'][0]['canvases']
    pages = re.findall(r'<img class="graphic" src="([^"]*)" [^>]+alt="(\d+)">',(src/'pmc1033926.html').read_text())
    assert len(pages)==15 and len(canvases)==193
    for url, p in sorted(pages,key=lambda row:row[1] not in ('178','179')):
        assert url.startswith('https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1963/1033926/')
        yield 'PMC1033926/'+p+'.png',url,'p. '+p
    for n,c in sorted(enumerate(canvases,1),key=lambda row:row[0] not in (9,10,11,12,13,14,117,171)):
        url=c['images'][0]['resource']['service']['@id']+'/full/full/0/default.jpg'
        assert url.startswith('https://digi.vatlib.it/iiifimage/MSS_Vat.lat.3163/')
        yield f'Vat.lat.3163/{n:04}.jpg',url,c['label']
if __name__=='__main__':
    for fn,url,where in entries():
        if not fn.startswith(sys.argv[1]):continue
        path = src/fn
        if path.exists(): continue
        r = subprocess.run(['curl','-LsSf','--max-time','20',url],capture_output=True)
        if r.returncode==0 and r.stdout.startswith((b'\xff\xd8',b'\x89PNG')):
            path.write_bytes(r.stdout)
            print(fn,len(r.stdout),flush=True)
        else:
            print(fn,r.stderr,r.stdout[:60],flush=True)
        time.sleep(0.45)
