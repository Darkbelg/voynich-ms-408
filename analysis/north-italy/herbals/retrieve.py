"""Store the source records and the supporting plates from the public library exhibits."""
from pathlib import Path
from urllib.parse import urljoin,urlparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import json,csv,subprocess,re,hashlib,sys
D=Path(__file__).parent
org=D/"originals"
tsv=D/"sources.tsv"
date=datetime.now(timezone.utc).date().isoformat()
P="Biblioteca Universitaria di Pavia"
B="Biblioteca Universitaria di Bologna"
M="Biblioteca Nazionale Marciana, Venice"
F="University of Florence"
I="Internet Culturale, ICCU"
K="Sarah R. Kyle"
A="Marco Ponzi"
w="https://www.internetculturale.it"
ms="oai%3A193.206.197.121%3A18%3AVE0049%3ACSTOR.244.12001"
pa="oai%3Awww.internetculturale.sbn.it%2FTeca%3A20%3ANT0000%3AN%3ACNMD0000292373"
sources=[
 ("marciana.pdf","https://nbm.regione.veneto.it/StampaManoscritto.html?codice=58159","S. Pelusi and E. Ianiro, Nuova Biblioteca Manoscritta","Lat. VI, 59 (=2548). 2020-02-03, 3 pp."),
 ("marciana.html",w+"/jmms/iccuviewer/iccu.jsp?id="+ms,M,"Liber de simplicibus, Internet Culturale viewer shell, VE0049 CSTOR.244.12001"),
 ("marciana.xml",w+"/jmms/magparser?id="+ms+"&teca=marciana&mode=all&fulltext=0",M,"Liber de simplicibus, Internet Culturale image metadata VE0049 CSTOR.244.12001"),
 ("pavia-index.html",w+"/it/950/codici-per-provenienza-e-segnatura",I,"Codici per provenienza e segnatura, under Pavia"),
 ("pavia-viewer.html",w+"/jmms/iccuviewer/iccu.jsp?id="+pa,P,"Aldini 211 viewer shell, CNMD0000292373"),
 ("obbiso.pdf","https://amsdottorato.unibo.it/id/eprint/11790/1/Tesi%20definitiva_Obbiso.pdf","Sara Obbiso, University of Bologna","Botaniche parallele, doctorate 11790, 247 PDF pages"),
 ("bologna.html","https://bub.unibo.it/it/mostre-online/scienza-bellezza-le-orchidee-nei-libri-di-ulisse-aldrovandi/il-metodo-e-lo-studio",B,"Il metodo e lo studio. Transcription Aldrovandi 153 f. 24r"),
 ("pavia.html","https://www.bibliotecauniversitariapavia.it/antichi-erbari/",P,"Gli antichi erbari. Aldini 211"),
 ("firenze-index.html","https://www.sba.unifi.it/p1308.html",F,"Collezioni digitalizzate. MS 106"),
 ("firenze.html","https://improntedigitali.unifi.it/handle/20.500.14381/8790",F,"Codice erbario. MS 106"),
 ("kyle.html","https://www.academia.edu/104334207/A_More_Modern_Order_Virtual_Collaboration_in_the_Roccabonella_Herbal",K,"A More Modern Order. Chapter deposited on Academia.edu"),
 ("ponzi.html","https://medium.com/viridisgreen/a-transcription-and-translation-of-the-so-called-alchemical-herbal-dcb741200488",A,"A transcription and translation of the so-called Alchemical herbal"),
 ("palmese.pdf","https://unitesi.unive.it/retrieve/a40d53e4-7c90-4551-b4ab-8c26b72e76cc/815538-97551.pdf","Michela Palmese, Ca’ Foscari","Gli erbari miniati del tardo Medioevo veneto, 2023–24")
]
for name,url,inst,version in sources[:]:
 if name in ['bologna.html','pavia.html','firenze-index.html']:
  root=name.split('.')[0]
  page=(org/name).read_text()
  for i,s in enumerate(dict.fromkeys(re.findall(r'(?:src|href)="([^"]+\.(?:jpeg|jpg))"',page))):
   if root=='bologna' and not 'unibo.it' in s: continue
   if 'Lineaseparazione' in s: continue
   if 'erbario-alchemico/' in s: dest = "aldrovandi-153-24r" + ("-thumb" if '2d8988d7' in s else '')+".jpg"
   elif root=='pavia': dest=s.split('/')[-1]
   elif 'ms106_' in s: dest="firenze-106-thumbnail.jpg"
   else: dest=f'{root}-{i:02}.jpg'
   sources.append((root+'/'+dest,urljoin(url,s),inst,version.split('.')[0] + ', accompanying image, '+s.split('/')[-1]))
def saveitem(item):
 name,url,inst,version=item
 file=org/name
 err=""
 file.parent.mkdir(exist_ok=True,parents=True)
 if not file.exists():
  try:
   result=subprocess.run(['curl','-sSfL','--max-time','60',url],capture_output=True,timeout=67)
   err=result.stderr.decode(errors="replace").strip().replace('\n',' ') if result.returncode else ''
   if not err:
    b=result.stdout
    if name.endswith(('.jpg','.jpeg')) and not b.startswith((b'\xff\xd8',b'\x89PNG',b'RIFF')): err='response not an image'
    elif name.endswith('.pdf') and not b.startswith(b'%PDF'): err='response not a PDF'
    elif len(b)==0: err='empty response'
    else: file.write_bytes(b)
  except Exception as e: err=str(e)
 exists=file.exists()
 print(name,file.stat().st_size if exists else err,flush=True)
 return (str(file.relative_to(D)) if exists else 'missing/'+name,url,inst,date,version,hashlib.sha256(file.read_bytes()).hexdigest() if exists else '',err)
def retrieve(items):
 if tsv.exists():
  with tsv.open() as f:
   prior={row[0].split('/',1)[1]:row for row in list(csv.reader(f,delimiter='\t'))[1:]}
 else: prior={}
 with ThreadPoolExecutor(4) as pool:
  for k,row in zip(items,pool.map(saveitem,items)):
   prior[k[0]]=row
 with tsv.open('w') as f:
  t=csv.writer(f,delimiter='\t',lineterminator='\n')
  t.writerow(['path','url','author_institution','retrieved_utc','version_or_scope','sha256','error'])
  t.writerows(prior.values())
if __name__=='__main__': retrieve(sources)
