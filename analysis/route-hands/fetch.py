from pathlib import Path
import concurrent.futures as cf, subprocess, re, hashlib, csv,urllib.parse as u
root=Path(__file__).resolve().parent
def get(job):
    name,url,who=job
    p=root/name
    p.parent.mkdir(parents=True,exist_ok=True)
    if not p.exists():
        r=subprocess.run(['curl','-sSLf','--max-time','35','--retry','1',url,'-o',str(p)+'.tmp'],capture_output=True)
        if r.returncode:return [name,url,who,'2026-12-17',r.stderr.decode().strip()[:90]]
        Path(str(p)+'.tmp').rename(p)
    return [name,url,who,'2026-12-17',hashlib.sha256(p.read_bytes()).hexdigest()]
def batch(jobs,log):
    with cf.ThreadPoolExecutor(5) as pool:
        rows=list(pool.map(get,jobs))
    with open(root/log,'w') as f:
        wr=csv.writer(f);wr.writerow(['local','original','source','downloaded','sha256_or_error']);wr.writerows(rows)
    print(len(rows),[r[0] for r in rows if not re.fullmatch('[a-f0-9]{64}',r[-1])][:10])
def imgs(p):return re.findall(r'<img\b[^>]*?\bsrc\s*=\s*["\']([^"\']+)["\']', (root/p).read_text(errors='replace'),re.I)
if __name__=='__main__':
    base='https://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/'
    who='Museo Galileo, Michael of Rhodes'
    gal=[('sources/index-online.html',base+'index.html',who),('sources/page_92a.html',base+'page_92a.html',who),('sources/pop.html',base+'pop/092a_o.html',who),('sources/michael/images/092a_o.jpg',base+'images/092a_o.jpg',who)]
    for s in ['flanders','alexandria','beirut']:
        gal.append(('sources/michael/journey/'+s+'.html',u.urljoin(base,'../journey/'+s+'.html'),who))
    get(gal[3])
    for p in re.findall('href="(page_[^"]+.html)"',(root/gal[0][0]).read_text()):
        gal.append(('sources/michael/'+p,base+p,who))
    batch(gal,'voyages.csv')
    fs=set()
    for path,url,w in gal:
        if not (root/path).exists() or 'sources/michael/' not in path or '.html' not in path:continue
        for src in imgs(path):
            if src.startswith('images/') and '_small' in src: 
                fs.add(src);fs.add(src.replace('_small.png','.jpg'))
    batch([('sources/michael/'+s,base+s,who) for s in sorted(fs)],'pages.csv')
    who='René Zandbergen'
    base='https://www.voynich.nu/'
    links=sorted(set(x for x in imgs('sources/writing.html') if x.startswith('img/')))
    batch([('sources/writing.html',base+'writing.html',who)]+[('sources/'+s,base+s,who) for s in links],'zandbergen.csv')
