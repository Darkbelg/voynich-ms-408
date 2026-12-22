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
('rovigo-collection.pdf','https://files.core.ac.uk/download/141654993.pdf','Gian Maria Varanini and Reinhold C. Mueller, eds., Firenze University Press via CORE','Ebrei nella Terraferma veneta del Quattrocento (2005), including Vito Rovigo'),
('ret_2014.pdf','https://archiviomemoria.ecomuseovalledeilaghi.it/files/original/f48533f87888e19700cc8427fe4048ef1c16b8f5.pdf','Silvano Maccabelli / Retrospettive, Ecomuseo Valle dei Laghi','2014, pp. 13–14 on grain traffic during Council of Trent'),
('lazise-overview.html','https://www.comune.lazise.vr.it/conoscere-lazise/','Comune di Lazise','Conoscere Lazise, municipal overview'),
]
with ThreadPoolExecutor(4) as pool:
    rows=list(pool.map(sources.fetch,items))
    rows+=list(pool.map(sources.fetch,[a for t in items for a in sources.figures(t)]))
with (root/'first.csv').open('w') as stream:
    writer=csv.writer(stream)
    writer.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
    writer.writerows(rows)
