from retrieve import *
from xml.etree import ElementTree as ET
def iccu(name,inst):
 root=ET.parse(org/(name+'.xml'))
 out=[]
 for p in root.findall('.//{*}page'):
  out.append((name+'/'+('%04d'%(int(p.attrib['idx'])+1))+'.jpg',w+'/jmms/'+p.attrib['src'],inst,'Internet Culturale, '+name+' XML, '+p.attrib['name']))
 return out
if __name__=='__main__':
 sources=[
 ('pavia.xml',w+'/jmms/magparser?id='+pa+'&teca=MagTeca+-+ICCU&mode=all&fulltext=0',P,'Aldini 211 Internet Culturale image metadata'),
 ('firenze-manifest.json','https://improntedigitali.unifi.it/server/iiif/09271ca9-59a8-47ca-8acf-537ef347f7b0/manifest',F,'MS 106 IIIF manifest'),
 ('firenze-api.json','https://improntedigitali.unifi.it/server/api/core/items/09271ca9-59a8-47ca-8acf-537ef347f7b0',F,'MS 106 item metadata'),
 ('wagner.pdf','https://freidok.uni-freiburg.de/fedora/objects/freidok:2936/datastreams/FILE1/content','Eva Wagner, Universität Freiburg','FreiDok 2936, dissertation'),
 ('wagner.html','https://freidok.uni-freiburg.de/data/2936','Eva Wagner, Universität Freiburg','FreiDok 2936, dissertation record')]
 sources.extend([iccu('marciana',M)[i] for i in (0,44,80,81)])
 retrieve(sources)
