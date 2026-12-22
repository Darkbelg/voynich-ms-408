"""Rebuild the local source register from this dated collection."""
from pathlib import Path
from hashlib import sha256
from fetch import images
from PIL import Image
institution="Universitat de València, Biblioteca Històrica, BH Ms. 838"
rows=[]
def record(p,url,version,inst=institution):
    p=Path(p)
    rows.append([str(p),url,inst,"2026-12-19",version,sha256(p.read_bytes()).hexdigest()])
for p,url in images():
    with Image.open(p) as im: im.verify()
    record(p,url,"Somni "+url.split('/')[-1].split('.')[0]+" at "+str(im.width)+" px wide")
    if p.stem in ('f2v','f3v','f20v'):
        hi=p.with_name(p.stem+'-3200.jpg')
        record(hi,url.replace(str(im.width)+'&CVT','3200&CVT'),"Somni "+url.split('/')[-1].split('.')[0]+" at 3200 px wide")
for name,suffix in [('view','&div=8'),('mosaic1','&div=8&format=mosaic&mini=1&mend=60'),('mosaic2','&div=68&format=mosaic&mini=61&mend=86'),('index1','&format=mosaic&mini=1&mend=60'),('index2','&format=mosaic&mini=61&mend=86')]:
    record('originals/'+name+'.html','https://weblioteca.uv.es/cgi/view.pl?source=uv_ms_0838'+suffix,'Somni Espill v12')
record('originals/alim-553.xml','https://alim-admin.unisi.it/download_transcription?id=553','TEI level 0, record 553, dated 2005-06-04, citing Michael Hanly 1996','ALIM, Università di Siena, export by Antonio Corvino')
record('originals/sciencia.html','https://www.sciencia.cat/scienciacat-db/cercador.htm?bib=4782','bib4782, record for 1997 facsimile','Sciència.cat DB, Universitat de Barcelona')
record('originals/dialogi-4-40.html','https://monumenta.ch/latein/text.php?hide_apparatus=1&inframe=1&level=4&links=1&rumpfid=Gregorius+Magnus%2C+Dialogi%2C+4%2C+++40&tabelle=Gregorius_Magnus','Dialogi IV.40, chapter in Latin and Greek, web text, version unspecified','Gregory the Great, Monumenta.ch')
record('originals/synopsis.pdf','https://upload.wikimedia.org/wikipedia/commons/1/17/Synopsis_eorum%2C_quae_de_balneis%2C_aliisq%28ue%29_miraculis_Puteolanis_scripta_sunt_%28IA_synopsiseorumqua00lomb%29.pdf','Venice 1566, Internet Archive synopsiseorumqua00lomb, PDF dated 2011-11-02','Giovanni Francesco Lombardo, Internet Archive via Wikimedia Commons')
assert {r[0] for r in rows}=={str(p) for p in Path("originals").iterdir()}
Path("sources.tsv").write_text("path\turl\tinstitution\tretrieved\tversion\tsha256\n"+''.join('\t'.join(r)+'\n' for r in rows))
