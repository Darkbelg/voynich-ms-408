from pathlib import Path
import subprocess,re,csv
def get(u):
 return subprocess.check_output(['curl','-LsS','--fail',u])
with open('commons.csv','w') as f:
 w=csv.writer(f)
 for g in ['early','late']:
  for line in Path('../../historical/'+g+'.sources').read_text().splitlines():
   k,t,u=line.split('|')[:3]
   if k not in ['E11','E12','E13','E14','E15','H19']:continue
   v=re.search(r'https://upload.wikimedia.org/wikipedia/commons/./../[^" <>]+?\.jpg',get(u).decode()).group()
   p='originals/'+k+'.jpg'
   w.writerow([k,t,u,v,p])
   try: Path(p).write_bytes(get(v))
   except Exception as e:print(e)
