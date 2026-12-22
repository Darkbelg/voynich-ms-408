"""Archive full source bytes and article illustrations. Only fetch missing files."""
import csv,hashlib,html,re,subprocess
from pathlib import Path
from urllib.parse import urljoin,urlparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
root=Path(__file__).resolve().parent
agency='Ministero della Cultura, Direzione regionale Musei Lombardia'
region='Regione Lombardia, SIRBeC, M. E. Tonali, Nadia Marino and Valentina Nava'
base='https://museilombardia.cultura.gov.it/'
cei='https://chieseitaliane.chiesacattolica.it/chieseitaliane/'
church='Conferenza Episcopale Italiana, Diocesi di Verona'
items=[
('garda-early.pdf','https://press.uchicago.edu/books/hoc/HOC_V3_Pt1/HOC_VOLUME3_Part1_chapter35.pdf','University of Chicago Press','History of Cartography, vol. 3, pt 1, ch. 35, fig. 35.16'),
('forum.html','https://www.voynich.ninja/archive/index.php/thread-3643-41.html','Voynich Ninja contributors','15thc perception on swallowtail merlons, archive p. 41'),
('keller.pdf','https://www.zobodat.at/pdf/VeroeffFerd_74_0085-0111.pdf','Andreas Stolzenberg, Tiroler Landesmuseum Ferdinandeum via ZOBODAT','Ansichten vom Gardasee, vol. 74, pp. 85-111, Carl Urban Keller 1822'),
('alto-garda.pdf','https://static.museoaltogarda.it/news/180/documents/20200510121202.pdf','MAG Museo Alto Garda','Paesaggi del Sommolago, file dated 2020-05-10'),
('rocca-riva.html','https://www.cultura.trentino.it/Luoghi/Tutti-i-luoghi-della-cultura/Castelli/Rocca-di-Riva','Trentino Cultura, Provincia autonoma di Trento','Rocca di Riva'),
('toblino.html','https://www.cultura.trentino.it/Luoghi/Tutti-i-luoghi-della-cultura/Castelli/Castel-Toblino','Trentino Cultura, Provincia autonoma di Trento','Castel Toblino'),
('toblino-castle.html','https://www.casteltoblino.it/storia','Castel Toblino','Storia'),
('toblino-archive.html','https://archiviomemoria.ecomuseovalledeilaghi.it/s/archivio/item/6004','Ecomuseo Valle dei Laghi','item 6004'),
('toblino-paper.pdf','https://archiviomemoria.ecomuseovalledeilaghi.it/files/original/b558b62fe2aa0633b4e865c83ca194ad1633af4e.pdf','Ecomuseo Valle dei Laghi','Retrospettive'),
('civitas.pdf','https://www.bancapts.it/media/17842/civitas-athesina-ottobre-2020.pdf','Cassa di Trento','Civitas Athesina, October 2020'),
('trient.html','https://commons.wikimedia.org/wiki/File:Albrecht_D%C3%BCrer_-_Ansicht_von_Trient_vom_Norden_2.jpg','Albrecht Dürer, Wikimedia Commons','View of Trento, north, file page'),
('malcesine.html','https://www.comunemalcesine.it/cultura-e-storia-il-castello-scaligero','Comune di Malcesine','Il castello scaligero'),
('riva.html','https://www.comune.rivadelgarda.tn.it/Vivere-il-comune/Luoghi/Torre-Apponale','Comune di Riva del Garda','Torre Apponale'),
('lazise-places.html','https://www.comune.lazise.vr.it/vivere-il-comune/territorio/frazioni/','Comune di Lazise','Frazioni'),
('lazise-town.html','https://www.comune.lazise.vr.it/vivere-il-comune/territorio/lazise-splendore-millenario/','Comune di Lazise','Lazise, splendore millenario'),
('mincio.html','https://www.parcodelmincio.it/pun_dettaglio.php?id_pun=1502','Parco del Mincio','Ponte di San Giorgio'),
('mantova.pdf','https://re.public.polimi.it/retrieve/e0c31c0b-f3a9-4599-e053-1705fe0aef77/ARCHITETTURA%20A%20MANTOVA.pdf','Politecnico di Milano','Architettura a Mantova'),
('gonzaga.html','https://www.lombardiabeniculturali.it/architetture/schede/MN360-00997/','Regione Lombardia, SIRBeC','MN360-00997'),
('ponte.pdf','https://www.italianostra.org/wp-content/uploads/Scheda-Ponte-Visconteo.pdf','Italia Nostra','Il Ponte Visconteo di Valeggio sul Mincio'),
('murata/wall.jpg','https://fortezzabellinzona.ch/wp-content/uploads/2022/10/fortezza_bellinzona_murata_mobile_new.jpg?id=29101','Fortezza Bellinzona','Murata cover photograph'),
('church-record.html',cei+'centrocca.jsp?sercd=17680',church,'Record 17680, central frame'),
*[('church/view%d.jpg'%i,cei+'VisualizzaImmagine.do?mode=B&sercd=17680&cod_dio=763&progr='+str(i),church,'Record 17680, photo %d'%i) for i in range(1,6)],
('murata.html','https://fortezzabellinzona.ch/en/discover-la-murata/','Fortezza Bellinzona','The bulwark'),
('ticino.pdf','https://data.geo.admin.ch/ch.babs.kulturgueter/PDF/kgs_05270_gsk-i.pdf','Swiss inventory of cultural property, GSK','KGS 05270'),
('verona.html','https://museodicastelvecchio.comune.verona.it/nqcontent.cfm?a_id=43066','Comune di Verona, Museo di Castelvecchio','Il castello, 43066'),
('pelling.html','https://ciphermysteries.com/2010/05/19/is-the-nine-rosette-sea-side-castle-nice','Nick Pelling, Cipher Mysteries','2010-05-19'),
('greppi.html','https://www.lombardiabeniculturali.it/opere-arte/schede/LC200-00469/','Alessandro Greppi, Regione Lombardia','SIRBeC LC200-00469'),
('gerola.pdf','https://bollettinodarte.cultura.gov.it/wp-content/uploads/Importer/1370959450721_06_-_Gerola_464.pdf','Giuseppe Gerola, Bollettino d’Arte','Il restauro del Buon Consiglio'),
('church.html','https://chieseitaliane.chiesacattolica.it/chieseitaliane/AccessoEsterno.do?code=17680&mode=guest&type=auto','Conferenza Episcopale Italiana, Diocesi di Verona','Chiesa di Santa Maria della Neve, 17680'),
('guide.pdf',base+'wp-content/uploads/2025/10/Libretto_Castello_Scaligero_03.pdf',agency,'Italian visitor guide, file 03'),
('commons.html','https://commons.wikimedia.org/wiki/File:Durer-Castel-Buonconsiglio.jpg','Wikimedia Commons contributors','File page with image history'),
('lazise-fort.html','https://www.visitveronagarda.it/it/pois/castello-scaligero-porta-del-lion','Visit Verona Garda','Castello Scaligero'),
('museum.html',base+'en/museums/rocca-scaligera-di-sirmione/',agency,'undated'),
('plan.pdf',base+'wp-content/uploads/2020/06/PLANIMETRIA_CASTELLO_07_07_2020.pdf',agency,'07 July 2020 in filename'),
('sirbec.html','https://www.lombardiabeniculturali.it/architetture/schede/4m010-00313/',region,'4m010-00313, updated 2016'),
('almagia.jpg','https://avodaf.files.wordpress.com/2018/05/carta-del-territorio-veronese.jpg','Anonymous, via AVODAF','Carta Almagià, 15th c., reproduction hosted 2018'),
('imcos.pdf','https://www.imcos.org/wp-content/uploads/2016/10/Imcos99_Winter2004_web.pdf','Marcus Perini, International Map Collectors’ Society','IMCoS Journal 99, Winter 2004'),
('durer.jpg','https://upload.wikimedia.org/wikipedia/commons/7/7e/Durer-Castel-Buonconsiglio.jpg','Albrecht Dürer, British Museum via Wikimedia Commons','1895,0915.975, file dated 2020-08-21'),
('british.html','https://www.britishmuseum.org/collection/object/P_1895-0915-975','British Museum','1895,0915.975'),
('trento.html','https://www.comune.trento.it/Vivere-il-Comune/Luoghi/Castello-del-Buonconsiglio','Comune di Trento','Castello del Buonconsiglio'),
('lazise.html','https://www.comune.lazise.vr.it/vivere-il-comune/territorio/storia-del-comune/','Comune di Lazise','Storia del Comune, 2024-04-09'),
('malia.pdf','https://raw.githubusercontent.com/AlejoMalia/voynich/11fd4f3d9cc6400b340971f88e6abe4232f52ea1/papers/Regiomontanus%20and%20the%20automaton%20that%20dictated%20the%20Voynich.pdf','Alejo Malia','v0.6 11fd4f3d9cc6400b340971f88e6abe4232f52ea1'),
]
def fetch(t):
    name,url,who,version=t
    f=root/'originals'/name
    f.parent.mkdir(exist_ok=True,parents=True)
    if not f.exists():
        r=subprocess.run(['curl','-sSLf','--max-time','42','--connect-timeout','12',url],capture_output=True)
        if r.returncode or not r.stdout or (not name.endswith('.html') and b'<html' in r.stdout[:600].lower()):
            print('miss',name,url,r.stderr[:90],flush=True)
            return ['originals/'+name,url,who,version,datetime.now(timezone.utc).date(),'unavailable',r.stderr.decode().strip() or 'empty or HTML instead of media']
        f.write_bytes(r.stdout)
        print(name,len(r.stdout),flush=True)
    return ['originals/'+name,url,who,version,datetime.fromtimestamp(f.stat().st_mtime,timezone.utc).date(),hashlib.sha256(f.read_bytes()).hexdigest(),'']
def figures(t):
    name,url,who,version=t
    f=root/'originals'/name
    if not f.exists() or not name.endswith('.html'): return []
    if name in ('commons.html','church-record.html'): return []  # full illustrations stored separately
    src=html.unescape(f.read_text(errors='replace'))
    if name=='pelling.html': src=src.split('id="comments"')[0]
    urls=[]
    for a in re.findall(r'(?:href|src|data-src|content|data-image|data-original)\s*=\s*["\']([^"\']+?)["\']',src,flags=re.I):
        if not re.search(r'\.(?:png|jpe?g|webp|gif)(?:\?.*)?$',a,re.I): continue
        u=urljoin(url,a)
        if name=='trient.html' and ('upload.wikimedia.org/wikipedia/commons/' not in u or 'Norden_2.jpg' not in u or '/thumb/' in u): continue
        if name=='toblino-castle.html' and 'wixstatic.com/media' not in u: continue
        if name=='trient.html': u=u.split('?')[0]
        if name=='mincio.html' and not any(w in u for w in ('19219_','19220_')): continue
        if name=='pelling.html' and ('/2010/05/' not in u or not u.startswith('https')): continue
        if name=='verona.html' and 'Castello_esterno' not in u: continue
        if name=='murata.html': continue
        if name=='museum.html' and '/uploads/' not in u: continue
        if name in ('sirbec.html','greppi.html','gonzaga.html') and '/immagini/' not in u: continue
        if u not in urls: urls.append(u)
    def label(u):
        basename=urlparse(u).path.split('/')[-1][-223:]
        prefix=''
        if name in ('sirbec.html','greppi.html','gonzaga.html'): prefix=u.split('/immagini/')[1][:4]+'-'
        if name=='toblino-archive.html' and '/files/' in u and '/square/' not in u: prefix=u.split('/files/')[1].split('/')[0]+'-'
        if name=='toblino-castle.html' and '/fill/w_' in u and '/fill/w_32%' not in u: prefix=hashlib.sha256(u.encode()).hexdigest()[:9]+'-'
        if name=='mincio.html' and 'tmpFoto' in u: prefix='thumb-'
        return f.stem+'/'+prefix+basename
    return [(label(u),u,who,version) for u in urls]
if __name__=='__main__':
    with ThreadPoolExecutor(5) as pool:
        rows=list(pool.map(fetch,items))
        rows+=list(pool.map(fetch,[a for t in items for a in figures(t)]))
    for duplicate in sorted((root/'originals').glob('*/*')):
        if not duplicate.is_file(): continue
        key=str(duplicate.relative_to(root))
        if any(r[0]==key for r in rows): continue
        sha=hashlib.sha256(duplicate.read_bytes()).hexdigest()
        match=next((r for r in rows if r[5]==sha),None)
        if match: rows.append([key,*match[1:4],datetime.fromtimestamp(duplicate.stat().st_mtime,timezone.utc).date(),sha,'Additional copy with alternate filename'])
    with (root/'sources.csv').open('w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
        writer.writerows(rows)
