"""Preserve original bytes for the contextual sources, including figures."""
import sys
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(root.parent/'foldout-castle'))
import sources
sources.root=root
items=[
('padua.html','https://mostre.cab.unipd.it/illustrazione-botanica/it/16/de-herbarum-virtutibus.html','Università di Padova, Biblioteca dell’Orto Botanico','De herbarum virtutibus, 2018-07-30'),
('lupo.pdf','https://heyjoe.fbk.eu/index.php/sttrar/article/download/974/974/975','Michelangelo Lupo / Studi trentini di scienze storiche, via HeyJoe','59/2 (1980), pp. 229–235'),
('plebani.pdf','https://bibliotecanazionalemarciana.cultura.gov.it/sites/default/files/pagine/rossi-2013-3.pdf','Tiziana Plebani, Biblioteca Nazionale Marciana','Saperi d’erbe e di biblioteca, in Giornata di studio, 2013, section at pp. 118–125'),
('plebani-new.pdf','https://bibliotecanazionalemarciana.cultura.gov.it/wp-content/uploads/2026/01/Giornata-di-studio-Rossi-Minutelli-2013.pdf','Tiziana Plebani, Biblioteca Nazionale Marciana','New host of Giornata di studio, 2013, section at pp. 118–125'),
]
with ThreadPoolExecutor(4) as pool:
    rows=list(pool.map(sources.fetch,items))
    rows+=list(pool.map(sources.fetch,[a for t in items for a in sources.figures(t)]))
    import re
    from urllib.parse import urljoin
    t=items[0]
    content=(root/'originals/padua.html').read_text()
    gallery=re.findall(r'"(?:image|thumb)": "(.*?)"', content)+re.findall(r'src="(.*?getImage[^"]*)"',content)
    rows+=list(pool.map(sources.fetch,[("padua/"+a.split("/")[-1],urljoin(t[1],a),t[2],t[3]) for a in gallery if len(a)<110]))
with (root/'parallel.csv').open('w') as stream:
    writer=csv.writer(stream)
    writer.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
    writer.writerows(rows)
