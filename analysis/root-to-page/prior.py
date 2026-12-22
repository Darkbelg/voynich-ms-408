from gallery import *
prior=json.load(open('../bouchard-overlap/originals/research/2026-11-18-renvois-entre-plantes/catalogue/RENVOIS.json'))['liens']
if __name__=='__main__':
 ids=[]
 for t in prior:
  a=str(t['fragment']);b=t['plante'];print(a,b,t['classe'],data[codes[a]]['folio'])
  for code,v in data.items():
   if v['folio']==b:ids.extend([a,v['id']])
 for i in range(0,len(ids),18):sheet(ids[i:i+18],'set'+str(i//18)+'.jpg',250,334,6)
