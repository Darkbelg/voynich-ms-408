from retrieve import *
O="Sara Obbiso, University of Bologna"
r='https://framelab.unibo.it/omeka/s/botanicheparallele'
extra=[('wagner-study.pdf','https://freidok.uni-freiburg.de/files/2936/ETC8E6ksNFx7t_Bv/Diss_Eva_Wagner.pdf','Eva-Maria Wagner, Universität Freiburg','FreiDok 2936, 2006'),
 ('bologna-prototype.html',r,O,'Botaniche parallele project landing page'),
 ('bologna-fonds.html','https://historica.unibo.it/cris/fonds/fonds02019',B,'Aldrovandi digitization collection landing page, viewer shell'),
 ('bologna-query.json','https://historica.unibo.it/server/api/discover/search/objects?query=erbario%20alchemico',B,'AMSHistorica digital catalogue search for erbario alchemico'),
 ('bologna/ulisse.jpg','https://upload.wikimedia.org/wikipedia/commons/0/03/Ulisse_Aldrovandi00.jpg','Wikimedia Commons','Botaniche parallele homepage plate'),
 ('bologna-index.html',r+'/item',O,'Botaniche parallele, catalogue index'),
 ('bologna-testatoris.html',r+'/index/search?fulltext_search=Testatoris',O,'Botaniche parallele, query Testatoris'),
 ('bologna-153.html',r+'/index/search?fulltext_search=153',O,'Botaniche parallele, query 153')]
if __name__=='__main__':
 for obj in extra: saveitem(obj)
from html import unescape
def find_help():
 records=[('bologna-item-%d.html'%i,r+'/item/%d'%i,O,'Botaniche parallele, record %d'%i) for i in [25,29,31]]
 for item in records:
  if not (org/item[0]).exists(): saveitem(item)
 urls={}
 for p in (org/'bologna-index.html',org/'bologna-153.html',*(org/k[0] for k in records)):
  if not p.exists(): continue
  for url in re.findall(r'(?:src|href)="(https://framelab.unibo.it/omeka/files/[^"]+)"',unescape(p.read_text())):
   urls[url]='bologna/omeka-'+url.split('/')[-2]+'-'+url.split('/')[-1]
 return records+[(fp,url,O,'Botaniche parallele catalogue image') for url,fp in urls.items()]
if __name__=='__main__':
 for obj in find_help():saveitem(obj)
iccu="https://manus.iccu.sbn.it/risultati-ricerca-manoscritti/-/manus-search/detail/647115"
extra.extend([("bologna-manus.html",iccu,"ICCU, Manus Online","BUB Aldrovandi 153, record 647115"), ("bologna-historica.html","https://historica.unibo.it/handle/20.500.14008/78709",B,"Catalogue entry adjacent to MS 152, 20.500.14008/78709, exploratory check")])
