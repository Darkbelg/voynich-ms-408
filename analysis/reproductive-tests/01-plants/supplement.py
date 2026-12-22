from pathlib import Path
import os,hashlib,csv,re
os.chdir(Path(__file__).parent)
def read(p):return list(csv.DictReader(open(p)))
def write(p,rows):
 with open(p,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
s=[r for r in read('sources.csv') if not r['id'].startswith('supp-')]
def reg(f,who,what,url):
 p='originals/'+f
 s.append(dict(id='supp-'+f,path=p,creator=who,locator=what,url=url,retrieved='2026-12-18',sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest(),via=''))
reg('rhs.html','Royal Horticultural Society','Botanical details, Potentially harmful','https://www.rhs.org.uk/plants/7403/fritillaria-meleagris/details')
for u in sorted(set(re.findall(r'src="(https://apps.rhs.org.uk/plantselectorimages/detail/[^"]+)"',Path('originals/rhs.html').read_text()))):
 reg(u.split('/')[-1],'RHS, credits in rhs.html','Fritillaria meleagris gallery',u)
reg('vienna.pdf','Vetmeduni Vienna','2022, p. 1 Vinca. Excluded as veterinary, not evidence of human part hazard','https://www.vetmeduni.ac.at/fileadmin/v/oeuk/Magazin/2022/TippsFuersTier_Giftpflanzen.pdf')
write('sources.csv',s)
c=read('coverage.csv')
for r in c:
 if r['row']=='117':r['readers']='A B C D'
 if r['row']=='337':r['readers']='C D'
write('coverage.csv',c)
