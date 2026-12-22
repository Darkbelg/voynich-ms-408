"""Records and historic views for the follow-up on fire and the tower."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv, html, re, sys
from urllib.parse import urlparse, unquote, urljoin
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent))
import sources
sources.root=root
commons='https://commons.wikimedia.org/wiki/'
provider='MAG Museo Alto Garda, via Wikimedia Commons'
pred="Predella_dell%27altare_maggiore_di_San_Rocco_con_l%27immagine_di_Riva,_1614,_MAG"
departure="La_partenza_del_Generale_Vend%C3%B4me_da_Riva,_sec_XVIII,_olio_su_tela,_MAG"
items=[
('predella.html',commons+'File:'+pred+'.jpg',provider,'1614, altarpiece from San Rocco'),
('predella-detail.html',commons+'File:'+pred+'_(dettaglio).jpg',provider,'1614, detail of altarpiece from San Rocco'),
('departure.html',commons+'File:'+departure+'.jpg',provider,'18th c., departure of Vendôme'),
('vendome.html','https://it.wikipedia.org/wiki/La_partenza_delle_truppe_del_generale_Vend%C3%B4me','Italian Wikipedia contributors','La partenza delle truppe del generale Vendôme'),
('collection.html',commons+'Category:La_partenza_delle_truppe_del_generale_Vend%C3%B4me',provider,'Vendôme, paintings and details'),
('padenghe.html','https://www.lombardiabeniculturali.it/architetture/schede/4m010-00219/','Lombardia Beni Culturali','SIRBeC 4m010-00219'),
('greppi.html','https://www.lombardiabeniculturali.it/opere-arte/schede/LC200-00464/','Alessandro Greppi, Lombardia Beni Culturali','SIRBeC LC200-00464'),
('polimi.pdf','https://re.public.polimi.it/retrieve/e0c31c0c-15a4-4599-e053-1705fe0aef77/Dal%20restauro%20alla%20conservazione%20programmata%20il%20caso%20dei%20castelli%20recetto%20del%20Garda%20Bresciano.pdf','Politecnico di Milano','Castelli recetto del Garda Bresciano'),
]
def linked(t):
    name,url,who,what=t
    f=root/'originals'/name
    if not f.is_file() or not name.endswith('html'): return []
    src=html.unescape(f.read_text(errors='replace'))
    out={}
    for link in re.findall(r"""(?:href|src)=["']([^"']+)["']""",src):
        u=urljoin(url,link).split('?')[0]
        if not u.lower().endswith(('.jpg','.jpeg','.png')):continue
        if name in ('padenghe.html','greppi.html') and '/immagini/' in u:
            p=Path(urlparse(u).path)
            out[u]=(name[:-5]+'/'+u.split('/immagini/')[1][:4]+'-'+p.name,u,who,what)
        if name=='collection.html' and '/wiki/File:' in u and 'Vend' in u and u not in out:
            index=3 if u==items[2][1] else (2 if '_(dettaglio)' in u else len(out)+2)
            out[u]=('gallery/record%02d.html'%index,u,who,what)
        if 'wiki/File:' in url and 'upload.wikimedia.org/wikipedia/commons/' in u and '/thumb/' not in u:
            if not ('Vend' in u or 'Riva' in u or 'MAG' in u):continue
            out[u]=(name[:-5]+'.jpg',u,who,what)
    return list(out.values())
if __name__=='__main__':
    rows=[]; seen=set()
    with ThreadPoolExecutor(1) as pool:
        todo=items
        while todo:
            todo=[t for t in todo if t[0] not in seen]
            seen.update(t[0] for t in todo)
            for record in pool.map(sources.fetch,todo):
                if record[0].startswith(('originals/predella','originals/departure')):
                    record[2]='Niccolò Caranti, photo, CC BY-SA 4.0, '+provider
                rows.append(record)
            todo=[u for t in todo for u in linked(t)]
    with (root/'sources.csv').open('w') as stream:
        w=csv.writer(stream)
        w.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
        w.writerows(rows)
