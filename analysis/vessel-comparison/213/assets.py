from pathlib import Path
import re,csv,subprocess,concurrent.futures,urllib.parse
sources=dict(csv.reader(open('urls.tsv'),delimiter='\t'))
seen=set(sources.values())
for file,url in list(sources.items()):
 if file not in ['seal.html','cleft.html','morgan.html','prune.html']:continue
 for image in re.findall(r'<img\b[^>]*?\bsrc=["\']([^"\']+)',Path('originals',file).read_text(),re.I):
  if not re.search('Polygonatum|graftingcleft|m232',image,re.I):continue
  link=urllib.parse.urljoin('https://ica.themorgan.org/' if file in ['morgan.html','prune.html'] else url,image)
  if link not in seen:
   sources[link.split('/')[-1]]=link;seen.add(link)
with open('urls.tsv','w') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerows(sources.items())
def get(item):
 f,u=item
 if Path('originals',f).exists() or re.search('m232.*r[c-i].jpg',f):return
 r=subprocess.run(['curl','-fsSL','--max-time','20',u,'-o','originals/'+f])
 if r.returncode:print(f,r.returncode)
with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(get,sources.items()))
