"""Write inventory and download missing original publications and their images."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv,runpy
archive=runpy.run_path('../../foldout-castle/sources.py')
archive['fetch'].__globals__['root']=Path.cwd()
items=[
 ('atti.pdf','https://www.aaslvr.it/wp-content/uploads/2017/04/atti-e-memorie-AASLVR-2012-13-2013-14.pdf','Accademia di Agricoltura Scienze e Lettere di Verona','Atti e Memorie CLXXXVI, 2015. Ettore Curi, pp. 55–66'),
 ('acque.pdf','https://geologodaldegan.it/wp-content/uploads/2021/06/4-Testo-acque-calde-Museo.pdf','E. Castellaccio and R. Zorzin (eds.), Museo Civico di Storia Naturale di Verona','Acque calde e geotermia della provincia di Verona, 2012'),
 ('sirmione.pdf','https://visitsirmione.com/wp-content/uploads/2019/11/OPUSCOLO_SIRMIONE_GEOLOGICA.pdf','Pro Loco di Sirmione and Liceo Bagatta di Desenzano','Sirmione geologica, AS 2018–2019'),
 ('laghi.html','https://www.villadeicedri.com/ita/laghi.php','Villa dei Cedri, Colà di Lazise','Laghi termali, undated'),
 ('danzi.pdf','https://www.unige.ch/lettres/roman/application/files/6416/3090/9365/BHR_78_12016IbagnidiCaldiero.pdf','Massimo Danzi via Université de Genève','Review, Bibliothèque d’Humanisme et Renaissance 78/1, 2016, pp. 229–230')
]
with ThreadPoolExecutor(5) as pool:
 rows=list(pool.map(archive['fetch'],items))
 rows+=list(pool.map(archive['fetch'],[f for t in items for f in archive['figures'](t)]))
with open('sources.csv','w') as stream:
 w=csv.writer(stream)
 w.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
 w.writerows(rows)
