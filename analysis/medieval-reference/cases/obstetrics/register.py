from pathlib import Path
import hashlib
w='Wellcome Collection, London'
base='https://api.wellcomecollection.org/catalogue/v2/works'
ii='https://iiif.wellcomecollection.org/'
m={'search.json':(base+'?query=MS.49&include=identifiers,images,items&pageSize=8',w,'v2 results, first object af6d7sm2'),
'catalogue.json':(base+'/af6d7sm2?include=production,identifiers,notes,items,languages',w,'v2 work af6d7sm2, description section III'),
'manifest.json':(ii+'presentation/v2/b19684915',w,'IIIF v2 b19684915, 154 canvases'),
'MS49.pdf':(ii+'pdf/b19684915',w,'b19684915 PDF 1.3, 155 pages including title'),
'vfl.pdf':('https://cdn.ymaws.com/rsa.site-ym.com/resource/resmgr/announcements/newsletter_no.4_small.pdf','Ruth Evans, News from the Vatican Film Library','No. 4, August 2011, pp. 5–6'),
'cima39.pdf':('https://www.omifacsimiles.com/brochures/cima39.pdf','Almuth Seebohm, Edition Lengenfelder','Codices illuminati medii aevi 39 (1995), booklet, especially pp. 7–8, 37–39'),
'nombre.pdf':('https://resolver.kb.nl/resolve?urn=MMKB06%3A000001904%3Apdf','W. E. van Wijk, via KB','Le nombre d’or, Nijhoff, 1936, p. 37')}
for i,f in zip([78,79,80,90,93],['37v','38r','38v','43v','45r']):
 m[f'{i:04}.jpg']=(ii+f'image/b19684915_ms_49_{i:04}.JP2/full/full/0/default.jpg',w,f'b19684915, canvas {i}, f. {f}, JPEG 5941 × 7127')
with open('sources.tsv','w') as fp:
 print('path\turl\tinstitution\tretrieved\tversion\tsha256',file=fp)
 for name,(u,a,v) in m.items():
  p=Path('originals')/name
  print(p,u,a,'2026-12-19',v,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\t',file=fp)
